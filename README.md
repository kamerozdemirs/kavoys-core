# Kavoys Core
[![Tests](https://github.com/kamerozdemirs/kavoys-core/actions/workflows/tests.yml/badge.svg)](https://github.com/kamerozdemirs/kavoys-core/actions/workflows/tests.yml)

A Python project for experimenting with audio processing and noise reduction locally. The initial goal is to build a simple digital signal processing baseline before exploring neural speech enhancement.

[ Türkçe ](README.tr.md) | [Detailed documentation](docs/reference.md)

## Try the demo

Python 3.10 or newer is required.

```bash
python -m pip install .
python examples/demo.py
```

The demo writes noisy and processed synthetic audio to `demo_output/`. It uses a tone, not a speech recording.

```bash
kavoys features demo_output/noisy.wav
kavoys denoise demo_output/noisy.wav demo_output/cleaned.wav --noise-wav demo_output/noise.wav
```

The library supports WAV processing, MFCC and spectral features, and FFT-based stationary noise reduction using a noise-only sample. Experimental live monitoring is available through `python -m pip install ".[live]"` and `kavoys live --rate 16000 --hop 160`. Use headphones at low volume; compatible audio hardware and PortAudio are needed. Physical microphone testing remains pending.

## Development

The current version uses classical DSP, not a trained AI model. Speech quality, changing noise performance and total live latency have not been validated. Future work includes voice activity detection, optional neural enhancement models and real-device testing.

```bash
python -m unittest discover -s tests -v
```

MIT license. Please do not submit private audio or unlicensed recordings.

[Development notes](CONTRIBUTION_NOTES.md)
