# -*- coding: utf-8 -*-


from __future__ import division

from sympy.physics.units import DimensionSystem, UnitSystem
from sympy.physics.units.definitions import G, Hz, J, N, Pa, W, c, g, kg, m, s
from sympy.physics.units.dimensions import (
    acceleration, action, energy, force, frequency, length, mass, momentum,
    power, pressure, time, velocity, dimsys_MKS)
from sympy.physics.units.prefixes import PREFIXES, prefix_unit

dims = (velocity, acceleration, momentum, force, energy, power, pressure,
        frequency, action)

_mks_dim = dimsys_MKS

units = [m, g, s, J, N, W, Pa, Hz]
all_units = []

all_units.extend([g, J, N, W, Pa, Hz])

for u in units:
    all_units.extend(prefix_unit(u, PREFIXES))
all_units.extend([G, c])

MKS = UnitSystem(base=(m, kg, s), units=all_units, name="MKS")
