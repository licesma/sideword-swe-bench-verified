
from . import core, flrw, funcs, parameter, units, utils

from . import io  # needed before 'realizations'  # isort: split
from . import realizations
from .core import *
from .flrw import *
from .funcs import *
from .parameter import *
from .realizations import available, default_cosmology
from .utils import *

__all__ = (
    core.__all__
    + flrw.__all__
    + realizations.__all__
    + ["units"]
    + funcs.__all__
    + parameter.__all__
    + utils.__all__
)


def __getattr__(name):
    if name not in available:
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}.")

    return getattr(realizations, name)


def __dir__():
    return __all__
