# -*- coding: utf-8 -*-


import numpy as np
import warnings

from .. import units as u
from ..utils.exceptions import AstropyDeprecationWarning
from ..utils import OrderedDescriptor, ShapedLikeNDArray

__all__ = ['Attribute', 'TimeAttribute', 'QuantityAttribute',
           'EarthLocationAttribute', 'CoordinateAttribute',
           'CartesianRepresentationAttribute',
           'DifferentialAttribute']


class Attribute(OrderedDescriptor):

    _class_attribute_ = 'frame_attributes'
    _name_attribute_ = 'name'
    name = '<unbound>'

    def __init__(self, default=None, secondary_attribute=''):
        self.default = default
        self.secondary_attribute = secondary_attribute
        super().__init__()

    def convert_input(self, value):
        return value, False

    def __get__(self, instance, frame_cls=None):
        if instance is None:
            out = self.default
        else:
            out = getattr(instance, '_' + self.name, self.default)
            if out is None:
                out = getattr(instance, self.secondary_attribute, self.default)

        out, converted = self.convert_input(out)
        if instance is not None:
            instance_shape = getattr(instance, 'shape', None)
            if instance_shape is not None and (getattr(out, 'size', 1) > 1 and
                                               out.shape != instance_shape):
                try:
                    if isinstance(out, ShapedLikeNDArray):
                        out = out._apply(np.broadcast_to, shape=instance_shape,
                                         subok=True)
                    else:
                        out = np.broadcast_to(out, instance_shape, subok=True)
                except ValueError:
                    raise ValueError(
                        "attribute {0} should be scalar or have shape {1}, "
                        "but is has shape {2} and could not be broadcast."
                        .format(self.name, instance_shape, out.shape))

                converted = True

            if converted:
                setattr(instance, '_' + self.name, out)

        return out

    def __set__(self, instance, val):
        raise AttributeError('Cannot set frame attribute')


class TimeAttribute(Attribute):

    def convert_input(self, value):

        from ..time import Time

        if value is None:
            return None, False

        if isinstance(value, Time):
            out = value
            converted = False
        else:
            try:
                out = Time(value)
            except Exception as err:
                raise ValueError(
                    'Invalid time input {0}={1!r}\n{2}'.format(self.name,
                                                               value, err))
            converted = True

        if out.shape:
            out.writeable = False
        return out, converted


class CartesianRepresentationAttribute(Attribute):

    def __init__(self, default=None, secondary_attribute='', unit=None):
        super().__init__(default, secondary_attribute)
        self.unit = unit

    def convert_input(self, value):

        if (isinstance(value, list) and len(value) == 3 and
                all(v == 0 for v in value) and self.unit is not None):
            return CartesianRepresentation(np.zeros(3) * self.unit), True
        else:
            if hasattr(value, 'xyz') and value.xyz.unit == self.unit:
                return value, False

            converted = True
            value = getattr(value, 'xyz', value)
            if not hasattr(value, 'unit'):
                raise TypeError('tried to set a {0} with something that does '
                                'not have a unit.'
                                .format(self.__class__.__name__))

            value = value.to(self.unit)

            cartrep = CartesianRepresentation(value, copy=False)
            return cartrep, converted


class QuantityAttribute(Attribute):

    def __init__(self, default=None, secondary_attribute='', unit=None, shape=None):
        super().__init__(default, secondary_attribute)
        self.unit = unit
        self.shape = shape

    def convert_input(self, value):
        if np.all(value == 0) and self.unit is not None:
            return u.Quantity(np.zeros(self.shape), self.unit), True
        else:
            if not hasattr(value, 'unit'):
                raise TypeError('Tried to set a QuantityAttribute with '
                                'something that does not have a unit.')
            oldvalue = value
            value = u.Quantity(oldvalue, self.unit, copy=False)
            if self.shape is not None and value.shape != self.shape:
                raise ValueError('The provided value has shape "{0}", but '
                                 'should have shape "{1}"'.format(value.shape,
                                                                  self.shape))
            converted = oldvalue is not value
            return value, converted


class EarthLocationAttribute(Attribute):

    def convert_input(self, value):

        if value is None:
            return None, False
        elif isinstance(value, EarthLocation):
            return value, False
        else:
            from .builtin_frames import ITRS

            if not hasattr(value, 'transform_to'):
                raise ValueError('"{0}" was passed into an '
                                 'EarthLocationAttribute, but it does not have '
                                 '"transform_to" method'.format(value))
            itrsobj = value.transform_to(ITRS)
            return itrsobj.earth_location, True


class CoordinateAttribute(Attribute):

    def __init__(self, frame, default=None, secondary_attribute=''):
        self._frame = frame
        super().__init__(default, secondary_attribute)

    def convert_input(self, value):
        if value is None:
            return None, False
        elif isinstance(value, self._frame):
            return value, False
        else:
            if not hasattr(value, 'transform_to'):
                raise ValueError('"{0}" was passed into a '
                                 'CoordinateAttribute, but it does not have '
                                 '"transform_to" method'.format(value))
            transformedobj = value.transform_to(self._frame)
            if hasattr(transformedobj, 'frame'):
                transformedobj = transformedobj.frame
            return transformedobj, True


class DifferentialAttribute(Attribute):

    def __init__(self, default=None, allowed_classes=None,
                 secondary_attribute=''):

        if allowed_classes is not None:
            self.allowed_classes = tuple(allowed_classes)
        else:
            self.allowed_classes = BaseDifferential

        super().__init__(default, secondary_attribute)

    def convert_input(self, value):

        if not isinstance(value, self.allowed_classes):
            raise TypeError('Tried to set a DifferentialAttribute with '
                            'an unsupported Differential type {0}. Allowed '
                            'classes are: {1}'
                            .format(value.__class__,
                                    self.allowed_classes))

        return value, True


class FrameAttribute(Attribute):

    def __init__(self, *args, **kwargs):
        warnings.warn("FrameAttribute has been renamed to Attribute.",
                      AstropyDeprecationWarning)
        super().__init__(*args, **kwargs)


class TimeFrameAttribute(TimeAttribute):

    def __init__(self, *args, **kwargs):
        warnings.warn("TimeFrameAttribute has been renamed to TimeAttribute.",
                      AstropyDeprecationWarning)
        super().__init__(*args, **kwargs)


class QuantityFrameAttribute(QuantityAttribute):

    def __init__(self, *args, **kwargs):
        warnings.warn("QuantityFrameAttribute has been renamed to "
                      "QuantityAttribute.", AstropyDeprecationWarning)
        super().__init__(*args, **kwargs)


class CartesianRepresentationFrameAttribute(CartesianRepresentationAttribute):

    def __init__(self, *args, **kwargs):
        warnings.warn("CartesianRepresentationFrameAttribute has been renamed "
                      "to CartesianRepresentationAttribute.",
                      AstropyDeprecationWarning)
        super().__init__(*args, **kwargs)


from .earth import EarthLocation
from .representation import CartesianRepresentation, BaseDifferential
