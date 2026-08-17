---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## quantity_support#import:astropy.coordinates {lead}
import Angle just so we have a more or less complete list of Quantity
subclasses loaded - matplotlib needs them all separately!
NOTE: in matplotlib >=3.2, subclasses will be recognized automatically,
and once that becomes our minimum version, we can remove this,
adding just u.Quantity itself to the registry.

## quantity_support.all_issubclass {lead}
Get all subclass for Quantity, since matplotlib checks on class,
not subclass.

## quantity_support.MplQuantityConverter._original_converter {lead}
Keep track of original converter in case the context manager is
used in a nested way.
