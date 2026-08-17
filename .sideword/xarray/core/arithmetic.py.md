---
style: plain
---

## <module> {doc}
Base classes implementing arithmetic for xarray objects.

## <module>#import:._typed_ops {lead}
_typed_ops.py is a generated file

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

## VariableArithmetic.__array_priority__ {lead}
prioritize our operations over those of numpy.ndarray (priority=0)

## DataArrayArithmetic.__array_priority__ {lead}
priority must be higher than Variable to properly work with binary ufuncs
