# -*- coding: utf-8 -*-




import numpy as np
from ..utils import deprecated


@deprecated("The function constant of regression_models is "
            "deprecated in version 0.19.1 and will be removed in 0.22.")
def constant(x):
    x = np.asarray(x, dtype=np.float64)
    n_eval = x.shape[0]
    f = np.ones([n_eval, 1])
    return f


@deprecated("The function linear of regression_models is "
            "deprecated in version 0.19.1 and will be removed in 0.22.")
def linear(x):
    x = np.asarray(x, dtype=np.float64)
    n_eval = x.shape[0]
    f = np.hstack([np.ones([n_eval, 1]), x])
    return f


@deprecated("The function quadratic of regression_models is "
            "deprecated in version 0.19.1 and will be removed in 0.22.")
def quadratic(x):

    x = np.asarray(x, dtype=np.float64)
    n_eval, n_features = x.shape
    f = np.hstack([np.ones([n_eval, 1]), x])
    for k in range(n_features):
        f = np.hstack([f, x[:, k, np.newaxis] * x[:, k:]])

    return f
