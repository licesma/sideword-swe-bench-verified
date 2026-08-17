from ._rbm import *  # noqa
from ..utils.deprecation import _raise_dep_warning_if_not_pytest


deprecated_path = 'sklearn.neural_network.rbm'
correct_path = 'sklearn.neural_network'

_raise_dep_warning_if_not_pytest(deprecated_path, correct_path)
