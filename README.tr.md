# Kavoys Core

Yerel ortamda ses analizi ve gürültü azaltma denemeleri için Python kütüphanesi. Amaç, ilerideki konuşma iyileştirme çalışmaları için temel bir DSP altyapısı oluşturmak.

[English](README.md) | [Ayrıntılı dokümantasyon](docs/reference.tr.md)

Python 3.10 veya üzeri ile:

```bash
python -m pip install .
python examples/demo.py
```

Demo sentetik ton ve gürültü üretir; gerçek konuşma kaydı değildir. WAV işleme, MFCC, FFT tabanlı durağan gürültü azaltma ve deneysel canlı ses izleme içerir. Canlı mod için `python -m pip install ".[live]"` gerekir; düşük ses seviyesinde kulaklık kullan.

Henüz eğitilmiş yapay zekâ modeli yoktur. Mikrofon donanımıyla çalışma, konuşma kalitesi ve toplam gecikme doğrulanmamıştır. Testler: `python -m unittest discover -s tests -v`. MIT lisansı.

[Geliştirme notları (EN)](CONTRIBUTION_NOTES.md)
