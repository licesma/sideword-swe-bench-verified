---
style: plain
---

## Self {lead~1}
TODO: Turn on when https://github.com/python/mypy/issues/11871 is fixed.
Can be uncommented if using pyright though.
import sys

## Self {lead~2}
try:
    if sys.version_info >= (3, 11):
        from typing import Self
    else:
        from typing_extensions import Self
except ImportError:
    Self: Any = None

## _ShapeLike {lead}
Anything that can be coerced to a shape tuple

## _DTypeLikeNested {trail}
TODO: wait for support for recursive types

## _SupportsDType {lead}
once NumPy 1.21 is minimum version, use NumPys definition directly
1.20 uses a non-generic Protocol (like we define here for simplicity)

## DTypeLikeSave {lead}
Xarray requires a Mapping[Hashable, dtype] in many places which
conflics with numpys own DTypeLike (with dtypes for fields).
https://numpy.org/devdocs/reference/typing.html#numpy.typing.DTypeLike
This is a copy of this DTypeLike that allows only non-Mapping dtypes.

## DTypeLikeSave#item:None {lead}
default data type (float64)

## DTypeLikeSave#item:type[Any] {lead}
array-scalar types and generic types

## DTypeLikeSave#item:str {lead}
character codes, type strings or comma-separated fields, e.g., 'float64'

## DTypeLikeSave#item:Tuple[_DTypeLikeNested, int] {lead}
(flexible_dtype, itemsize)

## DTypeLikeSave#item:Tuple[_DTypeLikeNested, _ShapeLike] {lead}
(fixed_dtype, shape)

## DTypeLikeSave#item:Tuple[_DTypeLikeNested, _DTypeLikeNested] {lead}
(base_dtype, new_dtype)

## DTypeLikeSave#item:List[Any] {lead}
because numpy does the same?

## DTypeLikeSave#item:_SupportsDType {lead}
anything with a dtype attribute

## T_Xarray {lead}
Maybe we rename this to T_Data or something less Fortran-y?

## _T {lead}
TODO: Wait until mypy supports recursive objects in combination with typevars
