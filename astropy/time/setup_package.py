

import os
from setuptools import Extension

import numpy

C_TIME_PKGDIR = os.path.relpath(os.path.dirname(__file__))

SRC_FILES = [os.path.join(C_TIME_PKGDIR, filename)
             for filename in ['src/parse_times.c']]


def get_extensions():
    _time_ext = Extension(name='astropy.time._parse_times',
                          sources=SRC_FILES,
                          include_dirs=[numpy.get_include()],
                          language='c')

    return [_time_ext]
