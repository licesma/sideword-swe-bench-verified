
import numpy as np

from .config import codata
from .constant import Constant



class IAU2015(Constant):
    default_reference = 'IAU 2015'
    _registry = {}
    _has_incompatible_units = set()



au = IAU2015('au', "Astronomical Unit", 1.49597870700e11, 'm', 0.0,
             "IAU 2012 Resolution B2", system='si')


pc = IAU2015('pc', "Parsec", au.value / np.radians(1. / 3600.), 'm',
             au.uncertainty / np.radians(1. / 3600.),
             "Derived from au + IAU 2015 Resolution B 2 note [4]", system='si')

kpc = IAU2015('kpc', "Kiloparsec",
              1000. * au.value / np.radians(1. / 3600.), 'm',
              1000. * au.uncertainty / np.radians(1. / 3600.),
              "Derived from au + IAU 2015 Resolution B 2 note [4]", system='si')

L_bol0 = IAU2015('L_bol0', "Luminosity for absolute bolometric magnitude 0",
                 3.0128e28, "W", 0.0, "IAU 2015 Resolution B 2", system='si')



L_sun = IAU2015('L_sun', "Nominal solar luminosity", 3.828e26,
                'W', 0.0, "IAU 2015 Resolution B 3", system='si')

GM_sun = IAU2015('GM_sun', 'Nominal solar mass parameter', 1.3271244e20,
                 'm3 / (s2)', 0.0, "IAU 2015 Resolution B 3", system='si')

M_sun = IAU2015('M_sun', "Solar mass", GM_sun.value / codata.G.value,
                'kg', ((codata.G.uncertainty / codata.G.value) *
                       (GM_sun.value / codata.G.value)),
                f"IAU 2015 Resolution B 3 + {codata.G.reference}",
                system='si')

R_sun = IAU2015('R_sun', "Nominal solar radius", 6.957e8, 'm', 0.0,
                "IAU 2015 Resolution B 3", system='si')



GM_jup = IAU2015('GM_jup', 'Nominal Jupiter mass parameter', 1.2668653e17,
                 'm3 / (s2)', 0.0, "IAU 2015 Resolution B 3", system='si')

M_jup = IAU2015('M_jup', "Jupiter mass", GM_jup.value / codata.G.value,
                'kg', ((codata.G.uncertainty / codata.G.value) *
                       (GM_jup.value / codata.G.value)),
                f"IAU 2015 Resolution B 3 + {codata.G.reference}",
                system='si')

R_jup = IAU2015('R_jup', "Nominal Jupiter equatorial radius", 7.1492e7,
                'm', 0.0, "IAU 2015 Resolution B 3", system='si')

GM_earth = IAU2015('GM_earth', 'Nominal Earth mass parameter', 3.986004e14,
                   'm3 / (s2)', 0.0, "IAU 2015 Resolution B 3", system='si')

M_earth = IAU2015('M_earth', "Earth mass",
                  GM_earth.value / codata.G.value,
                  'kg', ((codata.G.uncertainty / codata.G.value) *
                         (GM_earth.value / codata.G.value)),
                  f"IAU 2015 Resolution B 3 + {codata.G.reference}",
                  system='si')

R_earth = IAU2015('R_earth', "Nominal Earth equatorial radius", 6.3781e6,
                  'm', 0.0, "IAU 2015 Resolution B 3", system='si')
