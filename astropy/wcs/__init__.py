

try:
    from .wcs import *
    from . import utils
except ImportError:
    if not _ASTROPY_SETUP_:
        raise


def get_include():
    import os
    return os.path.join(os.path.dirname(__file__), "include")
