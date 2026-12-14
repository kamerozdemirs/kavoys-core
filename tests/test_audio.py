import unittest,tempfile
from pathlib import Path
import numpy as np
from scipy.io import wavfile
from kavoys import *

class TestCore(unittest.TestCase):
    def test_features(self):
        x=np.sin(2*np.pi*440*np.arange(16000)/16000)
        self.assertEqual(features(x).shape,(30,)); self.assertTrue(np.isfinite(features(x)).all())
    def test_silence(self): self.assertTrue(np.isfinite(features(np.zeros(20))).all())
    def test_invalid(self):
        for x in ([],[np.nan],[[1]]):
            with self.assertRaises(ValueError): features(x)
    def test_wav(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'test.wav'; wavfile.write(p,8000,np.zeros((8000,2),dtype=np.int16)); self.assertEqual(read_wav(p).shape,(16000,))
    def test_unsigned(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'test.wav'; wavfile.write(p,16000,np.full(400,128,dtype=np.uint8)); self.assertTrue(np.all(read_wav(p)==0))
