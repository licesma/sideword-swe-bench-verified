__all__ = ['HAS_GEOIP2']

try:
    from .base import GeoIP2, GeoIP2Exception
    HAS_GEOIP2 = True
    __all__ += ['GeoIP2', 'GeoIP2Exception']
except ImportError:
    HAS_GEOIP2 = False
