


from .core import set_enabled_units

# isort: off
from .core import *
from .quantity import *

from . import astrophys, cgs, misc, photometric, si
from .function import units as function_units

from .si import *
from .astrophys import *
from .photometric import *
from .cgs import *
from .physical import *
from .function.units import *
from .misc import *

from .equivalencies import *

from .function.core import *
from .function.logarithmic import *

from .decorators import *
from .structured import *

# isort: on

del bases


set_enabled_units([si, cgs, astrophys, function_units, misc, photometric])




def __getattr__(attr):
    if attr == "littleh":
        from astropy.units.astrophys import littleh

        return littleh
    elif attr == "with_H0":
        from astropy.units.equivalencies import with_H0

        return with_H0

    raise AttributeError(f"module {__name__!r} has no attribute {attr!r}.")
