# -*- coding: utf-8 -*-



from .gpr import GaussianProcessRegressor
from .gpc import GaussianProcessClassifier
from . import kernels


__all__ = ['GaussianProcessRegressor', 'GaussianProcessClassifier',
           'kernels']
