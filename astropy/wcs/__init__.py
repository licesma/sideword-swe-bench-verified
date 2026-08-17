
from . import utils
from .wcs import *
from .wcs import InvalidTabularParametersError


def get_include():
    import os

    return os.path.join(os.path.dirname(__file__), "include")
