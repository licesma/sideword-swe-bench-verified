---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

This subpackage contains classes and functions for defining and converting
between different physical units.

This code is adapted from the `pynbody
<https://github.com/pynbody/pynbody>`_ units module written by Andrew
Pontzen, who has granted the Astropy project permission to use the
code under a BSD license.


## <module>#import:.core~1 {lead}
Import order matters here -- circular dependencies abound!
Lots of things to import - go from more basic to advanced, so that
whatever advanced ones need generally has been imported already;
this also makes it easier to understand where most time is spent
(e.g., using python -X importtime).

## <module>#call:set_enabled_units {lead}
Enable the set of default units.  This notably does *not* include
Imperial units.

## __getattr__ {lead}
-------------------------------------------------------------------------
