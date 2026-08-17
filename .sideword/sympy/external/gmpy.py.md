---
style: plain
---

## __all__#item:'GROUND_TYPES' {lead}
GROUND_TYPES is either 'gmpy' or 'python' depending on which is used. If
gmpy is installed then it will be used unless the environment variable
SYMPY_GROUND_TYPES is set to something other than 'auto', 'gmpy', or
'gmpy2'.

## __all__#item:'HAS_GMPY' {lead}
If HAS_GMPY is 0, no supported version of gmpy is available. Otherwise,
HAS_GMPY will be 2 for gmpy2 if GROUND_TYPES is 'gmpy'. It used to be
possible for HAS_GMPY to be 1 for gmpy but gmpy is no longer supported.

## __all__#item:'SYMPY_INTS' {lead}
SYMPY_INTS is a tuple containing the base types for valid integer types.
This is either (int,) or (int, type(mpz(0))) depending on GROUND_TYPES.

## __all__#item:'MPQ' {lead}
MPQ is either gmpy.mpq or the Python equivalent from
sympy.external.pythonmpq

## __all__#item:'MPZ' {lead}
MPZ is either gmpy.mpz or int.

## __all__#item:'factorial' {lead}
Either the gmpy or the mpmath function

## __all__#item:'sqrt' {lead}
isqrt from gmpy or mpmath

## GROUND_TYPES {lead}

SYMPY_GROUND_TYPES can be gmpy, gmpy2, python or auto


## <module>#if:GROUND_TYPES in ('auto', 'gmpy', 'gmpy2') {lead}

Try to import gmpy2 by default. If gmpy or gmpy2 is specified in
SYMPY_GROUND_TYPES then warn if gmpy2 is not found. In all cases there is a
fallback based on pure Python int and PythonMPQ that should still work fine.


## gmpy {lead}
Actually import gmpy2

## <module>#if:GROUND_TYPES in ('auto', 'gmpy', 'gmpy2')/if:gmpy is None and GROUND_TYPES in ('gmpy', 'gmpy2') {lead}
Warn if user explicitly asked for gmpy but it isn't available.

## <module>#if:GROUND_TYPES in ('auto', 'gmpy', 'gmpy2')/elif:GROUND_TYPES == 'python'/assign:gmpy {lead}
The user asked for Python so ignore gmpy2 module.

## <module>#if:GROUND_TYPES in ('auto', 'gmpy', 'gmpy2')/else/import:warnings {lead}
Invalid value for SYMPY_GROUND_TYPES. Ignore the gmpy2 module.

## SYMPY_INTS {lead}

At this point gmpy will be None if gmpy2 was not successfully imported or if
the environment variable SYMPY_GROUND_TYPES was set to 'python' (or some
unrecognised value). The two blocks below define the values exported by this
module in each case.

