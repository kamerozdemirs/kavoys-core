# Kavoys Core

**Less Noise. More Voice.** · Early development · MIT

A small, local-first Python toolkit for audio analysis and noise suppression. It provides a classical DSP baseline for future speech enhancement experiments. No AI denoising model is included in this release.

[Türkçe](reference.tr.md)

## Features
- WAV loading, mono conversion and 16 kHz resampling.
- 30 MFCC and spectral summary features.
- FFT-based stationary noise reduction with a noise-only calibration sample.
- Streaming block API and experimental microphone-to-headphone monitoring.
- No cloud service or audio upload.

## Quick start
Python 3.10+ is required. In the repository root:

```sh
pip install .
python examples/demo.py
kavoys features demo_output/noisy.wav
kavoys denoise demo_output/noisy.wav demo_output/cleaned.wav --noise-wav demo_output/noise.wav
```

The demo generates synthetic tone and noise (not speech) and writes WAV files locally. To use your own recording, supply a separate noise-only WAV or use `--noise-seconds 1` if its first second contains only noise. Output is mono 16 kHz PCM16.

```python
from kavoys import read_wav, denoise
cleaned = denoise(read_wav('noisy.wav'), read_wav('noise.wav'))
```

## Experimental live monitoring
```sh
pip install '.[live]'
kavoys live --rate 16000 --hop 160
```
Use headphones at low volume; stay quiet during calibration. Ctrl+C stops. PortAudio and compatible devices are needed. Physical microphone testing is pending. This is not a virtual microphone or meeting-app integration. The default algorithmic delay is one hop (10 ms); total latency is unmeasured.

## Limitations and roadmap
Stationary noise reduction is not guaranteed for changing noise, other speakers or music. Speech quality and intelligibility have not been validated. Planned: voice activity detection, optional openly licensed neural enhancement models, and real-device latency/quality benchmarks. No trained model, echo cancellation or security classifier is included.

## Tests and contributions
`python -m unittest discover -s tests -v`

Issues and pull requests welcome. Include tests and do not submit private audio, credentials or unlicensed material. MIT license; see LICENSE.
