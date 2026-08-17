---
style: plain
---

## <module> {doc}
Generate module and stub file for arithmetic operators of various xarray classes.

For internal xarray development use only.

Usage:
    python xarray/util/generate_ops.py --module > xarray/core/_typed_ops.py
    python xarray/util/generate_ops.py --stubs > xarray/core/_typed_ops.pyi



## <module> {lead}
Note: the comments in https://github.com/pydata/xarray/pull/4904 provide some
background to some of the design choices made here.

## OTHER_UNARY_METHODS {lead}
round method and numpy/pandas unary methods which don't modify the data shape,
so the result should still be wrapped in an Variable/DataArray/Dataset

## OVERRIDE_TYPESHED {lead}
For some methods we override return type `bool` defined by base class `object`.

## stub_ds {lead}
Note: in some of the overloads below the return value in reality is NotImplemented,
which cannot accurately be expressed with type hints,e.g. Literal[NotImplemented]
or type(NotImplemented) are not allowed and NoReturn has a different meaning.
In such cases we are lending the type checkers a hand by specifying the return type
of the corresponding reflexive method on `other` which will be called instead.

## render {doc}
Render the module or stub file.
