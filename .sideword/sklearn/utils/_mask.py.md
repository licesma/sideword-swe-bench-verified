---
style: plain
---

## _get_mask {doc}
Compute the boolean mask X == missing_values.

## _get_mask#if:is_scalar_nan(value_to_mask)/if:X.dtype.kind == "f"/elif:X.dtype.kind in ("i", "u")/return {lead}
can't have NaNs in integer array.

## _get_mask#if:is_scalar_nan(value_to_mask)/if:X.dtype.kind == "f"/else/return {lead}
np.isnan does not work on object dtypes.

## _get_mask#if:is_scalar_nan(value_to_mask)/else/return {lead}
X == value_to_mask with object dtypes does not always perform
element-wise for old versions of numpy
