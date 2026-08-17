import warnings

from astropy.utils import find_current_module

from . import codata2014, iau2015
from . import utils as _utils

codata = codata2014
iaudata = iau2015

_utils._set_c(codata, iaudata, find_current_module())

with warnings.catch_warnings():
    warnings.filterwarnings("ignore", "Constant .*already has a definition")

    M_sun = iau2015.IAU2015(
        "M_sun",
        "Solar mass",
        iau2015.GM_sun.value / codata2014.G.value,
        "kg",
        (
            (codata2014.G.uncertainty / codata2014.G.value)
            * (iau2015.GM_sun.value / codata2014.G.value)
        ),
        f"IAU 2015 Resolution B 3 + {codata2014.G.reference}",
        system="si",
    )

    M_jup = iau2015.IAU2015(
        "M_jup",
        "Jupiter mass",
        iau2015.GM_jup.value / codata2014.G.value,
        "kg",
        (
            (codata2014.G.uncertainty / codata2014.G.value)
            * (iau2015.GM_jup.value / codata2014.G.value)
        ),
        f"IAU 2015 Resolution B 3 + {codata2014.G.reference}",
        system="si",
    )

    M_earth = iau2015.IAU2015(
        "M_earth",
        "Earth mass",
        iau2015.GM_earth.value / codata2014.G.value,
        "kg",
        (
            (codata2014.G.uncertainty / codata2014.G.value)
            * (iau2015.GM_earth.value / codata2014.G.value)
        ),
        f"IAU 2015 Resolution B 3 + {codata2014.G.reference}",
        system="si",
    )

del warnings
del find_current_module
del _utils
