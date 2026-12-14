"""Generate a reproducible synthetic example, without any private audio."""
from pathlib import Path
import numpy as np
from scipy.io.wavfile import write
from kavoys import denoise


def main():
    rate = 16000
    rng = np.random.default_rng(42)
    t = np.arange(rate * 2) / rate
    tone = .3 * np.sin(2 * np.pi * 440 * t)
    noise = rng.normal(0, .05, rate)
    noisy = tone + rng.normal(0, .05, len(t))
    cleaned = denoise(noisy, noise)
    out = Path('demo_output')
    out.mkdir(exist_ok=True)
    for name, samples in [('noise', noise), ('noisy', noisy), ('cleaned', cleaned)]:
        write(out / (name + '.wav'), rate, np.round(np.clip(samples, -1, 1) * 32767).astype(np.int16))
    print('Synthetic WAV example saved to demo_output/')


if __name__ == '__main__':
    main()
