from pathlib import Path
import os
import ctypes
from importlib.resources import files

PACKAGE_DIR = files(__package__)

dll = ctypes.cdll.LoadLibrary(os.path.join(PACKAGE_DIR, 'libexample.so'))

c_times_two = dll.c_times_two
