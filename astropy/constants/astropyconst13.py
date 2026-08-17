from astropy.utils import find_current_module

from . import codata2010, iau2012
from . import utils as _utils

codata = codata2010
iaudata = iau2012

_utils._set_c(codata, iaudata, find_current_module())

del find_current_module
del _utils
