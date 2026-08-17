---
style: plain
---

## <module>#import:importlib {lead~1}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

Configures the codata and iaudata used, possibly using user configuration.


## <module>#import:importlib {lead~2}
Note: doing this in __init__ causes import problems with units,
as si.py and cgs.py have to import the result.
