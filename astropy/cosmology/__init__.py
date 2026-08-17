
from . import core, flrw, funcs, parameter, units, utils  # noqa F401

from . import io  # needed before 'realizations'  # noqa: F401  # isort: split
from . import realizations
from .core import *  # noqa F401, F403
from .flrw import *  # noqa F401, F403
from .funcs import *  # noqa F401, F403
from .parameter import *  # noqa F401, F403
from .realizations import available, default_cosmology  # noqa F401, F403
from .utils import *  # noqa F401, F403

__all__ = (core.__all__ + flrw.__all__
           + realizations.__all__
           + ["units"]
           + funcs.__all__ + parameter.__all__ + utils.__all__)


def __getattr__(name):
    if name not in available:
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}.")

    return getattr(realizations, name)


def __dir__():
    return __all__
