# -*- coding: utf-8 -*-


from __future__ import division

from sympy import S
from sympy.core.decorators import deprecated
from sympy.physics.units.quantities import Quantity
from sympy.utilities.exceptions import SymPyDeprecationWarning

from .dimensions import DimensionSystem


class UnitSystem(object):

    def __init__(self, base, units=(), name="", descr=""):
        self.name = name
        self.descr = descr

        base_dims = [u.dimension for u in base]
        derived_dims = [u.dimension for u in units if u.dimension not in base_dims]
        self._system = DimensionSystem(base_dims, derived_dims)

        if not self.is_consistent:
            raise ValueError("UnitSystem is not consistent")

        self._units = tuple(set(base) | set(units))

        base_dict = dict((u.dimension, u) for u in base)
        self._base_units = tuple(base_dict[d] for d in self._system.base_dims)

    def __str__(self):

        if self.name != "":
            return self.name
        else:
            return "UnitSystem((%s))" % ", ".join(
                str(d) for d in self._base_units)

    def __repr__(self):
        return '<UnitSystem: %s>' % repr(self._base_units)

    def extend(self, base, units=(), name="", description=""):

        base = self._base_units + tuple(base)
        units = self._units + tuple(units)

        return UnitSystem(base, units, name, description)

    def print_unit_base(self, unit):
        SymPyDeprecationWarning(
            deprecated_since_version="1.2",
            issue=13336,
            feature="print_unit_base",
            useinstead="convert_to",
        ).warn()
        from sympy.physics.units import convert_to
        return convert_to(unit, self._base_units)

    @property
    def dim(self):

        return self._system.dim

    @property
    def is_consistent(self):
        return self._system.is_consistent
