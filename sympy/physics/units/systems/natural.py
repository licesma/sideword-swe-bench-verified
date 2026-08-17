# -*- coding: utf-8 -*-
# -*- coding: utf-8 -*-


from __future__ import division

from sympy.physics.units.definitions import c, eV, hbar
from sympy.physics.units.dimensions import (
    DimensionSystem, action, energy, force, frequency, length, mass, momentum,
    power, time, velocity)
from sympy.physics.units.prefixes import PREFIXES, prefix_unit
from sympy.physics.units.unitsystem import UnitSystem


_natural_dim = DimensionSystem(
    base_dims=(action, energy, velocity),
    derived_dims=(length, mass, time, momentum, force, power, frequency)
)

units = prefix_unit(eV, PREFIXES)

natural = UnitSystem(base=(hbar, eV, c), units=units, name="Natural system")
