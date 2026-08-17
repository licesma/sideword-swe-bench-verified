---
style: plain
---

## <module> {doc}
Base classes implementing arithmetic for xarray objects.

## SupportsArithmetic {doc}
Base class for xarray types that support arithmetic.

    Used by Dataset, DataArray, Variable and GroupBy.
    

## SupportsArithmetic._HANDLED_TYPES {lead~1}
TODO: implement special methods for arithmetic here rather than injecting
them in xarray/core/ops.py. Ideally, do so by inheriting from
numpy.lib.mixins.NDArrayOperatorsMixin.

## SupportsArithmetic._HANDLED_TYPES {lead~2}
TODO: allow extending this with some sort of registration system

## SupportsArithmetic.__array_ufunc__#assign:out {lead}
See the docstring example for numpy.lib.mixins.NDArrayOperatorsMixin.

## SupportsArithmetic.__array_ufunc__#if:method != "__call__"/raise:NotImplementedError {lead}
TODO: support other methods, e.g., reduce and accumulate.

## SupportsArithmetic.__array_ufunc__#if:any(isinstance(o, SupportsArithmetic) for o in out)/raise:NotImplementedError {lead}
TODO: implement this with logic like _inplace_binary_op. This
will be necessary to use NDArrayOperatorsMixin.

## SupportsArithmetic#assign:__lt__ {lead}
this has no runtime function - these are listed so IDEs know these
methods are defined and don't warn on these operations
