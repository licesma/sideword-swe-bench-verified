---
style: numpy
---

## SkyCoordInfo {doc}

    Container for meta information like name, description, format.  This is
    required when the object is used as a mixin column within a table, but can
    be used as a general way to store meta information.
    

## SkyCoordInfo.attrs_from_parent#arg:['unit']/item:'unit' {trail}
Unit is read-only

## SkyCoordInfo._represent_as_dict#if:'distance' in attrs and np.all(obj.distance == 1.0) {lead}
Don't output distance if it is all unitless 1.0

## SkyCoordInfo._represent_as_dict#assign:out['frame'] {post}
Note that obj.info.unit is a fake composite unit (e.g. 'deg,deg,None'
or None,None,m) and is not stored.  The individual attributes have
units.

## SkyCoord.info {lead}
Declare that SkyCoord can be used as a Table column by defining the
info property.

## SkyCoord.__init__#assign:args {lead}
Parse the args and kwargs to assemble a sanitized and validated
kwargs dict for initializing attributes for this object and for
creating the internal self._sky_coord_frame object

## SkyCoord.__init__#assign:args/arg:args {trail}
Make it mutable

## SkyCoord._extra_frameattr_names {lead}
these are frame attributes set on this SkyCoord but *not* a part of
the frame object this SkyCoord contains

## SkyCoord.__init__#for:attr in kwargs/if:attr not in frame_attr_names and attr in frame_transform_graph.frame_attributes/call:setattr {lead}
Setting it will also validate it.

## SkyCoord.__init__#call:_normalize_representation_type {lead}
TODO: deprecate representation, remove this in future

## SkyCoord._sky_coord_frame {lead}
Finally make the internal coordinate object.

## SkyCoord.representation~1#decorator:property {lead}
TODO: deprecate these in future

## SkyCoord._apply {doc}
Create a new instance, applying a method to the underlying data.

        In typical usage, the method is any of the shape-changing methods for
        `~numpy.ndarray` (``reshape``, ``swapaxes``, etc.), as well as those
        picking particular elements (``__getitem__``, ``take``, etc.), which
        are all defined in `~astropy.utils.misc.ShapedLikeNDArray`. It will be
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
        args : tuple
            Any positional arguments for ``method``.
        kwargs : dict
            Any keyword arguments for ``method``.
        

## SkyCoord._apply#assign:new {lead}
create a new but empty instance, and copy over stuff

## SkyCoord._apply#for:attr in self._extra_frameattr_names/if:getattr(value, 'size', 1) > 1/elif:method == 'copy' or method == 'flatten'/assign:value {lead}
flatten should copy also for a single element array, but
we cannot use it directly for array scalars, since it
always returns a one-dimensional array. So, just copy.

## SkyCoord._apply#if:'info' in self.__dict__ {lead}
Copy other 'info' attr only if it has actually been defined.
See PR #3898 for further explanation and justification, along
with Quantity.__array_finalize__

## SkyCoord._parse_inputs {doc}

        Assemble a validated and sanitized keyword args dict for instantiating a
        SkyCoord and coordinate object from the provided `args`, and `kwargs`.
        

## SkyCoord._parse_inputs#assign:frame {lead}
Put the SkyCoord attributes like frame, equinox, obstime, location
into valid_kwargs dict.  `Frame` could come from args or kwargs, so
set valid_kwargs['frame'] accordingly.  The others must be specified
by keyword args or else get a None default.  Pop them off of kwargs
in the process.

## SkyCoord._parse_inputs#call:_normalize_representation_type {lead}
TODO: possibly remove the below.  The representation/differential
information should *already* be stored in the frame object, as it is
extracted in _get_frame.  So it may be redundent to include it below.
TODO: deprecate representation, remove this in future

## SkyCoord._parse_inputs#assign:units {lead}
Get units

## SkyCoord._parse_inputs#call:valid_kwargs.update {lead}
Grab any frame-specific attr names like `ra` or `l` or `distance` from
kwargs and migrate to valid_kwargs.

## SkyCoord._parse_inputs#if:kwargs {lead}
Error if anything is still left in kwargs

## SkyCoord._parse_inputs#if:kwargs/assign:pm_message {lead}
The next few lines add a more user-friendly error message to a
common and confusing situation when the user specifies, e.g.,
`pm_ra` when they really should be passing `pm_ra_cosdec`. The
extra error should only turn on when the positional representation
is spherical, and when the component 'pm_<lon>' is passed.

## SkyCoord._parse_inputs#if:args {lead}
Finally deal with the unnamed args.  This figures out what the arg[0]
is and returns a dict with appropriate key/values for initializing
frame class. Note that differentials are *never* valid args, only
kwargs.  So they are not accounted for here (unless they're in a frame
or SkyCoord object)

## SkyCoord._parse_inputs#if:args/if:len(args) == 1/assign:coord_kwargs {lead}
One arg which must be a coordinate.  In this case
coord_kwargs will contain keys like 'ra', 'dec', 'distance'
along with any frame attributes like equinox or obstime which
were explicitly specified in the coordinate object (i.e. non-default).

## SkyCoord._parse_inputs#if:args/if:len(args) == 1/if:'info' in getattr(args[0], '__dict__', ()) {lead}
Copy other 'info' attr only if it has actually been defined.

## SkyCoord._parse_inputs#if:args/for:attr, coord_value in coord_kwargs.items() {lead}
Copy the coord_kwargs into the final valid_kwargs dict.  For each
of the coord_kwargs ensure that there is no conflict with a value
specified by the user in the original kwargs.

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
        `SkyCoord` that are not part of the destination frame's definition are
        kept (stored on the resulting `SkyCoord`), and thus one can round-trip
        (e.g., from FK4 to ICRS to FK4 without loosing obstime).

        Parameters
        ----------
        frame : str, `BaseCoordinateFrame` class or instance, or `SkyCoord` instance
            The frame to transform this coordinate into.  If a `SkyCoord`, the
            underlying frame is extracted, and all other information ignored.
        merge_attributes : bool, optional
            Whether the default attributes in the destination frame are allowed
            to be overridden by explicitly set attributes in the source
            (see note above; default: `True`).

        Returns
        -------
        coord : `SkyCoord`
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

## SkyCoord.transform_to#for:attr in (set(new_coord.get_frame_attr_names()) & set(frame_kwargs.keys()) {lead}
Finally make the new SkyCoord object from the `new_coord` and
remaining frame_kwargs that are not frame_attributes in `new_coord`.

## SkyCoord.apply_space_motion {doc}

        Compute the position of the source represented by this coordinate object
        to a new time using the velocities stored in this object and assuming
        linear space motion (including relativistic corrections). This is
        sometimes referred to as an "epoch transformation."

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
        new_coord : `SkyCoord`
            A new coordinate object with the evolved location of this coordinate
            at the new time.  ``obstime`` will be set on this object to the new
            time only if ``self`` also has ``obstime``.
        

## SkyCoord.apply_space_motion#if:'s' not in self.frame.data.differentials {lead}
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
we don't actually know the inital obstime

## SkyCoord.apply_space_motion#assign:t1~2 {lead}
starpm wants tdb time

## SkyCoord.apply_space_motion#assign:icrsrep {lead}
proper motion in RA should not include the cos(dec) term, see the
erfa function eraStarpv, comment (4).  So we convert to the regular
spherical differentials.

## SkyCoord.apply_space_motion#try~1/except:u.UnitConversionError {trail}
No distance: set to 0 by starpm convention

## SkyCoord.apply_space_motion#try~2/except:u.UnitConversionError {trail}
No RV

## SkyCoord.apply_space_motion#assign:frattrs {lead}
Update the obstime of the returned SkyCoord, and need to carry along
the frame attributes

## SkyCoord.__getattr__ {doc}

        Overrides getattr to return coordinates that this can be transformed
        to, based on the alias attr in the master transform graph.
        

## SkyCoord.__getattr__#if:'_sky_coord_frame' in self.__dict__/if:self.frame.name == attr/return {trail}
Should this be a deepcopy of self?

## SkyCoord.__getattr__#if:'_sky_coord_frame' in self.__dict__/if:attr in frame_transform_graph.frame_attributes {lead}
Anything in the set of all possible frame_attr_names is handled
here. If the attr is relevant for the current frame then delegate
to self.frame otherwise get it from self._<attr>.

## SkyCoord.__getattr__#if:'_sky_coord_frame' in self.__dict__/if:not attr.startswith('_') and hasattr(self._sky_coord_frame, attr) {lead}
Some attributes might not fall in the above category but still
are available through self._sky_coord_frame.

## SkyCoord.__getattr__#if:'_sky_coord_frame' in self.__dict__/assign:frame_cls {lead}
Try to interpret as a new frame for transforming.

## SkyCoord.__getattr__#raise:AttributeError {lead}
Fail

## SkyCoord.__setattr__#if:'_sky_coord_frame' in self.__dict__ {lead}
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

## SkyCoord.__delattr__#if:'_sky_coord_frame' in self.__dict__ {lead}
mirror __setattr__ above

## SkyCoord.__delattr__#if:attr in frame_transform_graph.frame_attributes/call:super().__delattr__ {lead}
All possible frame attributes can be deleted, but need to remove
the corresponding private variable.  See __getattr__ above.

## SkyCoord.__delattr__#if:attr in frame_transform_graph.frame_attributes/assign:self._extra_frameattr_names {lead}
Also remove it from the set of extra attributes

## SkyCoord.__delattr__#if:attr in frame_transform_graph.frame_attributes/else/call:super().__delattr__ {lead}
Otherwise, do the standard Python attribute setting

## SkyCoord.__dir__ {doc}

        Override the builtin `dir` behavior to include:
        - Transforms available by aliases
        - Attribute / methods of the underlying self.frame object
        

## SkyCoord.__dir__#assign:dir_values {lead}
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
        kwargs
            Keyword args passed to :meth:`~astropy.coordinates.Angle.to_string`.
        

## SkyCoord.is_equivalent_frame {doc}

        Checks if this object's frame as the same as that of the ``other``
        object.

        To be the same frame, two objects must be the same frame class and have
        the same frame attributes. For two `SkyCoord` objects, *all* of the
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
            If ``other`` isn't a `SkyCoord` or a `BaseCoordinateFrame` or subclass.
        

## SkyCoord.is_equivalent_frame#if:isinstance(other, BaseCoordinateFrame)/else/raise:TypeError {lead}
not a BaseCoordinateFrame nor a SkyCoord object

## SkyCoord.separation {lead}
High-level convenience methods

## SkyCoord.separation {doc}

        Computes on-sky separation between this coordinate and another.

        .. note::

            If the ``other`` coordinate object is in a different frame, it is
            first transformed to the frame of this object. This can lead to
            unintutive behavior if not accounted for. Particularly of note is
            that ``self.separation(other)`` and ``other.separation(self)`` may
            not give the same answer in this case.

        For more on how to use this (and related) functionality, see the
        examples in :doc:`/coordinates/matchsep`.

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
        examples in :doc:`/coordinates/matchsep`.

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
            The coordinate to offset to.

        Returns
        -------
        lon_offset : `~astropy.coordinates.Angle`
            The angular offset in the longitude direction (i.e., RA for
            equatorial coordinates).
        lat_offset : `~astropy.coordinates.Angle`
            The angular offset in the latitude direction (i.e., Dec for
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
        separation : for the *total* angular offset (not broken out into components)

        

## SkyCoord.match_to_catalog_sky {doc}

        Finds the nearest on-sky matches of this coordinate in a set of
        catalog coordinates.

        For more on how to use this (and related) functionality, see the
        examples in :doc:`/coordinates/matchsep`.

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
        idx : integer array
            Indices into ``catalogcoord`` to get the matched points for
            each of this object's coordinates. Shape matches this
            object.
        sep2d : `~astropy.coordinates.Angle`
            The on-sky separation between the closest match for each
            element in this object in ``catalogcoord``. Shape matches
            this object.
        dist3d : `~astropy.units.Quantity`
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
        examples in :doc:`/coordinates/matchsep`.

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
        idx : integer array
            Indices into ``catalogcoord`` to get the matched points for
            each of this object's coordinates. Shape matches this
            object.
        sep2d : `~astropy.coordinates.Angle`
            The on-sky separation between the closest match for each
            element in this object in ``catalogcoord``. Shape matches
            this object.
        dist3d : `~astropy.units.Quantity`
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
        examples in :doc:`/coordinates/matchsep`.

        Parameters
        ----------
        searcharoundcoords : `~astropy.coordinates.SkyCoord` or `~astropy.coordinates.BaseCoordinateFrame`
            The coordinates to search around to try to find matching points in
            this `SkyCoord`. This should be an object with array coordinates,
            not a scalar coordinate object.
        seplimit : `~astropy.units.Quantity` with angle units
            The on-sky separation to search within.

        Returns
        -------
        idxsearcharound : integer array
            Indices into ``self`` that matches to the corresponding element of
            ``idxself``. Shape matches ``idxself``.
        idxself : integer array
            Indices into ``searcharoundcoords`` that matches to the
            corresponding element of ``idxsearcharound``. Shape matches
            ``idxsearcharound``.
        sep2d : `~astropy.coordinates.Angle`
            The on-sky separation between the coordinates. Shape matches
            ``idxsearcharound`` and ``idxself``.
        dist3d : `~astropy.units.Quantity`
            The 3D distance between the coordinates. Shape matches
            ``idxsearcharound`` and ``idxself``.

        Notes
        -----
        This method requires `SciPy <https://www.scipy.org/>`_ (>=0.12.0) to be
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
        examples in :doc:`/coordinates/matchsep`.

        Parameters
        ----------
        searcharoundcoords : `~astropy.coordinates.SkyCoord` or `~astropy.coordinates.BaseCoordinateFrame`
            The coordinates to search around to try to find matching points in
            this `SkyCoord`. This should be an object with array coordinates,
            not a scalar coordinate object.
        distlimit : `~astropy.units.Quantity` with distance units
            The physical radius to search within.

        Returns
        -------
        idxsearcharound : integer array
            Indices into ``self`` that matches to the corresponding element of
            ``idxself``. Shape matches ``idxself``.
        idxself : integer array
            Indices into ``searcharoundcoords`` that matches to the
            corresponding element of ``idxsearcharound``. Shape matches
            ``idxsearcharound``.
        sep2d : `~astropy.coordinates.Angle`
            The on-sky separation between the coordinates. Shape matches
            ``idxsearcharound`` and ``idxself``.
        dist3d : `~astropy.units.Quantity`
            The 3D distance between the coordinates. Shape matches
            ``idxsearcharound`` and ``idxself``.

        Notes
        -----
        This method requires `SciPy <https://www.scipy.org/>`_ (>=0.12.0) to be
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

        Returns the sky offset frame with this `SkyCoord` at the origin.

        Returns
        -------
        astrframe : `~astropy.coordinates.SkyOffsetFrame`
            A sky offset frame of the same type as this `SkyCoord` (e.g., if
            this object has an ICRS coordinate, the resulting frame is
            SkyOffsetICRS, with the origin set to this object)
        rotation : `~astropy.coordinates.Angle` or `~astropy.units.Quantity` with angle units
            The final rotation of the frame about the ``origin``. The sign of
            the rotation is the left-hand rule. That is, an object at a
            particular position angle in the un-rotated system will be sent to
            the positive latitude (z) direction in the final frame.
        

## SkyCoord.get_constellation {doc}

        Determines the constellation(s) of the coordinates this `SkyCoord`
        contains.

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
            constellation.  If it is an array `SkyCoord`, it returns an array of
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
they are not needed here since only position infromation is used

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

        Create a new `SkyCoord` from pixel coordinates using an
        `~astropy.wcs.WCS` object.

        Parameters
        ----------
        xp, yp : float or `numpy.ndarray`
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
        coord : an instance of this class
            A new object with sky coordinates corresponding to the input ``xp``
            and ``yp``.

        See Also
        --------
        to_pixel : to do the inverse operation
        astropy.wcs.utils.pixel_to_skycoord : the implementation of this method
        

## SkyCoord.radial_velocity_correction {doc}

        Compute the correction required to convert a radial velocity at a given
        time and place on the Earth's Surface to a barycentric or heliocentric
        velocity.

        Parameters
        ----------
        kind : str
            The kind of velocity correction.  Must be 'barycentric' or
            'heliocentric'.
        obstime : `~astropy.time.Time` or None, optional
            The time at which to compute the correction.  If `None`, the
            ``obstime`` frame attribute on the `SkyCoord` will be used.
        location : `~astropy.coordinates.EarthLocation` or None, optional
            The observer location at which to compute the correction.  If
            `None`, the  ``location`` frame attribute on the passed-in
            ``obstime`` will be used, and if that is None, the ``location``
            frame attribute on the `SkyCoord` will be used.

        Raises
        ------
        ValueError
            If either ``obstime`` or ``location`` are passed in (not ``None``)
            when the frame attribute is already set on this `SkyCoord`.
        TypeError
            If ``obstime`` or ``location`` aren't provided, either as arguments
            or as frame attributes.

        Returns
        -------
        vcorr : `~astropy.units.Quantity` with velocity units
            The  correction with a positive sign.  I.e., *add* this
            to an observed radial velocity to get the barycentric (or
            heliocentric) velocity. If m/s precision or better is needed,
            see the notes below.

        Notes
        -----
        The barycentric correction is calculated to higher precision than the
        heliocentric correction and includes additional physics (e.g time dilation).
        Use barycentric corrections if m/s precision is required.

        The algorithm here is sufficient to perform corrections at the mm/s level, but
        care is needed in application. Strictly speaking, the barycentric correction is
        multiplicative and should be applied as::

           sc = SkyCoord(1*u.deg, 2*u.deg)
           vcorr = sc.rv_correction(kind='barycentric', obstime=t, location=loc)
           rv = rv + vcorr + rv * vcorr / consts.c

        If your target is nearby and/or has finite proper motion you may need to account
        for terms arising from this. See Wright & Eastmann (2014) for details.

        The default is for this method to use the builtin ephemeris for
        computing the sun and earth location.  Other ephemerides can be chosen
        by setting the `~astropy.coordinates.solar_system_ephemeris` variable,
        either directly or via ``with`` statement.  For example, to use the JPL
        ephemeris, do::

            sc = SkyCoord(1*u.deg, 2*u.deg)
            with coord.solar_system_ephemeris.set('jpl'):
                rv += sc.rv_correction(obstime=t, location=loc)

        

## SkyCoord.radial_velocity_correction#import:.solar_system {lead}
has to be here to prevent circular imports

## SkyCoord.radial_velocity_correction#assign:timeloc {lead}
location validation

## SkyCoord.radial_velocity_correction#if:obstime is None {lead}
obstime validation

## SkyCoord.radial_velocity_correction#if:self.data.__class__ is UnitSphericalRepresentation {lead}
transforming to GCRS is not the correct thing to do here, since we don't want to
include aberration (or light deflection)? Instead, only apply parallax if necessary

## SkyCoord.radial_velocity_correction#if:self.data.__class__ is UnitSphericalRepresentation/else/assign:obs_icrs_cart {lead}
skycoord has distances so apply parallax

## SkyCoord.radial_velocity_correction#if:kind == 'barycentric'~2/assign:zb {lead}
barycentric redshift according to eq 28 in Wright & Eastmann (2014),
neglecting Shapiro delay and effects of the star's own motion

## SkyCoord.radial_velocity_correction#if:kind == 'barycentric'~2/else/return {lead}
do a simpler correction ignoring time dilation and gravitational redshift
this is adequate since Heliocentric corrections shouldn't be used if
cm/s precision is required.

## SkyCoord.guess_from_table#decorator:classmethod {lead}
Table interactions

## SkyCoord.guess_from_table {doc}

        A convenience method to create and return a new `SkyCoord` from the data
        in an astropy Table.

        This method matches table columns that start with the case-insensitive
        names of the the components of the requested frames, if they are also
        followed by a non-alphanumeric character. It will also match columns
        that *end* with the component name if a non-alphanumeric character is
        *before* it.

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
        table : astropy.Table
            The table to load data from.
        coord_kwargs
            Any additional keyword arguments are passed directly to this class's
            constructor.

        Returns
        -------
        newsc : same as this class
            The new `SkyCoord` (or subclass) object.
        

## SkyCoord.guess_from_table#for:comp_name in frame.representation_component_names/assign:starts_with_comp {lead}
this matches things like 'ra[...]'' but *not* 'rad'.
note that the "_" must be in there explicitly, because
"alphanumeric" usually includes underscores.

## SkyCoord.guess_from_table#for:comp_name in frame.representation_component_names/assign:ends_with_comp {lead}
this part matches stuff like 'center_ra', but *not*
'aura'

## SkyCoord.guess_from_table#for:comp_name in frame.representation_component_names/assign:rex {lead}
the final regex ORs together the two patterns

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

        Returns
        -------
        coord : SkyCoord
            Instance of the SkyCoord class.
        

## _get_frame_class {lead}
<----------------Private utility functions below here------------------------->

## _get_frame_class {doc}

    Get a frame class from the input `frame`, which could be a frame name
    string, or frame class.
    

## _get_frame {doc}

    Determine the coordinate frame from input SkyCoord args and kwargs.  This
    modifies args and/or kwargs in-place to remove the item that provided
    `frame`.  It also infers the frame if an input coordinate was provided and
    checks for conflicts.

    This allows for frame to be specified as a string like 'icrs' or a frame
    class like ICRS, but not an instance ICRS() since the latter could have
    non-default representation attributes which would require a three-way merge.
    

## _get_frame#if:frame is None and len(args) > 1/for:arg in args {lead}
We do not allow frames to be passed as positional arguments if data
is passed separately from frame.

## _get_frame#if:isinstance(frame, SkyCoord) {lead}
If the frame is an instance or SkyCoord, we split up the attributes and
make it into a class.

## _get_frame#if:isinstance(frame, SkyCoord)/for:attr in frame._extra_frameattr_names {lead}
Copy any extra attributes if they are not explicitly given.

## _get_frame#if:frame is not None/assign:frame_cls {lead}
Frame was provided as kwarg so validate and coerce into corresponding frame.

## _get_frame#if:frame is not None/else/for:arg in args {lead}
Look for the frame in args

## _get_frame#if:frame is not None/else/for:arg in args/else/assign:frame_cls {lead}
Not in args nor kwargs - default to icrs

## _get_frame#for:arg in args {lead}
Check that the new frame doesn't conflict with existing coordinate frame
if a coordinate is supplied in the args list.  If the frame still had not
been set by this point and a coordinate was supplied, then use that frame.

## _get_frame#for:arg in args/if:isinstance(arg, (collections.Sequence, np.ndarray)) and len(args) == 1 and len(arg) > 0 {lead}
this catches the "single list passed in" case.  For that case we want
to allow the first argument to set the class.  That's OK because
_parse_coordinate_arg goes and checks that the frames match between
the first and all the others

## _get_frame#for:arg in args/if:coord_frame_obj is not None/if:frame_diff is not None/call:kwargs.setdefault {lead}
we do this check because otherwise if there's no default
differential (i.e. it is None), the code below chokes. but
None still gets through if the user *requests* it

## _get_frame#call:_normalize_representation_type {lead}
TODO: deprecate representation, remove this in future

## _get_representation_component_units {doc}

    Get the unit from kwargs for the *representation* components (not the
    differentials).
    

## _get_representation_component_units#if:'unit' not in kwargs/else/if:isinstance(units, str)/if:len(units) == 1 {lead}
Allow for input like unit='deg' or unit='m'

## _parse_coordinate_arg {doc}

    Single unnamed arg supplied.  This must be:
    - Coordinate frame with data
    - Representation
    - SkyCoord
    - List or tuple of:
      - String which splits into two values
      - Iterable with two values
      - SkyCoord, frame, or representation objects.

    Returns a dict mapping coordinate attribute names to values (or lists of
    values)
    

## _parse_coordinate_arg#assign:is_scalar {trail}
Differentiate between scalar and list input

## _parse_coordinate_arg#assign:valid_kwargs {trail}
Returned dict of lon, lat, and distance (optional)

## _parse_coordinate_arg#if:isinstance(coords, str) {lead}
Turn a single string into a list of strings for convenience

## _parse_coordinate_arg#if:isinstance(coords, (SkyCoord, BaseCoordinateFrame))/if:not coords.has_data {lead}
Note that during parsing of `frame` it is checked that any coordinate
args have the same frame as explicitly supplied, so don't worry here.

## _parse_coordinate_arg#if:isinstance(coords, (SkyCoord, BaseCoordinateFrame))/assign:values {trail}
List of values corresponding to representation attrs

## _parse_coordinate_arg#if:isinstance(coords, (SkyCoord, BaseCoordinateFrame))/for:repr_attr_name in repr_attr_names/if:isinstance(coords.data, UnitSphericalRepresentation) and repr_attr_name == 'distance' {lead}
If coords did not have an explicit distance then don't include in initializers.

## _parse_coordinate_arg#if:isinstance(coords, (SkyCoord, BaseCoordinateFrame))/for:repr_attr_name in repr_attr_names/call:values.append {lead}
Get the value from `data` in the eventual representation

## _parse_coordinate_arg#if:isinstance(coords, (SkyCoord, BaseCoordinateFrame))/for:nametodrop in repr_attr_name_to_drop {lead}
drop the ones that were skipped because they were distances

## _parse_coordinate_arg#if:isinstance(coords, (SkyCoord, BaseCoordinateFrame))/elif:isinstance(coords, np.ndarray) and coords.dtype.kind in 'if' and coords.ndim == 2 and coords.shape[1] <= 3/assign:values {lead}
2-d array of coordinate values.  Handle specially for efficiency.

## _parse_coordinate_arg#if:isinstance(coords, (SkyCoord, BaseCoordinateFrame))/elif:isinstance(coords, np.ndarray) and coords.dtype.kind in 'if' and coords.ndim == 2 and coords.shape[1] <= 3/assign:values {trail}
Iterates over repr attrs

## _parse_coordinate_arg#if:isinstance(coords, (SkyCoord, BaseCoordinateFrame))/elif:isinstance(coords, (collections.Sequence, np.ndarray))/assign:vals {lead}
Handles list-like input.

## _parse_coordinate_arg#if:isinstance(coords, (SkyCoord, BaseCoordinateFrame))/elif:isinstance(coords, (collections.Sequence, np.ndarray))/if:any(isinstance(coord, coord_types) for coord in coords)/assign:scs {lead}
this parsing path is used when there are coordinate-like objects
in the list - instead of creating lists of values, we create
SkyCoords from the list elements and then combine them.

## _parse_coordinate_arg#if:isinstance(coords, (SkyCoord, BaseCoordinateFrame))/elif:isinstance(coords, (collections.Sequence, np.ndarray))/if:any(isinstance(coord, coord_types) for coord in coords)/for:sc in scs[1:] {lead}
Check that all frames are equivalent

## _parse_coordinate_arg#if:isinstance(coords, (SkyCoord, BaseCoordinateFrame))/elif:isinstance(coords, (collections.Sequence, np.ndarray))/if:any(isinstance(coord, coord_types) for coord in coords)/assign:allunitsphrepr {lead}
Now use the first to determine if they are all UnitSpherical

## _parse_coordinate_arg#if:isinstance(coords, (SkyCoord, BaseCoordinateFrame))/elif:isinstance(coords, (collections.Sequence, np.ndarray))/if:any(isinstance(coord, coord_types) for coord in coords)/for:fattrnm in scs[0].frame.frame_attributes {lead}
get the frame attributes from the first coord in the list, because
from the above we know it matches all the others.  First copy over
the attributes that are in the frame itself, then copy over any
extras in the SkyCoord

## _parse_coordinate_arg#if:isinstance(coords, (SkyCoord, BaseCoordinateFrame))/elif:isinstance(coords, (collections.Sequence, np.ndarray))/if:any(isinstance(coord, coord_types) for coord in coords)/assign:values {lead}
Now combine the values, to be used below

## _parse_coordinate_arg#if:isinstance(coords, (SkyCoord, BaseCoordinateFrame))/elif:isinstance(coords, (collections.Sequence, np.ndarray))/if:any(isinstance(coord, coord_types) for coord in coords)/for:data_attr_name, repr_attr_name in zip(frame_attr_names, repr_attr_names)/if:allunitsphrepr and repr_attr_name == 'distance'/continue {lead}
if they are *all* UnitSpherical, don't give a distance

## _parse_coordinate_arg#if:isinstance(coords, (SkyCoord, BaseCoordinateFrame))/elif:isinstance(coords, (collections.Sequence, np.ndarray))/if:any(isinstance(coord, coord_types) for coord in coords)/for:data_attr_name, repr_attr_name in zip(frame_attr_names, repr_attr_names)/if:isinstance(concat_vals, u.Quantity) {lead}
Hack because np.concatenate doesn't fully work with Quantity

## _parse_coordinate_arg#if:isinstance(coords, (SkyCoord, BaseCoordinateFrame))/elif:isinstance(coords, (collections.Sequence, np.ndarray))/if:any(isinstance(coord, coord_types) for coord in coords)/else/for:coord in coords {lead}
none of the elements are "frame-like"
turn into a list of lists like [[v1_0, v2_0, v3_0], ... [v1_N, v2_N, v3_N]]

## _parse_coordinate_arg#if:isinstance(coords, (SkyCoord, BaseCoordinateFrame))/elif:isinstance(coords, (collections.Sequence, np.ndarray))/if:any(isinstance(coord, coord_types) for coord in coords)/else/for:coord in coords/call:vals.append/arg:coord {trail}
Assumes coord is a sequence at this point

## _parse_coordinate_arg#if:isinstance(coords, (SkyCoord, BaseCoordinateFrame))/elif:isinstance(coords, (collections.Sequence, np.ndarray))/if:any(isinstance(coord, coord_types) for coord in coords)/else/try {lead}
Do some basic validation of the list elements: all have a length and all
lengths the same

## _parse_coordinate_arg#if:isinstance(coords, (SkyCoord, BaseCoordinateFrame))/elif:isinstance(coords, (collections.Sequence, np.ndarray))/if:any(isinstance(coord, coord_types) for coord in coords)/else/if:n_coords > n_attr_names {lead}
Must have no more coord inputs than representation attributes

## _parse_coordinate_arg#if:isinstance(coords, (SkyCoord, BaseCoordinateFrame))/elif:isinstance(coords, (collections.Sequence, np.ndarray))/if:any(isinstance(coord, coord_types) for coord in coords)/else/assign:values {lead}
Now transpose vals to get [(v1_0 .. v1_N), (v2_0 .. v2_N), (v3_0 .. v3_N)]
(ok since we know it is exactly rectangular).  (Note: can't just use zip(*values)
because Longitude et al distinguishes list from tuple so [a1, a2, ..] is needed
while (a1, a2, ..) doesn't work.

## _parse_coordinate_arg#try {lead}
Finally we have a list of values from which to create the keyword args
for the frame initialization.  Validate by running through the appropriate
class initializer and supply units (which might be None).

## _get_representation_attrs {doc}

    Find instances of the "representation attributes" for specifying data
    for this frame.  Pop them off of kwargs, run through the appropriate class
    constructor (to validate and apply unit), and put into the output
    valid_kwargs.  "Representation attributes" are the frame-specific aliases
    for the underlying data values in the representation, e.g. "ra" for "lon"
    for many equatorial spherical representations, or "w" for "x" in the
    cartesian representation of Galactic.

    This also gets any *differential* kwargs, because they go into the same
    frame initializer later on.
    

## _get_representation_attrs#assign:differential_type {lead}
also check the differentials.  They aren't included in the units keyword,
so we only look for the names.

## _parse_ra_dec {doc}

    Parse RA and Dec values from a coordinate string. Currently the
    following formats are supported:

     * space separated 6-value format
     * space separated <6-value format, this requires a plus or minus sign
       separation between RA and Dec
     * sign separated format
     * JHHMMSS.ss+DDMMSS.ss format, with up to two optional decimal digits
     * JDDDMMSS.ss+DDMMSS.ss format, with up to two optional decimal digits

    Parameters
    ----------
    coord_str : str
        Coordinate string to parse.

    Returns
    -------
    coord : str or list of str
        Parsed coordinate values.
    

## _parse_ra_dec#if:isinstance(coord_str, str)/else/raise:TypeError {lead}
This exception should never be raised from SkyCoord
