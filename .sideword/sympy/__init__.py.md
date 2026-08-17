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

## __all__#item:'Atom' {lead}
sympy.core

## __all__#item:'Or' {lead}
sympy.logic

## __all__#item:'Q' {lead}
sympy.assumptions

## __all__#item:'Poly' {lead}
sympy.polys

## __all__#item:'O' {lead}
sympy.series

## __all__#item:'rf' {lead}
sympy.functions

## __all__#item:'prime' {lead}
sympy.ntheory

## __all__#item:'Sum' {lead}
sympy.concrete

## __all__#item:'fft' {lead}
sympy.discrete

## __all__#item:'simplify' {lead}
sympy.simplify

## __all__#item:'Set' {lead}
sympy.sets

## __all__#item:'solve' {lead}
sympy.solvers

## __all__#item:'diag' {lead}
sympy.matrices

## __all__#item:'Ray' {lead}
sympy.geometry

## __all__#item:'take' {lead}
sympy.utilities

## __all__#item:'Integral' {lead}
sympy.integrals

## __all__#item:'Idx' {lead}
sympy.tensor

## __all__#item:'parse_expr' {lead}
sympy.parsing

## __all__#item:'singularities' {lead}
sympy.calculus

## __all__#item:'Quaternion' {lead}
sympy.algebras

## __all__#item:'pretty' {lead}
sympy.printing

## __all__#item:'plot' {lead}
sympy.plotting

## __all__#item:'init_session' {lead}
sympy.interactive

## __all__#item:'test'~2 {lead}
sympy.testing

## __all__#item:'C' {lead}
sympy.deprecated:

## <module>#call:__all__.extend {lead}
===========================================================================#
                                                                          #
XXX: The names below were importable before sympy 1.6 using               #
                                                                          #
         from sympy import *                                              #
                                                                          #
This happened implicitly because there was no __all__ defined in this     #
__init__.py file. Not every package is imported. The list matches what    #
would have been imported before. It is possible that these packages will  #
not be imported by a star-import from sympy in future.                    #
                                                                          #
===========================================================================#
