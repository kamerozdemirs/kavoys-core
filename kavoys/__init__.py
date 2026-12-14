"""Local audio analysis and experimental noise suppression."""
from .audio import read_wav, features
from .denoise import NoiseSuppressor, denoise
__version__ = '0.1.0'
