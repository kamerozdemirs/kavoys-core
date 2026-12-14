# Kavoys Core

**Less Noise. More Voice.** · Geliştirme aşamasında · MIT

Yerel çalışan, açık kaynak Python ses analizi ve gürültü azaltma kütüphanesi. Bu sürüm klasik DSP kullanır; eğitilmiş yapay zekâ modeli içermez.

## Başlangıç
Python 3.10+ ile proje klasöründe:

```sh
pip install .
python examples/demo.py
kavoys features demo_output/noisy.wav
kavoys denoise demo_output/noisy.wav demo_output/cleaned.wav --noise-wav demo_output/noise.wav
```

Demo yapay ton ve gürültü üretir; gerçek konuşma testi değildir. WAV dosyaları 16 kHz mono olarak işlenir. Gürültü profili için yalnızca ortam gürültüsü içeren kayıt gerekir. Ayrı kayıt yoksa `--noise-seconds 1` ile girişin ilk saniyesi kullanılabilir (konuşma içermemelidir).

Canlı mikrofon modu deneysel: `pip install ".[live]"` ve `kavoys live`. Düşük ses düzeyinde kulaklık kullanın, kalibrasyon sırasında sessiz kalın. Fiziksel donanım doğrulaması yapılmadı; sanal mikrofon değildir. 10 ms yalnızca algoritmik gecikmedir.

Sistem ses verisini sunucuya göndermez. Değişken gürültü, diğer konuşmacılar veya müzik yeterince bastırılmayabilir. Konuşma kalitesi ölçülmedi. Gelecekte konuşma algılama, açık lisanslı yapay zekâ modelleri ve performans ölçümleri hedeflenmektedir.

Test: `python -m unittest discover -s tests -v`. MIT lisanslıdır. Özel ses kayıtlarını depoya yüklemeyin.
