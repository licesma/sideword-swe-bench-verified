import numpy as np

from . import is_scalar_nan
from .fixes import _object_dtype_isnan


def _get_mask(X, value_to_mask):
    if is_scalar_nan(value_to_mask):
        if X.dtype.kind == "f":
            return np.isnan(X)
        elif X.dtype.kind in ("i", "u"):
            return np.zeros(X.shape, dtype=bool)
        else:
            return _object_dtype_isnan(X)
    else:
        return np.equal(X, value_to_mask)
