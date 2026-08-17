---
style: numpy
---

## SkyCoordInfo {doc}

    Container for meta information like name, description, format.  This is
    required when the object is used as a mixin column within a table, but can
    be used as a general way to store meta information.
    

## SkyCoordInfo.attrs_from_parent#item:"unit" {trail}
Unit is read-only

## SkyCoordInfo._represent_as_dict#if:isinstance(sc.data, UnitSphericalRepresentation) {lead}
Don't output distance unless it's actually distance.

## SkyCoordInfo._represent_as_dict#if:diff is not None/if:isinstance(diff, RadialDifferential) {lead}
Don't output proper motions if they haven't been specified.

## SkyCoordInfo._represent_as_dict#if:diff is not None/if:isinstance(diff, RadialDifferential)/elif:isinstance( diff, (UnitSphericalDifferential, UnitSphericalCosLatDifferential) ) {lead}
Don't output radial velocity unless it's actually velocity.

## SkyCoordInfo._represent_as_dict#assign:out["frame"] {post}
Note that sc.info.unit is a fake composite unit (e.g. 'deg,deg,None'
or None,None,m) and is not stored.  The individual attributes have
units.

## SkyCoordInfo.new_like {doc}

        Return a new SkyCoord instance which is consistent with the input
        SkyCoord objects ``skycoords`` and has ``length`` rows.  Being
        "consistent" is defined as being able to set an item from one to each of
        the rest without any exception being raised.

        This is intended for creating a new SkyCoord instance whose elements can
        be set in-place for table operations like join or vstack.  This is used
        when a SkyCoord object is used as a mixin column in an astropy Table.

        The data values are not predictable and it is expected that the consumer
        of the object will fill in all values.

        Parameters
        ----------
        skycoords : list
            List of input SkyCoord objects
        length : int
            Length of the output skycoord object
        metadata_conflicts : str ('warn'|'error'|'silent')
            How to handle metadata conflicts
        name : str
            Output name (sets output skycoord.info.name)

        Returns
        -------
        skycoord : |SkyCoord| (or subclass)
            Instance of this class consistent with ``skycoords``

        

## SkyCoordInfo.new_like#assign:attrs {lead}
Get merged info attributes like shape, dtype, format, description, etc.

## SkyCoordInfo.new_like#assign:indexes {lead}
Make a new SkyCoord object with the desired length and attributes
by using the _apply / __getitem__ machinery to effectively return
skycoord0[[0, 0, ..., 0, 0]]. This will have the all the right frame
attributes with the right shape.

## SkyCoordInfo.new_like#for:skycoord in skycoords[1:] {lead}
Use __setitem__ machinery to check for consistency of all skycoords

## SkyCoordInfo.new_like#for:attr in ("name", "meta", "description") {lead}
Set (merged) info attributes

## SkyCoord.info {lead}
Declare that SkyCoord can be used as a Table column by defining the
info property.

## SkyCoord._extra_frameattr_names {lead}
these are frame attributes set on this SkyCoord but *not* a part of
the frame object this SkyCoord contains

## SkyCoord.__init__#if:len(args) == 1 and len(kwargs) == 0 and isinstance(args[0], (BaseCoordinateFrame, SkyCoord)) {lead}
If all that is passed in is a frame instance that already has data,
we should bypass all of the parsing and logic below. This is here
to make this the fastest way to create a SkyCoord instance. Many of
the classmethods implemented for performance enhancements will use
this as the initialization path

## SkyCoord.__init__#if:len(args) == 1 and len(kwargs) == 0 and isinstance(args[0], (BaseCoordinateFrame, SkyCoord))/if:isinstance(coords, SkyCoord)/for:attr_name in self._extra_frameattr_names {lead}
Copy over any extra frame attributes

## SkyCoord.__init__#if:len(args) == 1 and len(kwargs) == 0 and isinstance(args[0], (BaseCoordinateFrame, SkyCoord))/if:isinstance(coords, SkyCoord)/for:attr_name in self._extra_frameattr_names/call:setattr {lead}
Setting it will also validate it.

## SkyCoord.__init__#if:len(args) == 1 and len(kwargs) == 0 and isinstance(args[0], (BaseCoordinateFrame, SkyCoord))/else/assign:frame_cls, frame_kwargs {lead}
Get the frame instance without coordinate data but with all frame
attributes set - these could either have been passed in with the
frame as an instance, or passed in as kwargs here

## SkyCoord.__init__#if:len(args) == 1 and len(kwargs) == 0 and isinstance(args[0], (BaseCoordinateFrame, SkyCoord))/else/assign:args {lead}
Parse the args and kwargs to assemble a sanitized and validated
kwargs dict for initializing attributes for this object and for
creating the internal self._sky_coord_frame object

## SkyCoord.__init__#if:len(args) == 1 and len(kwargs) == 0 and isinstance(args[0], (BaseCoordinateFrame, SkyCoord))/else/assign:args/arg:args {trail}
Make it mutable

## SkyCoord.__init__#if:len(args) == 1 and len(kwargs) == 0 and isinstance(args[0], (BaseCoordinateFrame, SkyCoord))/else/for:attr in skycoord_kwargs {lead}
In the above two parsing functions, these kwargs were identified
as valid frame attributes for *some* frame, but not the frame that
this SkyCoord will have. We keep these attributes as special
skycoord frame attributes:

## SkyCoord.__init__#if:len(args) == 1 and len(kwargs) == 0 and isinstance(args[0], (BaseCoordinateFrame, SkyCoord))/else/for:attr in skycoord_kwargs/call:setattr {lead}
Setting it will also validate it.

## SkyCoord.__init__#if:len(args) == 1 and len(kwargs) == 0 and isinstance(args[0], (BaseCoordinateFrame, SkyCoord))/else/call:frame_kwargs.update {lead}
Finally make the internal coordinate object.

## SkyCoord.__eq__ {doc}
Equality operator for SkyCoord.

        This implements strict equality and requires that the frames are
        equivalent, extra frame attributes are equivalent, and that the
        representation data are exactly equal.
        

## SkyCoord.__eq__#for:attr in self._extra_frameattr_names | value._extra_frameattr_names {lead}
Make sure that any extra frame attribute names are equivalent.

## SkyCoord._apply {doc}
Create a new instance, applying a method to the underlying data.

        In typical usage, the method is any of the shape-changing methods for
        `~numpy.ndarray` (``reshape``, ``swapaxes``, etc.), as well as those
        picking particular elements (``__getitem__``, ``take``, etc.), which
        are all defined in `~astropy.utils.shapes.ShapedLikeNDArray`. It will be
        applied to the underlying arrays in the representation (e.g., ``x``,
        ``y``, and ``z`` for `~astropy.coordinates.CartesianRepresentation`),
        as well as to any frame attributes that have a shape, with the results
        used to create a new instance.

        Internally, it is also used to apply functions to the above parts
        (in particular, `~numpy.broadcast_to`).

        Parameters
        ----------
        method : str or callable
            If str, it is the name of a method that is applied to the internal
            ``components``. If callable, the function is applied.
        *args
            Any positional arguments for ``method``.
        **kwargs : dict
            Any keyword arguments for ``method``.
        

## SkyCoord._apply#assign:new {lead}
create a new but empty instance, and copy over stuff

## SkyCoord._apply#for:attr in self._extra_frameattr_names/if:getattr(value, "shape", ())/elif:method == "copy" or method == "flatten"/assign:value {lead}
flatten should copy also for a single element array, but
we cannot use it directly for array scalars, since it
always returns a one-dimensional array. So, just copy.

## SkyCoord._apply#if:"info" in self.__dict__ {lead}
Copy other 'info' attr only if it has actually been defined.
See PR #3898 for further explanation and justification, along
with Quantity.__array_finalize__

## SkyCoord.__setitem__ {doc}
Implement self[item] = value for SkyCoord.

        The right hand ``value`` must be strictly consistent with self:
        - Identical class
        - Equivalent frames
        - Identical representation_types
        - Identical representation differentials keys
        - Identical frame attributes
        - Identical "extra" frame attributes (e.g. obstime for an ICRS coord)

        With these caveats the setitem ends up as effectively a setitem on
        the representation data.

          self.frame.data[item] = value.frame.data
        

## SkyCoord.__setitem__#for:attr in self._extra_frameattr_names | value._extra_frameattr_names {lead}
Make sure that any extra frame attribute names are equivalent.

## SkyCoord.__setitem__#assign:self._sky_coord_frame[item] {lead}
Set the frame values.  This checks frame equivalence and also clears
the cache to ensure that the object is not in an inconsistent state.

## SkyCoord.insert {doc}

        Insert coordinate values before the given indices in the object and
        return a new Frame object.

        The values to be inserted must conform to the rules for in-place setting
        of |SkyCoord| objects.

        The API signature matches the ``np.insert`` API, but is more limited.
        The specification of insert index ``obj`` must be a single integer,
        and the ``axis`` must be ``0`` for simple insertion before the index.

        Parameters
        ----------
        obj : int
            Integer index before which ``values`` is inserted.
        values : array-like
            Value(s) to insert.  If the type of ``values`` is different
            from that of quantity, ``values`` is converted to the matching type.
        axis : int, optional
            Axis along which to insert ``values``.  Default is 0, which is the
            only allowed value and will insert a row.

        Returns
        -------
        out : `~astropy.coordinates.SkyCoord` instance
            New coordinate object with inserted value(s)

        

## SkyCoord.insert#try {lead}
Validate inputs: obj arg is integer, axis=0, self is not a scalar, and
input index is in bounds.

## SkyCoord.insert#if:idx0 < 0 {lead}
Turn negative index into positive

## SkyCoord.insert#assign:out {lead}
Finally make the new object with the correct length and set values for the
three sections, before insert, the insert, and after the insert.

## SkyCoord.insert#assign:out[:idx0] {lead}
Set the output values. This is where validation of `values` takes place to ensure
that it can indeed be inserted.

## SkyCoord.is_transformable_to {doc}

        Determines if this coordinate frame can be transformed to another
        given frame.

        Parameters
        ----------
        new_frame : frame class, frame object, or str
            The proposed frame to transform into.

        Returns
        -------
        transformable : bool or str
            `True` if this can be transformed to ``new_frame``, `False` if
            not, or the string 'same' if ``new_frame`` is the same system as
            this object but no transformation is defined.

        Notes
        -----
        A return value of 'same' means the transformation will work, but it will
        just give back a copy of this object.  The intended usage is::

            if coord.is_transformable_to(some_unknown_frame):
                coord2 = coord.transform_to(some_unknown_frame)

        This will work even if ``some_unknown_frame``  turns out to be the same
        frame class as ``coord``.  This is intended for cases where the frame
        is the same regardless of the frame attributes (e.g. ICRS), but be
        aware that it *might* also indicate that someone forgot to define the
        transformation between two objects of the same frame class but with
        different attributes.
        

## SkyCoord.is_transformable_to#assign:new_frame {lead}
TODO! like matplotlib, do string overrides for modified methods

## SkyCoord.transform_to {doc}
Transform this coordinate to a new frame.

        The precise frame transformed to depends on ``merge_attributes``.
        If `False`, the destination frame is used exactly as passed in.
        But this is often not quite what one wants.  E.g., suppose one wants to
        transform an ICRS coordinate that has an obstime attribute to FK4; in
        this case, one likely would want to use this information. Thus, the
        default for ``merge_attributes`` is `True`, in which the precedence is
        as follows: (1) explicitly set (i.e., non-default) values in the
        destination frame; (2) explicitly set values in the source; (3) default
        value in the destination frame.

        Note that in either case, any explicitly set attributes on the source
        |SkyCoord| that are not part of the destination frame's definition are
        kept (stored on the resulting |SkyCoord|), and thus one can round-trip
        (e.g., from FK4 to ICRS to FK4 without losing obstime).

        Parameters
        ----------
        frame : str, `~astropy.coordinates.BaseCoordinateFrame` class or instance, or |SkyCoord| instance
            The frame to transform this coordinate into.  If a |SkyCoord|, the
            underlying frame is extracted, and all other information ignored.
        merge_attributes : bool, optional
            Whether the default attributes in the destination frame are allowed
            to be overridden by explicitly set attributes in the source
            (see note above; default: `True`).

        Returns
        -------
        coord : |SkyCoord|
            A new object with this coordinate represented in the `frame` frame.

        Raises
        ------
        ValueError
            If there is no possible transformation route.

        

## SkyCoord.transform_to#try {lead}
Frame name (string) or frame class?  Coerce into an instance.

## SkyCoord.transform_to#if:isinstance(frame, SkyCoord)/assign:frame {trail}
Change to underlying coord frame instance

## SkyCoord.transform_to#if:isinstance(frame, BaseCoordinateFrame)/for:attr in frame_transform_graph.frame_attributes {lead}
Get frame attributes, allowing defaults to be overridden by
explicitly set attributes of the source if ``merge_attributes``.

## SkyCoord.transform_to#assign:trans {lead}
Get the composite transform to the new frame

## SkyCoord.transform_to#assign:generic_frame {lead}
Make a generic frame which will accept all the frame kwargs that
are provided and allow for transforming through intermediate frames
which may require one or more of those kwargs.

## SkyCoord.transform_to#assign:new_coord {lead}
Do the transformation, returning a coordinate frame of the desired
final type (not generic).

## SkyCoord.transform_to#for:attr in set(new_coord.frame_attributes) & set(frame_kwargs.keys()) {lead}
Finally make the new SkyCoord object from the `new_coord` and
remaining frame_kwargs that are not frame_attributes in `new_coord`.

## SkyCoord.transform_to#call:frame_kwargs.pop {lead}
Always remove the origin frame attribute, as that attribute only makes
sense with a SkyOffsetFrame (in which case it will be stored on the frame).
See gh-11277.
TODO: Should it be a property of the frame attribute that it can
or cannot be stored on a SkyCoord?

## SkyCoord.apply_space_motion {doc}
Compute the position to a new time using the velocities.

        Compute the position of the source represented by this coordinate object
        to a new time using the velocities stored in this object and assuming
        linear space motion (including relativistic corrections). This is
        sometimes referred to as an "epoch transformation".

        The initial time before the evolution is taken from the ``obstime``
        attribute of this coordinate.  Note that this method currently does not
        support evolving coordinates where the *frame* has an ``obstime`` frame
        attribute, so the ``obstime`` is only used for storing the before and
        after times, not actually as an attribute of the frame. Alternatively,
        if ``dt`` is given, an ``obstime`` need not be provided at all.

        Parameters
        ----------
        new_obstime : `~astropy.time.Time`, optional
            The time at which to evolve the position to. Requires that the
            ``obstime`` attribute be present on this frame.
        dt : `~astropy.units.Quantity`, `~astropy.time.TimeDelta`, optional
            An amount of time to evolve the position of the source. Cannot be
            given at the same time as ``new_obstime``.

        Returns
        -------
        new_coord : |SkyCoord|
            A new coordinate object with the evolved location of this coordinate
            at the new time.  ``obstime`` will be set on this object to the new
            time only if ``self`` also has ``obstime``.
        

## SkyCoord.apply_space_motion#if:"s" not in self.frame.data.differentials {lead}
Validate that we have velocity info

## SkyCoord.apply_space_motion#if:new_obstime is not None and self.obstime is None/raise:ValueError {lead}
If no obstime is already on this object, raise an error if a new
obstime is passed: we need to know the time / epoch at which the
the position / velocity were measured initially

## SkyCoord.apply_space_motion#assign:t1~1 {lead}
Compute t1 and t2, the times used in the starpm call, which *only*
uses them to compute a delta-time

## SkyCoord.apply_space_motion#if:dt is None/assign:t2 {lead}
self.obstime is not None and new_obstime is not None b/c of above
checks

## SkyCoord.apply_space_motion#if:dt is None/else/if:t1 is None {lead}
new_obstime is definitely None b/c of the above checks

## SkyCoord.apply_space_motion#if:dt is None/else/if:t1 is None/assign:t1 {lead}
MAGIC NUMBER: if the current SkyCoord object has no obstime,
assume J2000 to do the dt offset. This is not actually used
for anything except a delta-t in starpm, so it's OK that it's
not necessarily the "real" obstime

## SkyCoord.apply_space_motion#if:dt is None/else/if:t1 is None/assign:new_obstime {trail}
we don't actually know the initial obstime

## SkyCoord.apply_space_motion#assign:t1~2 {lead}
starpm wants tdb time

## SkyCoord.apply_space_motion#assign:icrsrep {lead}
proper motion in RA should not include the cos(dec) term, see the
erfa function eraStarpv, comment (4).  So we convert to the regular
spherical differentials.

## SkyCoord.apply_space_motion#try~1/except:u.UnitConversionError {trail}
No distance: set to 0 by convention

## SkyCoord.apply_space_motion#try~2/except:u.UnitConversionError {trail}
No RV

## SkyCoord.apply_space_motion#assign:frattrs {lead}
Update the obstime of the returned SkyCoord, and need to carry along
the frame attributes

## SkyCoord.apply_space_motion#assign:result.differential_type {lead}
Without this the output might not have the right differential type.
Not sure if this fixes the problem or just hides it.  See #11932

## SkyCoord._is_name {doc}

        Returns whether a string is one of the aliases for the frame.
        

## SkyCoord.__getattr__ {doc}

        Overrides getattr to return coordinates that this can be transformed
        to, based on the alias attr in the primary transform graph.
        

## SkyCoord.__getattr__#if:"_sky_coord_frame" in self.__dict__/if:self._is_name(attr)/return {trail}
Should this be a deepcopy of self?

## SkyCoord.__getattr__#if:"_sky_coord_frame" in self.__dict__/if:attr in frame_transform_graph.frame_attributes {lead}
Anything in the set of all possible frame_attr_names is handled
here. If the attr is relevant for the current frame then delegate
to self.frame otherwise get it from self._<attr>.

## SkyCoord.__getattr__#if:"_sky_coord_frame" in self.__dict__/if:not attr.startswith("_") and hasattr(self._sky_coord_frame, attr) {lead}
Some attributes might not fall in the above category but still
are available through self._sky_coord_frame.

## SkyCoord.__getattr__#if:"_sky_coord_frame" in self.__dict__/assign:frame_cls {lead}
Try to interpret as a new frame for transforming.

## SkyCoord.__getattr__#return {lead}
Call __getattribute__; this will give correct exception.

## SkyCoord.__setattr__#if:"_sky_coord_frame" in self.__dict__ {lead}
This is to make anything available through __getattr__ immutable

## SkyCoord.__setattr__#if:attr in frame_transform_graph.frame_attributes/call:super().__setattr__ {lead}
All possible frame attributes can be set, but only via a private
variable.  See __getattr__ above.

## SkyCoord.__setattr__#if:attr in frame_transform_graph.frame_attributes/call:frame_transform_graph.frame_attributes[attr].__get__ {lead}
Validate it

## SkyCoord.__setattr__#if:attr in frame_transform_graph.frame_attributes/assign:self._extra_frameattr_names {lead}
And add to set of extra attributes

## SkyCoord.__setattr__#if:attr in frame_transform_graph.frame_attributes/else/call:super().__setattr__ {lead}
Otherwise, do the standard Python attribute setting

## SkyCoord.__delattr__#if:"_sky_coord_frame" in self.__dict__ {lead}
mirror __setattr__ above

## SkyCoord.__delattr__#if:attr in frame_transform_graph.frame_attributes/call:super().__delattr__ {lead}
All possible frame attributes can be deleted, but need to remove
the corresponding private variable.  See __getattr__ above.

## SkyCoord.__delattr__#if:attr in frame_transform_graph.frame_attributes/assign:self._extra_frameattr_names {lead}
Also remove it from the set of extra attributes

## SkyCoord.__delattr__#if:attr in frame_transform_graph.frame_attributes/else/call:super().__delattr__ {lead}
Otherwise, do the standard Python attribute setting

## SkyCoord.__dir__ {doc}
Original dir() behavior, plus frame attributes and transforms.

        This dir includes:
        - All attributes of the SkyCoord class
        - Coordinate transforms available by aliases
        - Attribute / methods of the underlying self.frame objects
        

## SkyCoord.__dir__#for:name in frame_transform_graph.get_names() {lead}
determine the aliases that this can be transformed to.

## SkyCoord.__dir__#call:dir_values.update~1 {lead}
Add public attributes of self.frame

## SkyCoord.__dir__#call:dir_values.update~2 {lead}
Add all possible frame attributes

## SkyCoord.to_string {doc}

        A string representation of the coordinates.

        The default styles definitions are::

          'decimal': 'lat': {'decimal': True, 'unit': "deg"}
                     'lon': {'decimal': True, 'unit': "deg"}
          'dms': 'lat': {'unit': "deg"}
                 'lon': {'unit': "deg"}
          'hmsdms': 'lat': {'alwayssign': True, 'pad': True, 'unit': "deg"}
                    'lon': {'pad': True, 'unit': "hour"}

        See :meth:`~astropy.coordinates.Angle.to_string` for details and
        keyword arguments (the two angles forming the coordinates are are
        both :class:`~astropy.coordinates.Angle` instances). Keyword
        arguments have precedence over the style defaults and are passed
        to :meth:`~astropy.coordinates.Angle.to_string`.

        Parameters
        ----------
        style : {'hmsdms', 'dms', 'decimal'}
            The formatting specification to use. These encode the three most
            common ways to represent coordinates. The default is `decimal`.
        **kwargs
            Keyword args passed to :meth:`~astropy.coordinates.Angle.to_string`.
        

## SkyCoord.to_table#for:key, value in self_as_dict.items() {lead}
Record attributes that have the same length as self as columns in the
table, and the other attributes as table metadata.  This matches
table.serialize._represent_mixin_as_column().

## SkyCoord.is_equivalent_frame {doc}

        Checks if this object's frame as the same as that of the ``other``
        object.

        To be the same frame, two objects must be the same frame class and have
        the same frame attributes. For two |SkyCoord| objects, *all* of the
        frame attributes have to match, not just those relevant for the object's
        frame.

        Parameters
        ----------
        other : SkyCoord or BaseCoordinateFrame
            The other object to check.

        Returns
        -------
        isequiv : bool
            True if the frames are the same, False if not.

        Raises
        ------
        TypeError
            If ``other`` isn't a |SkyCoord| or a subclass of
            `~astropy.coordinates.BaseCoordinateFrame`.
        

## SkyCoord.is_equivalent_frame#if:isinstance(other, BaseCoordinateFrame)/else/raise:TypeError {lead}
not a BaseCoordinateFrame nor a SkyCoord object

## SkyCoord.separation {lead}
High-level convenience methods

## SkyCoord.separation {doc}

        Computes on-sky separation between this coordinate and another.

        .. note::

            If the ``other`` coordinate object is in a different frame, it is
            first transformed to the frame of this object. This can lead to
            unintuitive behavior if not accounted for. Particularly of note is
            that ``self.separation(other)`` and ``other.separation(self)`` may
            not give the same answer in this case.

        For more on how to use this (and related) functionality, see the
        examples in :doc:`astropy:/coordinates/matchsep`.

        Parameters
        ----------
        other : `~astropy.coordinates.SkyCoord` or `~astropy.coordinates.BaseCoordinateFrame`
            The coordinate to get the separation to.

        Returns
        -------
        sep : `~astropy.coordinates.Angle`
            The on-sky separation between this and the ``other`` coordinate.

        Notes
        -----
        The separation is calculated using the Vincenty formula, which
        is stable at all locations, including poles and antipodes [1]_.

        .. [1] https://en.wikipedia.org/wiki/Great-circle_distance

        

## SkyCoord.separation#assign:sep {lead}
Get the separation as a Quantity, convert to Angle in degrees

## SkyCoord.separation_3d {doc}

        Computes three dimensional separation between this coordinate
        and another.

        For more on how to use this (and related) functionality, see the
        examples in :doc:`astropy:/coordinates/matchsep`.

        Parameters
        ----------
        other : `~astropy.coordinates.SkyCoord` or `~astropy.coordinates.BaseCoordinateFrame`
            The coordinate to get the separation to.

        Returns
        -------
        sep : `~astropy.coordinates.Distance`
            The real-space distance between these two coordinates.

        Raises
        ------
        ValueError
            If this or the other coordinate do not have distances.
        

## SkyCoord.spherical_offsets_to {doc}

        Computes angular offsets to go *from* this coordinate *to* another.

        Parameters
        ----------
        tocoord : `~astropy.coordinates.BaseCoordinateFrame`
            The coordinate to find the offset to.

        Returns
        -------
        lon_offset : `~astropy.coordinates.Angle`
            The angular offset in the longitude direction. The definition of
            "longitude" depends on this coordinate's frame (e.g., RA for
            equatorial coordinates).
        lat_offset : `~astropy.coordinates.Angle`
            The angular offset in the latitude direction. The definition of
            "latitude" depends on this coordinate's frame (e.g., Dec for
            equatorial coordinates).

        Raises
        ------
        ValueError
            If the ``tocoord`` is not in the same frame as this one. This is
            different from the behavior of the `separation`/`separation_3d`
            methods because the offset components depend critically on the
            specific choice of frame.

        Notes
        -----
        This uses the sky offset frame machinery, and hence will produce a new
        sky offset frame if one does not already exist for this object's frame
        class.

        See Also
        --------
        separation :
            for the *total* angular offset (not broken out into components).
        position_angle :
            for the direction of the offset.

        

## SkyCoord.spherical_offsets_by {doc}

        Computes the coordinate that is a specified pair of angular offsets away
        from this coordinate.

        Parameters
        ----------
        d_lon : angle-like
            The angular offset in the longitude direction. The definition of
            "longitude" depends on this coordinate's frame (e.g., RA for
            equatorial coordinates).
        d_lat : angle-like
            The angular offset in the latitude direction. The definition of
            "latitude" depends on this coordinate's frame (e.g., Dec for
            equatorial coordinates).

        Returns
        -------
        newcoord : `~astropy.coordinates.SkyCoord`
            The coordinates for the location that corresponds to offsetting by
            ``d_lat`` in the latitude direction and ``d_lon`` in the longitude
            direction.

        Notes
        -----
        This internally uses `~astropy.coordinates.SkyOffsetFrame` to do the
        transformation. For a more complete set of transform offsets, use
        `~astropy.coordinates.SkyOffsetFrame` or `~astropy.wcs.WCS` manually.
        This specific method can be reproduced by doing
        ``SkyCoord(SkyOffsetFrame(d_lon, d_lat, origin=self.frame).transform_to(self))``.

        See Also
        --------
        spherical_offsets_to : compute the angular offsets to another coordinate
        directional_offset_by : offset a coordinate by an angle in a direction
        

## SkyCoord.directional_offset_by {doc}

        Computes coordinates at the given offset from this coordinate.

        Parameters
        ----------
        position_angle : `~astropy.coordinates.Angle`
            position_angle of offset
        separation : `~astropy.coordinates.Angle`
            offset angular separation

        Returns
        -------
        newpoints : `~astropy.coordinates.SkyCoord`
            The coordinates for the location that corresponds to offsetting by
            the given `position_angle` and `separation`.

        Notes
        -----
        Returned SkyCoord frame retains only the frame attributes that are for
        the resulting frame type.  (e.g. if the input frame is
        `~astropy.coordinates.ICRS`, an ``equinox`` value will be retained, but
        an ``obstime`` will not.)

        For a more complete set of transform offsets, use `~astropy.wcs.WCS`.
        `~astropy.coordinates.SkyCoord.skyoffset_frame()` can also be used to
        create a spherical frame with (lat=0, lon=0) at a reference point,
        approximating an xy cartesian system for small offsets. This method
        is distinct in that it is accurate on the sphere.

        See Also
        --------
        position_angle : inverse operation for the ``position_angle`` component
        separation : inverse operation for the ``separation`` component

        

## SkyCoord.match_to_catalog_sky {doc}

        Finds the nearest on-sky matches of this coordinate in a set of
        catalog coordinates.

        For more on how to use this (and related) functionality, see the
        examples in :doc:`astropy:/coordinates/matchsep`.

        Parameters
        ----------
        catalogcoord : `~astropy.coordinates.SkyCoord` or `~astropy.coordinates.BaseCoordinateFrame`
            The base catalog in which to search for matches. Typically this
            will be a coordinate object that is an array (i.e.,
            ``catalogcoord.isscalar == False``)
        nthneighbor : int, optional
            Which closest neighbor to search for.  Typically ``1`` is
            desired here, as that is correct for matching one set of
            coordinates to another. The next likely use case is ``2``,
            for matching a coordinate catalog against *itself* (``1``
            is inappropriate because each point will find itself as the
            closest match).

        Returns
        -------
        idx : int array
            Indices into ``catalogcoord`` to get the matched points for
            each of this object's coordinates. Shape matches this
            object.
        sep2d : `~astropy.coordinates.Angle`
            The on-sky separation between the closest match for each
            element in this object in ``catalogcoord``. Shape matches
            this object.
        dist3d : `~astropy.units.Quantity` ['length']
            The 3D distance between the closest match for each element
            in this object in ``catalogcoord``. Shape matches this
            object. Unless both this and ``catalogcoord`` have associated
            distances, this quantity assumes that all sources are at a
            distance of 1 (dimensionless).

        Notes
        -----
        This method requires `SciPy <https://www.scipy.org/>`_ to be
        installed or it will fail.

        See Also
        --------
        astropy.coordinates.match_coordinates_sky
        SkyCoord.match_to_catalog_3d
        

## SkyCoord.match_to_catalog_3d {doc}

        Finds the nearest 3-dimensional matches of this coordinate to a set
        of catalog coordinates.

        This finds the 3-dimensional closest neighbor, which is only different
        from the on-sky distance if ``distance`` is set in this object or the
        ``catalogcoord`` object.

        For more on how to use this (and related) functionality, see the
        examples in :doc:`astropy:/coordinates/matchsep`.

        Parameters
        ----------
        catalogcoord : `~astropy.coordinates.SkyCoord` or `~astropy.coordinates.BaseCoordinateFrame`
            The base catalog in which to search for matches. Typically this
            will be a coordinate object that is an array (i.e.,
            ``catalogcoord.isscalar == False``)
        nthneighbor : int, optional
            Which closest neighbor to search for.  Typically ``1`` is
            desired here, as that is correct for matching one set of
            coordinates to another.  The next likely use case is
            ``2``, for matching a coordinate catalog against *itself*
            (``1`` is inappropriate because each point will find
            itself as the closest match).

        Returns
        -------
        idx : int array
            Indices into ``catalogcoord`` to get the matched points for
            each of this object's coordinates. Shape matches this
            object.
        sep2d : `~astropy.coordinates.Angle`
            The on-sky separation between the closest match for each
            element in this object in ``catalogcoord``. Shape matches
            this object.
        dist3d : `~astropy.units.Quantity` ['length']
            The 3D distance between the closest match for each element
            in this object in ``catalogcoord``. Shape matches this
            object.

        Notes
        -----
        This method requires `SciPy <https://www.scipy.org/>`_ to be
        installed or it will fail.

        See Also
        --------
        astropy.coordinates.match_coordinates_3d
        SkyCoord.match_to_catalog_sky
        

## SkyCoord.search_around_sky {doc}

        Searches for all coordinates in this object around a supplied set of
        points within a given on-sky separation.

        This is intended for use on `~astropy.coordinates.SkyCoord` objects
        with coordinate arrays, rather than a scalar coordinate.  For a scalar
        coordinate, it is better to use
        `~astropy.coordinates.SkyCoord.separation`.

        For more on how to use this (and related) functionality, see the
        examples in :doc:`astropy:/coordinates/matchsep`.

        Parameters
        ----------
        searcharoundcoords : coordinate-like
            The coordinates to search around to try to find matching points in
            this |SkyCoord|. This should be an object with array coordinates,
            not a scalar coordinate object.
        seplimit : `~astropy.units.Quantity` ['angle']
            The on-sky separation to search within.

        Returns
        -------
        idxsearcharound : int array
            Indices into ``searcharoundcoords`` that match the
            corresponding elements of ``idxself``. Shape matches
            ``idxself``.
        idxself : int array
            Indices into ``self`` that match the
            corresponding elements of ``idxsearcharound``. Shape matches
            ``idxsearcharound``.
        sep2d : `~astropy.coordinates.Angle`
            The on-sky separation between the coordinates. Shape matches
            ``idxsearcharound`` and ``idxself``.
        dist3d : `~astropy.units.Quantity` ['length']
            The 3D distance between the coordinates. Shape matches
            ``idxsearcharound`` and ``idxself``.

        Notes
        -----
        This method requires `SciPy <https://www.scipy.org/>`_ to be
        installed or it will fail.

        In the current implementation, the return values are always sorted in
        the same order as the ``searcharoundcoords`` (so ``idxsearcharound`` is
        in ascending order).  This is considered an implementation detail,
        though, so it could change in a future release.

        See Also
        --------
        astropy.coordinates.search_around_sky
        SkyCoord.search_around_3d
        

## SkyCoord.search_around_3d {doc}

        Searches for all coordinates in this object around a supplied set of
        points within a given 3D radius.

        This is intended for use on `~astropy.coordinates.SkyCoord` objects
        with coordinate arrays, rather than a scalar coordinate.  For a scalar
        coordinate, it is better to use
        `~astropy.coordinates.SkyCoord.separation_3d`.

        For more on how to use this (and related) functionality, see the
        examples in :doc:`astropy:/coordinates/matchsep`.

        Parameters
        ----------
        searcharoundcoords : `~astropy.coordinates.SkyCoord` or `~astropy.coordinates.BaseCoordinateFrame`
            The coordinates to search around to try to find matching points in
            this |SkyCoord|. This should be an object with array coordinates,
            not a scalar coordinate object.
        distlimit : `~astropy.units.Quantity` ['length']
            The physical radius to search within.

        Returns
        -------
        idxsearcharound : int array
            Indices into ``searcharoundcoords`` that match the
            corresponding elements of ``idxself``. Shape matches
            ``idxself``.
        idxself : int array
            Indices into ``self`` that match the
            corresponding elements of ``idxsearcharound``. Shape matches
            ``idxsearcharound``.
        sep2d : `~astropy.coordinates.Angle`
            The on-sky separation between the coordinates. Shape matches
            ``idxsearcharound`` and ``idxself``.
        dist3d : `~astropy.units.Quantity` ['length']
            The 3D distance between the coordinates. Shape matches
            ``idxsearcharound`` and ``idxself``.

        Notes
        -----
        This method requires `SciPy <https://www.scipy.org/>`_ to be
        installed or it will fail.

        In the current implementation, the return values are always sorted in
        the same order as the ``searcharoundcoords`` (so ``idxsearcharound`` is
        in ascending order).  This is considered an implementation detail,
        though, so it could change in a future release.

        See Also
        --------
        astropy.coordinates.search_around_3d
        SkyCoord.search_around_sky
        

## SkyCoord.skyoffset_frame {doc}

        Returns the sky offset frame with this SkyCoord at the origin.

        Parameters
        ----------
        rotation : angle-like
            The final rotation of the frame about the ``origin``. The sign of
            the rotation is the left-hand rule. That is, an object at a
            particular position angle in the un-rotated system will be sent to
            the positive latitude (z) direction in the final frame.

        Returns
        -------
        astrframe : `~astropy.coordinates.SkyOffsetFrame`
            A sky offset frame of the same type as this |SkyCoord| (e.g., if
            this object has an ICRS coordinate, the resulting frame is
            SkyOffsetICRS, with the origin set to this object)
        

## SkyCoord.get_constellation {doc}

        Determines the constellation(s) of the coordinates this SkyCoord contains.

        Parameters
        ----------
        short_name : bool
            If True, the returned names are the IAU-sanctioned abbreviated
            names.  Otherwise, full names for the constellations are used.
        constellation_list : str
            The set of constellations to use.  Currently only ``'iau'`` is
            supported, meaning the 88 "modern" constellations endorsed by the IAU.

        Returns
        -------
        constellation : str or string array
            If this is a scalar coordinate, returns the name of the
            constellation.  If it is an array |SkyCoord|, it returns an array of
            names.

        Notes
        -----
        To determine which constellation a point on the sky is in, this first
        precesses to B1875, and then uses the Delporte boundaries of the 88
        modern constellations, as tabulated by
        `Roman 1987 <http://cdsarc.u-strasbg.fr/viz-bin/Cat?VI/42>`_.

        See Also
        --------
        astropy.coordinates.get_constellation
        

## SkyCoord.get_constellation#assign:extra_frameattrs {lead}
because of issue #7028, the conversion to a PrecessedGeocentric
system fails in some cases.  Work around is to  drop the velocities.
they are not needed here since only position information is used

## SkyCoord.get_constellation#return/arg:novel {post}
the simpler version below can be used when gh-issue #7028 is resolved
return get_constellation(self, short_name, constellation_list)

## SkyCoord.to_pixel {lead}
WCS pixel to/from sky conversions

## SkyCoord.to_pixel {doc}

        Convert this coordinate to pixel coordinates using a `~astropy.wcs.WCS`
        object.

        Parameters
        ----------
        wcs : `~astropy.wcs.WCS`
            The WCS to use for convert
        origin : int
            Whether to return 0 or 1-based pixel coordinates.
        mode : 'all' or 'wcs'
            Whether to do the transformation including distortions (``'all'``) or
            only including only the core WCS transformation (``'wcs'``).

        Returns
        -------
        xp, yp : `numpy.ndarray`
            The pixel coordinates

        See Also
        --------
        astropy.wcs.utils.skycoord_to_pixel : the implementation of this method
        

## SkyCoord.from_pixel {doc}

        Create a new SkyCoord from pixel coordinates using a World Coordinate System.

        Parameters
        ----------
        xp, yp : float or ndarray
            The coordinates to convert.
        wcs : `~astropy.wcs.WCS`
            The WCS to use for convert
        origin : int
            Whether to return 0 or 1-based pixel coordinates.
        mode : 'all' or 'wcs'
            Whether to do the transformation including distortions (``'all'``) or
            only including only the core WCS transformation (``'wcs'``).

        Returns
        -------
        coord : `~astropy.coordinates.SkyCoord`
            A new object with sky coordinates corresponding to the input ``xp``
            and ``yp``.

        See Also
        --------
        to_pixel : to do the inverse operation
        astropy.wcs.utils.pixel_to_skycoord : the implementation of this method
        

## SkyCoord.contained_by {doc}

        Determines if the SkyCoord is contained in the given wcs footprint.

        Parameters
        ----------
        wcs : `~astropy.wcs.WCS`
            The coordinate to check if it is within the wcs coordinate.
        image : array
            Optional.  The image associated with the wcs object that the coordinate
            is being checked against. If not given the naxis keywords will be used
            to determine if the coordinate falls within the wcs footprint.
        **kwargs
            Additional arguments to pass to `~astropy.coordinates.SkyCoord.to_pixel`

        Returns
        -------
        response : bool
            True means the WCS footprint contains the coordinate, False means it does not.
        

## SkyCoord.contained_by#with:warnings.catch_warnings()/call:warnings.simplefilter {lead}
 Suppress warnings since they just mean we didn't find the coordinate

## SkyCoord.radial_velocity_correction#import:.solar_system {lead}
has to be here to prevent circular imports

## SkyCoord.radial_velocity_correction#assign:timeloc {lead}
location validation

## SkyCoord.radial_velocity_correction#assign:coo_at_rv_obstime {lead}
obstime validation

## SkyCoord.radial_velocity_correction#assign:coo_at_rv_obstime {trail}
assume we need no space motion for now

## SkyCoord.radial_velocity_correction#if:obstime is None/elif:self.obstime is not None and self.frame.data.differentials/assign:coo_at_rv_obstime {lead}
we do need space motion after all

## SkyCoord.radial_velocity_correction#if:obstime is None/elif:self.obstime is None/if:"s" in self.data.differentials {lead}
warn the user if the object has differentials set

## SkyCoord.radial_velocity_correction#assign:icrs_cart {lead}
transforming to GCRS is not the correct thing to do here, since we don't want to
include aberration (or light deflection)? Instead, only apply parallax if necessary

## SkyCoord.radial_velocity_correction#if:self.data.__class__ is UnitSphericalRepresentation/else/assign:obs_icrs_cart {lead}
skycoord has distances so apply parallax

## SkyCoord.radial_velocity_correction#if:kind == "barycentric"~2/assign:zb~1 {lead}
barycentric redshift according to eq 28 in Wright & Eastmann (2014),
neglecting Shapiro delay and effects of the star's own motion

## SkyCoord.radial_velocity_correction#if:kind == "barycentric"~2/if:icrs_cart.differentials {lead}
try and get terms corresponding to stellar motion.

## SkyCoord.radial_velocity_correction#if:kind == "barycentric"~2/if:icrs_cart.differentials/try/assign:ro~2 {lead}
ICRS unit vector at coordinate epoch

## SkyCoord.radial_velocity_correction#if:kind == "barycentric"~2/else/return {lead}
do a simpler correction ignoring time dilation and gravitational redshift
this is adequate since Heliocentric corrections shouldn't be used if
cm/s precision is required.

## SkyCoord.guess_from_table#decorator:classmethod {lead}
Table interactions

## SkyCoord.guess_from_table {doc}

        A convenience method to create and return a new SkyCoord from the data
        in an astropy Table.

        This method matches table columns that start with the case-insensitive
        names of the the components of the requested frames (including
        differentials), if they are also followed by a non-alphanumeric
        character. It will also match columns that *end* with the component name
        if a non-alphanumeric character is *before* it.

        For example, the first rule means columns with names like
        ``'RA[J2000]'`` or ``'ra'`` will be interpreted as ``ra`` attributes for
        `~astropy.coordinates.ICRS` frames, but ``'RAJ2000'`` or ``'radius'``
        are *not*. Similarly, the second rule applied to the
        `~astropy.coordinates.Galactic` frame means that a column named
        ``'gal_l'`` will be used as the the ``l`` component, but ``gall`` or
        ``'fill'`` will not.

        The definition of alphanumeric here is based on Unicode's definition
        of alphanumeric, except without ``_`` (which is normally considered
        alphanumeric).  So for ASCII, this means the non-alphanumeric characters
        are ``<space>_!"#$%&'()*+,-./\:;<=>?@[]^`{|}~``).

        Parameters
        ----------
        table : `~astropy.table.Table` or subclass
            The table to load data from.
        **coord_kwargs
            Any additional keyword arguments are passed directly to this class's
            constructor.

        Returns
        -------
        newsc : `~astropy.coordinates.SkyCoord` or subclass
            The new instance.

        Raises
        ------
        ValueError
            If more than one match is found in the table for a component,
            unless the additional matches are also valid frame component names.
            If a "coord_kwargs" is provided for a value also found in the table.

        

## SkyCoord.guess_from_table#for:comp_name in representation_component_names/assign:starts_with_comp {lead}
this matches things like 'ra[...]'' but *not* 'rad'.
note that the "_" must be in there explicitly, because
"alphanumeric" usually includes underscores.

## SkyCoord.guess_from_table#for:comp_name in representation_component_names/assign:ends_with_comp {lead}
this part matches stuff like 'center_ra', but *not*
'aura'

## SkyCoord.guess_from_table#for:comp_name in representation_component_names/assign:rex {lead}
the final regex ORs together the two patterns

## SkyCoord.guess_from_table#for:comp_name in representation_component_names/assign:matches {lead}
find all matches

## SkyCoord.guess_from_table#for:comp_name in representation_component_names/if:len(matches) == 0 {lead}
now need to select among matches, also making sure we don't have
an exact match with another component

## SkyCoord.guess_from_table#for:comp_name in representation_component_names/if:len(matches) == 0 {trail}
no matches

## SkyCoord.guess_from_table#for:comp_name in representation_component_names/if:len(matches) == 0/elif:len(matches) == 1 {trail}
only one match

## SkyCoord.guess_from_table#for:comp_name in representation_component_names/if:len(matches) == 0/else {trail}
more than 1 match

## SkyCoord.guess_from_table#for:comp_name in representation_component_names/if:len(matches) == 0/else/assign:matches {lead}
try to sieve out other components

## SkyCoord.guess_from_table#for:comp_name in representation_component_names/if:len(matches) == 0/else/if:len(matches) == 1 {lead}
if there's only one remaining match, it worked.

## SkyCoord.from_name#decorator:classmethod {lead}
Name resolve

## SkyCoord.from_name {doc}

        Given a name, query the CDS name resolver to attempt to retrieve
        coordinate information for that object. The search database, sesame
        url, and  query timeout can be set through configuration items in
        ``astropy.coordinates.name_resolve`` -- see docstring for
        `~astropy.coordinates.get_icrs_coordinates` for more
        information.

        Parameters
        ----------
        name : str
            The name of the object to get coordinates for, e.g. ``'M42'``.
        frame : str or `BaseCoordinateFrame` class or instance
            The frame to transform the object to.
        parse : bool
            Whether to attempt extracting the coordinates from the name by
            parsing with a regex. For objects catalog names that have
            J-coordinates embedded in their names, e.g.,
            'CRTS SSS100805 J194428-420209', this may be much faster than a
            Sesame query for the same object name. The coordinates extracted
            in this way may differ from the database coordinates by a few
            deci-arcseconds, so only use this option if you do not need
            sub-arcsecond accuracy for coordinates.
        cache : bool, optional
            Determines whether to cache the results or not. To update or
            overwrite an existing value, pass ``cache='update'``.

        Returns
        -------
        coord : SkyCoord
            Instance of the SkyCoord class.
        
