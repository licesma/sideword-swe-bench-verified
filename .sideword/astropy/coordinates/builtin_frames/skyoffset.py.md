---
style: numpy
---

## <module>#import:... {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## make_skyoffset_cls {doc}

    Create a new class that is the sky offset frame for a specific class of
    origin frame. If such a class has already been created for this frame, the
    same class will be returned.

    The new class will always have component names for spherical coordinates of
    ``lon``/``lat``.

    Parameters
    ----------
    framecls : coordinate frame class (i.e., subclass of `~astropy.coordinates.BaseCoordinateFrame`)
        The class to create the SkyOffsetFrame of.

    Returns
    -------
    skyoffsetframecls : class
        The class for the new skyoffset frame.

    Notes
    -----
    This function is necessary because Astropy's frame transformations depend
    on connection between specific frame *classes*.  So each type of frame
    needs its own distinct skyoffset frame class.  This function generates
    just that class, as well as ensuring that only one example of such a class
    actually gets created in any given python session.
    

## make_skyoffset_cls#assign:framemeta {lead}
the class of a class object is the metaclass

## make_skyoffset_cls.SkyOffsetMeta {doc}

        This metaclass renames the class to be "SkyOffset<framecls>" and also
        adjusts the frame specific representation info so that spherical names
        are always "lon" and "lat" (instead of e.g. "ra" and "dec").
        

## make_skyoffset_cls.SkyOffsetMeta.__new__#assign:members['origin'] {lead}
Only 'origin' is needed here, to set the origin frame properly.

## make_skyoffset_cls.SkyOffsetMeta.__new__#assign:members['_default_representation'] {lead}
This has to be done because FrameMeta will set these attributes
to the defaults from BaseCoordinateFrame when it creates the base
SkyOffsetFrame class initially.

## make_skyoffset_cls#assign:_SkyOffsetFramecls {lead}
We need this to handle the intermediate metaclass correctly, otherwise we could
just subclass SkyOffsetFrame.

## make_skyoffset_cls.skyoffset_to_skyoffset {doc}
Transform between two skyoffset frames.

## make_skyoffset_cls.skyoffset_to_skyoffset#assign:intermediate_from {lead}
This transform goes through the parent frames on each side.
from_frame -> from_frame.origin -> to_frame.origin -> to_frame

## make_skyoffset_cls.reference_to_skyoffset {doc}
Convert a reference coordinate to an sky offset frame.

## make_skyoffset_cls.reference_to_skyoffset#assign:origin {lead}
Define rotation matrices along the position angle vector, and
relative to the origin.

## make_skyoffset_cls.skyoffset_to_reference {doc}
Convert an sky offset frame coordinate to the reference frame

## make_skyoffset_cls.skyoffset_to_reference#assign:R {lead}
use the forward transform, but just invert it

## make_skyoffset_cls.skyoffset_to_reference#return {lead}
transpose is the inverse because R is a rotation matrix

## SkyOffsetFrame.__new__#if:not (issubclass(cls, SkyOffsetFrame) and cls is not SkyOffsetFrame) {lead}
We don't want to call this method if we've already set up
an skyoffset frame for this class.

## SkyOffsetFrame.__new__#if:not (issubclass(cls, SkyOffsetFrame) and cls is not SkyOffsetFrame)/try {lead}
We get the origin argument, and handle it here.

## SkyOffsetFrame.__new__#if:super().__new__ is object.__new__ {lead}
http://stackoverflow.com/questions/19277399/why-does-object-new-work-differently-in-these-three-cases
See above for why this is necessary. Basically, because some child
may override __new__, we must override it here to never pass
arguments to the object.__new__ method.
