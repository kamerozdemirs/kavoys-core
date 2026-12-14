"""Fixed-rate mono WAV loading and MFCC/spectral summary extraction."""
import math
import numpy as np
from scipy.io import wavfile
from scipy.signal import resample_poly
from scipy.fft import dct

RATE = 16000
FEATURE_COUNT = 30

def read_wav(path):
    rate, x = wavfile.read(path)
    if rate <= 0 or x.ndim not in (1, 2):
        raise ValueError('Invalid WAV')
    if x.dtype.kind == 'u':
        midpoint = (np.iinfo(x.dtype).max + 1) / 2
        x = (x.astype(float) - midpoint) / midpoint
    elif x.dtype.kind == 'i':
        x = x.astype(float) / float(-np.iinfo(x.dtype).min)
    elif x.dtype.kind == 'f':
        x = x.astype(float)
    else:
        raise ValueError('Unsupported WAV dtype')
    if x.ndim == 2:
        x = x.mean(axis=1)
    if not len(x) or not np.isfinite(x).all():
        raise ValueError('Empty or nonfinite audio')
    g = math.gcd(rate, RATE)
    return resample_poly(x, RATE//g, rate//g) if rate != RATE else x

def features(x):
    """30 summary features for a finite mono waveform sampled at 16 kHz."""
    x = np.asarray(x, dtype=float)
    if x.ndim != 1 or not len(x) or not np.isfinite(x).all():
        raise ValueError('Expected finite nonempty mono audio')
    if len(x) < 400:
        x = np.pad(x, (0, 400-len(x)))
    frames = np.lib.stride_tricks.sliding_window_view(x, 400)[::160]
    power = abs(np.fft.rfft(frames*np.hanning(400), n=512))**2
    freq = np.fft.rfftfreq(512, 1/RATE)
    mel = lambda f: 2595*np.log10(1+f/700)
    hz = lambda m: 700*(10**(m/2595)-1)
    edges = hz(np.linspace(mel(20), mel(8000), 28))
    bank = np.maximum(0, np.minimum((freq[None,:]-edges[:-2,None])/(edges[1:-1,None]-edges[:-2,None]), (edges[2:,None]-freq[None,:])/(edges[2:,None]-edges[1:-1,None])))
    mfcc = dct(np.log(np.maximum(power@bank.T, 1e-12)), type=2, norm='ortho', axis=1)[:, :13]
    total = power.sum(axis=1)
    centroid = (power@freq)/np.maximum(total, 1e-12)/8000
    flatness = np.exp(np.log(np.maximum(power,1e-12)).mean(axis=1))/np.maximum(power.mean(axis=1),1e-12)
    flatness = np.clip(flatness,0,1)
    zcr = np.mean(np.signbit(frames[:,1:]) != np.signbit(frames[:,:-1]),axis=1)
    rms = np.sqrt(np.mean(frames**2,axis=1))
    return np.r_[mfcc.mean(axis=0), mfcc.std(axis=0), centroid.mean(), flatness.mean(), zcr.mean(), rms.mean()]
