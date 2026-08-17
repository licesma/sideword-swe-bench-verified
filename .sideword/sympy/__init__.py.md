---
style: plain
---

## <module> {doc}

SymPy is a Python library for symbolic mathematics. It aims to become a
full-featured computer algebra system (CAS) while keeping the code as simple
as possible in order to be comprehensible and easily extensible.  SymPy is
written entirely in Python. It depends on mpmath, and other external libraries
may be optionally for things like plotting support.

See the webpage for more information and documentation:

    https://sympy.org



## __sympy_debug#import:os {lead}
helper function so we don't import os globally

## <module>#import:.plotting {lead}
This module causes conflicts with other modules:
from .stats import *
Adds about .04-.05 seconds of import time
from combinatorics import *
This module is slow to import:
from physics import units

## <module>#import:.deprecated {lead}
This is slow to import:
import abc
