
from numbers import Number

import numpy as np
from numpy import ma

from matplotlib import cbook


class ConversionError(TypeError):
    pass


class AxisInfo(object):
    def __init__(self, majloc=None, minloc=None,
                 majfmt=None, minfmt=None, label=None,
                 default_limits=None):
        self.majloc = majloc
        self.minloc = minloc
        self.majfmt = majfmt
        self.minfmt = minfmt
        self.label = label
        self.default_limits = default_limits


class ConversionInterface(object):
    @staticmethod
    def axisinfo(unit, axis):
        return None

    @staticmethod
    def default_units(x, axis):
        return None

    @staticmethod
    def convert(obj, unit, axis):
        return obj

    @staticmethod
    def is_numlike(x):
        if np.iterable(x):
            for thisx in x:
                if thisx is ma.masked:
                    continue
                return isinstance(thisx, Number)
        else:
            return isinstance(x, Number)


class Registry(dict):

    def get_converter(self, x):
        if hasattr(x, "values"):
            x = x.values
        if isinstance(x, np.ndarray):
            x = np.ma.getdata(x).ravel()
            if not x.size:
                return self.get_converter(np.array([0], dtype=x.dtype))
        try:
            return self[type(x)]
        except KeyError:
            try:
                first = cbook.safe_first_element(x)
            except (TypeError, StopIteration):
                pass
            else:
                if type(first) is not type(x):
                    return self.get_converter(first)
        return None


registry = Registry()
