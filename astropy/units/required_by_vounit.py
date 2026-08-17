# -*- coding: utf-8 -*-

_ns = globals()


def _initialize_module():
    from . import cgs
    from . import astrophys
    from .core import def_unit, _add_prefixes

    _add_prefixes(astrophys.solMass, namespace=_ns, prefixes=True)
    _add_prefixes(astrophys.solRad, namespace=_ns, prefixes=True)
    _add_prefixes(astrophys.solLum, namespace=_ns, prefixes=True)


_initialize_module()



from .utils import (generate_unit_summary as _generate_unit_summary,
                    generate_prefixonly_unit_summary as _generate_prefixonly_unit_summary)
if __doc__ is not None:
    __doc__ += _generate_unit_summary(globals())
    __doc__ += _generate_prefixonly_unit_summary(globals())


def _enable():
    from .core import add_enabled_units
    import inspect
    return add_enabled_units(inspect.getmodule(_enable))


_enable()
