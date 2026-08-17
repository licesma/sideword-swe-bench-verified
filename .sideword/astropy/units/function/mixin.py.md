---
style: plain
---

## <module>#import:astropy.units.core {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## FunctionMixin {doc}
Mixin class that makes UnitBase subclasses callable.

    Provides a __call__ method that passes on arguments to a FunctionUnit.
    Instances of this class should define ``_function_unit_class`` pointing
    to the relevant class.

    See units.py and logarithmic.py for usage.
    
