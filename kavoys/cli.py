import argparse,json
import numpy as np
from scipy.io import wavfile
from .denoise import denoise
from .live import monitor
from .audio import read_wav,features

def main():
    p=argparse.ArgumentParser(description='Kavoys Core: local audio tools')
    sub=p.add_subparsers(dest='command',required=True)
    a=sub.add_parser('features'); a.add_argument('wav')
    a=sub.add_parser('denoise'); a.add_argument('wav'); a.add_argument('output'); a.add_argument('--noise-seconds',type=float,default=1.0); a.add_argument('--noise-wav'); a.add_argument('--reduction-db',type=float,default=18.0)
    a=sub.add_parser('live'); a.add_argument('--rate',type=int,default=16000); a.add_argument('--hop',type=int,default=160); a.add_argument('--noise-seconds',type=float,default=1.0); a.add_argument('--reduction-db',type=float,default=18.0); a.add_argument('--input-device',type=int); a.add_argument('--output-device',type=int)
    a=p.parse_args()
    if a.command=='features': print(json.dumps(features(read_wav(a.wav)).tolist()))
    elif a.command=='denoise':
        x=read_wav(a.wav)
        if a.noise_wav:
            noise=read_wav(a.noise_wav)
        else:
            if not np.isfinite(a.noise_seconds) or a.noise_seconds<=0 or a.noise_seconds*16000>len(x): p.error('noise-seconds must be positive and within recording')
            noise=x[:int(a.noise_seconds*16000)]
        y=denoise(x,noise,reduction_db=a.reduction_db)
        wavfile.write(a.output,16000,np.round(np.clip(y,-1,1)*32767).astype(np.int16))
    elif a.command=='live': monitor(a.rate,a.hop,a.noise_seconds,a.reduction_db,a.input_device,a.output_device)
if __name__=='__main__': main()
