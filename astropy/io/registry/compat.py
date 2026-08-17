
import functools
import sys

from .core import UnifiedIORegistry

__all__ = ["register_reader", "register_writer", "register_identifier",  # noqa: F822
           "unregister_reader", "unregister_writer", "unregister_identifier",
           "get_reader", "get_writer", "get_formats",
           "read", "write",
           "identify_format", "delay_doc_updates"]

default_registry = UnifiedIORegistry()
_identifiers = default_registry._identifiers
_readers = default_registry._readers
_writers = default_registry._writers


def _make_io_func(method_name):

    @functools.wraps(getattr(default_registry, method_name))
    def wrapper(*args, registry=None, **kwargs):
        if registry is None:
            registry = default_registry
        return getattr(registry, method_name)(*args, **kwargs)

    return wrapper




def __dir__():
    dir_out = list(globals())
    return sorted(dir_out + __all__)


def __getattr__(method: str):
    if method in __all__:
        return _make_io_func(method)

    raise AttributeError(f"module {__name__!r} has no attribute {method!r}")
