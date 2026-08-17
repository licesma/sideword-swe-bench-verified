import inspect
from . import utils as _utils
from . import codata2014, iau2015

_utils._set_c(codata2014, iau2015, inspect.getmodule(inspect.currentframe()))

del inspect
del _utils
