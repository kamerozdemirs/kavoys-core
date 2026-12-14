"""Experimental stationary-noise suppression with streaming overlap-add."""
import numpy as np

class NoiseSuppressor:
    """Mono, fixed-hop spectral subtraction. Output is delayed by one hop.

    Calibrate on a noise-only recording before processing. No automatic speech
    detection or nonstationary noise tracking is performed.
    """
    def __init__(self, sample_rate=16000, hop=160, reduction_db=18.0, strength=1.5):
        if not isinstance(sample_rate, int) or sample_rate <= 0:
            raise ValueError('sample_rate must be a positive integer')
        if not isinstance(hop, int) or hop < 16:
            raise ValueError('hop must be an integer >= 16')
        if not np.isfinite(reduction_db) or not 0 <= reduction_db <= 60:
            raise ValueError('reduction_db must be between 0 and 60')
        if not np.isfinite(strength) or strength < 0:
            raise ValueError('strength must be finite and nonnegative')
        self.sample_rate, self.hop = sample_rate, hop
        self.floor = 10**(-reduction_db/20)
        self.strength = strength
        self.window = np.sqrt(np.maximum(0, .5-.5*np.cos(2*np.pi*np.arange(2*hop)/(2*hop))))
        self.noise_power = None
        self.reset()

    @property
    def latency_seconds(self):
        """Algorithmic delay, excluding audio device and OS buffers."""
        return self.hop/self.sample_rate

    def reset(self):
        self.previous = np.zeros(self.hop)
        self.tail = np.zeros(self.hop)

    @staticmethod
    def _mono(x):
        x = np.asarray(x, dtype=float)
        if x.ndim != 1 or not np.isfinite(x).all():
            raise ValueError('Expected finite mono samples')
        return x

    def calibrate(self, noise):
        noise = self._mono(noise)
        if len(noise) < 2*self.hop:
            raise ValueError('Noise calibration needs at least two hops')
        frames = np.lib.stride_tricks.sliding_window_view(noise, 2*self.hop)[::self.hop]
        self.noise_power = np.mean(abs(np.fft.rfft(frames*self.window, axis=1))**2, axis=0)
        self.reset()

    def process(self, block):
        """Process exactly one hop, returning one delayed hop of samples."""
        block = self._mono(block)
        if len(block) != self.hop:
            raise ValueError('Block length must equal hop')
        if self.noise_power is None:
            raise RuntimeError('Calibrate on noise-only samples first')
        frame = np.concatenate((self.previous, block))
        spectrum = np.fft.rfft(frame*self.window)
        power = abs(spectrum)**2
        gain = np.sqrt(np.maximum(self.floor**2, 1-self.strength*self.noise_power/np.maximum(power, 1e-20)))
        reconstructed = np.fft.irfft(spectrum*gain, n=2*self.hop)*self.window
        result = self.tail+reconstructed[:self.hop]
        self.tail = reconstructed[self.hop:]
        self.previous = block.copy()
        return result


def denoise(x, noise, sample_rate=16000, hop=160, reduction_db=18., strength=1.5):
    """Offline convenience wrapper; same engine, original length, delay removed."""
    engine = NoiseSuppressor(sample_rate, hop, reduction_db, strength)
    x = engine._mono(x)
    engine.calibrate(noise)
    if not len(x):
        return x.copy()
    padded = np.pad(x, (0, (-len(x))%hop))
    output = [engine.process(padded[i:i+hop]) for i in range(0, len(padded), hop)]
    output.append(engine.process(np.zeros(hop)))
    return np.concatenate(output)[hop:hop+len(x)]
