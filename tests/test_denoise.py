import unittest
import numpy as np
from kavoys.denoise import NoiseSuppressor, denoise

class DenoiseTests(unittest.TestCase):
    def setUp(self):
        rng=np.random.default_rng(31)
        self.noise=rng.normal(0,.04,16000)
        self.background=rng.normal(0,.04,16000)
        self.tone=.4*np.sin(2*np.pi*440*np.arange(16000)/16000)

    def test_unity_reconstruction(self):
        x=self.background[:12345]
        np.testing.assert_allclose(denoise(x,self.noise,reduction_db=0),x,atol=1e-12)

    def test_noise_reduction(self):
        y=denoise(self.background,self.noise)
        self.assertLess(np.sqrt(np.mean(y*y)), .8*np.sqrt(np.mean(self.background**2)))

    def test_synthetic_tone_preservation(self):
        y=denoise(self.tone+self.background,self.noise)
        self.assertGreater(np.dot(y,self.tone)/np.dot(self.tone,self.tone),.85)
        self.assertLess(np.mean((y-self.tone)**2),np.mean(self.background**2))

    def test_stream_delay(self):
        e=NoiseSuppressor(reduction_db=0); e.calibrate(self.noise)
        x=self.background[:160]; z=self.background[160:320]
        np.testing.assert_allclose(e.process(x),0,atol=1e-12)
        np.testing.assert_allclose(e.process(z),x,atol=1e-12)
        self.assertAlmostEqual(e.latency_seconds,.01)

    def test_silence(self):
        np.testing.assert_array_equal(denoise(np.zeros(113),self.noise),np.zeros(113))

    def test_invalid(self):
        e=NoiseSuppressor()
        with self.assertRaises(RuntimeError): e.process(np.zeros(160))
        with self.assertRaises(ValueError): e.calibrate(np.zeros(10))
        e.calibrate(self.noise)
        with self.assertRaises(ValueError): e.process(np.zeros(159))
        with self.assertRaises(ValueError): e.process(np.full(160,np.nan))
        with self.assertRaises(ValueError): NoiseSuppressor(reduction_db=-1)

    def test_reset(self):
        e=NoiseSuppressor(reduction_db=0); e.calibrate(self.noise); e.process(self.background[:160]); e.reset()
        np.testing.assert_allclose(e.process(self.background[:160]),0,atol=1e-12)
