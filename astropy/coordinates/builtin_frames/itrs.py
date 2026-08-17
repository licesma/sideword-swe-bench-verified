# -*- coding: utf-8 -*-

from ...utils.decorators import format_doc
from ..representation import CartesianRepresentation, CartesianDifferential
from ..baseframe import BaseCoordinateFrame, base_doc
from ..attributes import TimeAttribute
from .utils import DEFAULT_OBSTIME

__all__ = ['ITRS']


@format_doc(base_doc, components="", footer="")
class ITRS(BaseCoordinateFrame):

    default_representation = CartesianRepresentation
    default_differential = CartesianDifferential

    obstime = TimeAttribute(default=DEFAULT_OBSTIME)

    @property
    def earth_location(self):
        from ..earth import EarthLocation

        cart = self.represent_as(CartesianRepresentation)
        return EarthLocation(x=cart.x, y=cart.y, z=cart.z)

