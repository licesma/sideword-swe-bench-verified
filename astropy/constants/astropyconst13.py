import inspect
from . import utils as _utils
from . import codata2010, iau2012

_utils._set_c(codata2010, iau2012, inspect.getmodule(inspect.currentframe()))

del inspect
del _utils
