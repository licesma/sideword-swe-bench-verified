try:
    from .core import *
except ImportError:
    if not _ASTROPY_SETUP_:
        raise
