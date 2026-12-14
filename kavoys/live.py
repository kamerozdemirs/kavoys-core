"""Optional microphone-to-headphone monitoring; audio stays local."""
import sys
import numpy as np
from .denoise import NoiseSuppressor


def monitor(sample_rate=16000, hop=160, calibration_seconds=1.0, reduction_db=18., input_device=None, output_device=None):
    if not np.isfinite(calibration_seconds) or not 0.1 <= calibration_seconds <= 30:
        raise ValueError('calibration_seconds must be in [0.1, 30]')
    engine = NoiseSuppressor(sample_rate, hop, reduction_db)
    try:
        import sounddevice as sd
    except ImportError as exc:
        raise RuntimeError('Install optional microphone support: pip install .[live]') from exc
    print('Use headphones at low volume. Remain quiet for noise calibration. Ctrl+C stops.', file=sys.stderr)
    calibration_blocks = max(2, int(np.ceil(calibration_seconds*sample_rate/hop)))
    with sd.Stream(samplerate=sample_rate, blocksize=hop, device=(input_device, output_device), channels=1, dtype='float32') as stream:
        calibration = []
        for _ in range(calibration_blocks):
            x, overflow = stream.read(hop)
            underflow = stream.write(np.zeros((hop, 1), dtype=np.float32))
            if overflow or underflow:
                print('Audio buffer warning during calibration.', file=sys.stderr)
            calibration.append(x[:, 0].copy())
        engine.calibrate(np.concatenate(calibration))
        print('Monitoring started. Audio is not saved. Ctrl+C stops.', file=sys.stderr)
        try:
            while True:
                x, overflow = stream.read(hop)
                y = np.clip(engine.process(x[:, 0]), -1., 1.).astype(np.float32)
                underflow = stream.write(y[:, None])
                if overflow or underflow:
                    print('Audio buffer warning; try a larger --hop.', file=sys.stderr)
        except KeyboardInterrupt:
            pass
