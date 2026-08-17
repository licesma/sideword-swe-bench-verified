
import sys
from types import MappingProxyType

from .realizations import available

__all__ = ["available"] + list(available)


def __getattr__(name):
    from astropy.cosmology import realizations

    cosmo = getattr(realizations, name)
    m = cosmo.to_format("mapping", cosmology_as_str=True, move_from_meta=True)
    proxy = MappingProxyType(m)

    setattr(sys.modules[__name__], name, proxy)

    return proxy


def __dir__():
    return __all__
