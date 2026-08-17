---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

The astropy.time package provides functionality for manipulating times and
dates. Specific emphasis is placed on supporting time scales (e.g. UTC, TAI,
UT1) and time representations (e.g. JD, MJD, ISO 8601) that are used in
astronomy.


## <module>#import:.formats~2 {lead}
Import TimeFromEpoch to avoid breaking code that followed the old example of
making a custom timescale in the documentation.

## SCALE_OFFSETS {lead}
For time scale changes, we need L_G and L_B, which are stored in erfam.h as
  /* L_G = 1 - d(TT)/d(TCG) */
  define ERFA_ELG (6.969290134e-10)
  /* L_B = 1 - d(TDB)/d(TCB), and TDB (s) at TAI 1977/1/1.0 */
  define ERFA_ELB (1.550519768e-8)
These are exposed in erfa as erfa.ELG and erfa.ELB.
Implied: d(TT)/d(TCG) = 1-L_G
and      d(TCG)/d(TT) = 1/(1-L_G) = 1 + (1-(1-L_G))/(1-L_G) = 1 + L_G/(1-L_G)
scale offsets as second = first + first * scale_offset[(first,second)]

## SIDEREAL_TIME_MODELS {lead}
triple-level dictionary, yay!

## TimeInfo {doc}

    Container for meta information like name, description, format.  This is
    required when the object is used as a mixin column within a table, but can
    be used as a general way to store meta information.
    

## TimeInfo.attrs_from_parent#arg:['unit']/item:'unit' {trail}
unit is read-only and None

## TimeInfo._represent_as_dict_extra_attrs {lead}
The usual tuple of attributes needed for serialization is replaced
by a property, since Time can be serialized different ways.

## TimeInfo.__init__#if:bound {lead}
If bound to a data object instance then create the dict of attributes
which stores the info attribute values.

## TimeInfo.serialize_method {lead}
Specify how to serialize this object depending on context.
If ``True`` for a context, then use formatted ``value`` attribute
(e.g. the ISO time string).  If ``False`` then use float jd1 and jd2.

## TimeInfo.info_summary_stats {post}
When Time has mean, std, min, max methods:
funcs = [lambda x: getattr(x, stat)() for stat_name in MixinInfo._stats])

## Time.__array_priority__ {lead}
Make sure that reverse arithmetic (e.g., TimeDelta.__rmul__)
gets called over the __mul__ of Numpy arrays.

## Time._astropy_column_attrs {lead}
Declare that Time can be used as a Table column by defining the
attribute where column attributes will be stored.

## Time.__init__#if:isinstance(val, Time)/if:precision is not None {lead}
Update _time formatting parameters if explicitly specified

## Time.__init__#if:self.location is not None and (self.location.size > 1 and self.location.shape != self.shape)/try/assign:self.location {lead}
check the location can be broadcast to self's shape.

## Time._init_from_vals {doc}

        Set the internal _format, scale, and _time attrs from user
        inputs.  This handles coercion into the correct shapes and
        some basic input validation.
        

## Time._init_from_vals#assign:val {lead}
Coerce val into an array

## Time._init_from_vals#if:val2 is not None {lead}
If val2 is not None, ensure consistency

## Time._init_from_vals#assign:mask, val, val2 {lead}
If either of the input val, val2 are masked arrays then
find the masked elements and fill them.

## Time._time {lead}
Parse / convert input values into internal jd1, jd2 based on format

## Time._init_from_vals#if:mask is not False {lead}
If any inputs were masked then masked jd2 accordingly.  From above
routine ``mask`` must be either Python bool False or an bool ndarray
with shape broadcastable to jd2.

## Time._get_time_fmt {doc}

        Given the supplied val, val2, format and scale try to instantiate
        the corresponding TimeFormat class to convert the input values into
        the internal jd1 and jd2.

        If format is `None` and the input is a string-type or object array then
        guess available formats and stop when one matches.
        

## Time._get_time_fmt#if:format is None and val.dtype.kind in ('S', 'U', 'O')/call:formats.append {lead}
AstropyTime is a pseudo-format that isn't in the TIME_FORMATS registry,
but try to guess it at the end.

## Time.now {doc}

        Creates a new object corresponding to the instant in time this
        method is called.

        .. note::
            "Now" is determined using the `~datetime.datetime.utcnow`
            function, so its accuracy and precision is determined by that
            function.  Generally that means it is set by the accuracy of
            your system clock.

        Returns
        -------
        nowtime
            A new `Time` object (or a subclass of `Time` if this is called from
            such a subclass) at the current time.
        

## Time.now#assign:dtnow {lead}
call `utcnow` immediately to be sure it's ASAP

## Time.format~2 {doc}
Set time format

## Time.format~2#if:hasattr(format_cls, 'subfmts') {lead}
If current output subformat is not in the new format then replace
with default '*'

## Time.scale {doc}
Time scale

## Time._set_scale {doc}

        This is the key routine that actually does time scale conversions.
        This is not public and not connected to the read-only scale property.
        

## Time._set_scale#assign:xform {lead}
Determine the chain of scale transformations to get from the current
scale to the new scale.  MULTI_HOPS contains a dict of all
transformations (xforms) that require intermediate xforms.
The MULTI_HOPS dict is keyed by (sys1, sys2) in alphabetical order.

## Time._set_scale#if:xform_sort != xform {lead}
If we made the reverse xform then reverse it now.

## Time._set_scale#assign:jd1, jd2 {lead}
Transform the jd1,2 pairs through the chain of scale xforms.

## Time._set_scale#for:sys1, sys2 in zip(xforms[:-1], xforms[1:])/assign:args {lead}
Some xforms require an additional delta_ argument that is
provided through Time methods.  These values may be supplied by
the user or computed based on available approximations.  The
get_delta_ methods are available for only one combination of
sys1, sys2 though the property applies for both xform directions.

## Time.precision~1 {doc}

        Decimal precision when outputting seconds as floating point (int
        value between 0 and 9 inclusive).
        

## Time.in_subfmt~1 {doc}

        Unix wildcard pattern to select subformats for parsing string input
        times.
        

## Time.out_subfmt~1 {doc}

        Unix wildcard pattern to select subformats for outputting times.
        

## Time.shape~1 {doc}
The shape of the time instances.

        Like `~numpy.ndarray.shape`, can be set to a new shape by assigning a
        tuple.  Note that if different instances share some but not all
        underlying data, setting the shape of one instance can make the other
        instance unusable.  Hence, it is strongly recommended to get new,
        reshaped instances with the ``reshape`` method.

        Raises
        ------
        AttributeError
            If the shape of the ``jd1``, ``jd2``, ``location``,
            ``delta_ut1_utc``, or ``delta_tdb_tt`` attributes cannot be changed
            without the arrays being copied.  For these cases, use the
            `Time.reshape` method (which copies any arrays that cannot be
            reshaped in-place).
        

## Time.shape~2#assign:reshaped {lead}
We have to keep track of arrays that were already reshaped,
since we may have to return those to their original shape if a later
shape-setting fails.

## Time.shape~2#for:obj, attr in ((self._time, 'jd1'), (self._time, 'jd2'), (self, '_delta_ut1_utc'), (self, '_delta_tdb_tt'), (self, 'location')) {lead}
In-place reshape of data/attributes.  Need to access _time.jd1/2 not
self.jd1/2 because the latter are not guaranteed to be the actual
data, and in fact should not be directly changeable from the public
API.

## Time.jd1 {doc}

        First of the two doubles that internally store time value(s) in JD.
        

## Time.jd2 {doc}

        Second of the two doubles that internally store time value(s) in JD.
        

## Time.value {doc}
Time value(s) in current format

## Time.value#return {lead}
The underlying way to get the time values for the current format is:
    self._shaped_like_input(self._time.to_value(parent=self))
This is done in __getattr__.  By calling getattr(self, self.format)
the ``value`` attribute is cached.

## Time._make_value_equivalent {doc}
Coerce setitem value into an equivalent Time object

## Time._make_value_equivalent#if:self.location is not None and self.location.shape {lead}
If there is a vector location then broadcast to the Time shape
and then select with ``item``

## Time._make_value_equivalent#if:isinstance(value, Time)/if:self_location is None and value.location is None {lead}
Make sure locations are compatible.  Location can be either None or
a Location object.

## Time.__setitem__#del:self.cache {lead}
Any use of setitem results in immediate cache invalidation

## Time.__setitem__#for:attr in ('_delta_tdb_tt', '_delta_ut1_utc') {lead}
Setting invalidates transform deltas

## Time.__setitem__#if:self.scale is not None {lead}
Finally directly set the jd1/2 values.  Locations are known to match.

## Time.light_travel_time {doc}
Light travel time correction to the barycentre or heliocentre.

        The frame transformations used to calculate the location of the solar
        system barycentre and the heliocentre rely on the erfa routine epv00,
        which is consistent with the JPL DE405 ephemeris to an accuracy of
        11.2 km, corresponding to a light travel time of 4 microseconds.

        The routine assumes the source(s) are at large distance, i.e., neglects
        finite-distance effects.

        Parameters
        ----------
        skycoord : `~astropy.coordinates.SkyCoord`
            The sky location to calculate the correction for.
        kind : str, optional
            ``'barycentric'`` (default) or ``'heliocentric'``
        location : `~astropy.coordinates.EarthLocation`, optional
            The location of the observatory to calculate the correction for.
            If no location is given, the ``location`` attribute of the Time
            object is used
        ephemeris : str, optional
            Solar system ephemeris to use (e.g., 'builtin', 'jpl'). By default,
            use the one set with ``astropy.coordinates.solar_system_ephemeris.set``.
            For more information, see `~astropy.coordinates.solar_system_ephemeris`.

        Returns
        -------
        time_offset : `~astropy.time.TimeDelta`
            The time offset between the barycentre or Heliocentre and Earth,
            in TDB seconds.  Should be added to the original time to get the
            time in the Solar system barycentre or the Heliocentre.
        

## Time.light_travel_time#if:not skycoord.is_transformable_to(ICRS()) {lead}
ensure sky location is ICRS compatible

## Time.light_travel_time#try {lead}
get location of observatory in ITRS coordinates at this Time

## Time.light_travel_time#with:solar_system_ephemeris.set(ephemeris)/if:kind.lower() == 'heliocentric'/assign:cpos {lead}
convert to heliocentric coordinates, aligned with ICRS

## Time.light_travel_time#with:solar_system_ephemeris.set(ephemeris)/if:kind.lower() == 'heliocentric'/else/assign:gcrs_coo {lead}
first we need to convert to GCRS coordinates with the correct
obstime, since ICRS coordinates have no frame time

## Time.light_travel_time#with:solar_system_ephemeris.set(ephemeris)/if:kind.lower() == 'heliocentric'/else/assign:cpos {lead}
convert to barycentric (BCRS) coordinates, aligned with ICRS

## Time.light_travel_time#assign:spos~1 {lead}
get unit ICRS vector to star

## Time.light_travel_time#assign:cpos {lead}
Move X,Y,Z to last dimension, to enable possible broadcasting below.

## Time.light_travel_time#assign:tcor_val {lead}
calculate light travel time correction

## Time.sidereal_time {doc}
Calculate sidereal time.

        Parameters
        ---------------
        kind : str
            ``'mean'`` or ``'apparent'``, i.e., accounting for precession
            only, or also for nutation.
        longitude : `~astropy.units.Quantity`, `str`, or `None`; optional
            The longitude on the Earth at which to compute the sidereal time.
            Can be given as a `~astropy.units.Quantity` with angular units
            (or an `~astropy.coordinates.Angle` or
            `~astropy.coordinates.Longitude`), or as a name of an
            observatory (currently, only ``'greenwich'`` is supported,
            equivalent to 0 deg).  If `None` (default), the ``lon`` attribute of
            the Time object is used.
        model : str or `None`; optional
            Precession (and nutation) model to use.  The available ones are:
            - {0}: {1}
            - {2}: {3}
            If `None` (default), the last (most recent) one from the appropriate
            list above is used.

        Returns
        -------
        sidereal time : `~astropy.coordinates.Longitude`
            Sidereal time as a quantity with units of hourangle
        

## Time.sidereal_time {lead}
docstring is formatted below

## Time.sidereal_time#if:longitude is None/else/assign:longitude {lead}
sanity check on input

## Time._erfa_sidereal_time {doc}
Calculate a sidereal time using a IAU precession/nutation model.

## Time.copy {doc}

        Return a fully independent copy the Time object, optionally changing
        the format.

        If ``format`` is supplied then the time format of the returned Time
        object will be set accordingly, otherwise it will be unchanged from the
        original.

        In this method a full copy of the internal time arrays will be made.
        The internal time arrays are normally not changeable by the user so in
        most cases the ``replicate()`` method should be used.

        Parameters
        ----------
        format : str, optional
            Time format of the copy.

        Returns
        -------
        tm : Time object
            Copy of this object
        

## Time.replicate {doc}

        Return a replica of the Time object, optionally changing the format.

        If ``format`` is supplied then the time format of the returned Time
        object will be set accordingly, otherwise it will be unchanged from the
        original.

        If ``copy`` is set to `True` then a full copy of the internal time arrays
        will be made.  By default the replica will use a reference to the
        original arrays when possible to save memory.  The internal time arrays
        are normally not changeable by the user so in most cases it should not
        be necessary to set ``copy`` to `True`.

        The convenience method copy() is available in which ``copy`` is `True`
        by default.

        Parameters
        ----------
        format : str, optional
            Time format of the replica.
        copy : bool, optional
            Return a true copy instead of using references where possible.

        Returns
        -------
        tm : Time object
            Replica of this object
        

## Time._apply {doc}
Create a new time object, possibly applying a method to the arrays.

        Parameters
        ----------
        method : str or callable
            If string, can be 'replicate'  or the name of a relevant
            `~numpy.ndarray` method. In the former case, a new time instance
            with unchanged internal data is created, while in the latter the
            method is applied to the internal ``jd1`` and ``jd2`` arrays, as
            well as to possible ``location``, ``_delta_ut1_utc``, and
            ``_delta_tdb_tt`` arrays.
            If a callable, it is directly applied to the above arrays.
            Examples: 'copy', '__getitem__', 'reshape', `~numpy.broadcast_to`.
        args : tuple
            Any positional arguments for ``method``.
        kwargs : dict
            Any keyword arguments for ``method``.  If the ``format`` keyword
            argument is present, this will be used as the Time format of the
            replica.

        Examples
        --------
        Some ways this is used internally::

            copy : ``_apply('copy')``
            replicate : ``_apply('replicate')``
            reshape : ``_apply('reshape', new_shape)``
            index or slice : ``_apply('__getitem__', item)``
            broadcast : ``_apply(np.broadcast, shape=new_shape)``
        

## Time._apply#assign:tm {lead}
Get a new instance of our class and set its attributes directly.

## Time._apply#for:attr in ('_delta_ut1_utc', '_delta_tdb_tt', 'location', 'precision', 'in_subfmt', 'out_subfmt') {lead}
Optional ndarray attributes.

## Time._apply#for:attr in ('_delta_ut1_utc', '_delta_tdb_tt', 'location', 'precision', 'in_subfmt', 'out_subfmt')/if:apply_method/if:getattr(val, 'size', 1) > 1 {lead}
Apply the method to any value arrays (though skip if there is
only a single element and the method would return a view,
since in that case nothing would change).

## Time._apply#for:attr in ('_delta_ut1_utc', '_delta_tdb_tt', 'location', 'precision', 'in_subfmt', 'out_subfmt')/if:apply_method/if:getattr(val, 'size', 1) > 1/elif:method == 'copy' or method == 'flatten'/assign:val {lead}
flatten should copy also for a single element array, but
we cannot use it directly for array scalars, since it
always returns a one-dimensional array. So, just copy.

## Time._apply#if:'info' in self.__dict__ {lead}
Copy other 'info' attr only if it has actually been defined.
See PR #3898 for further explanation and justification, along
with Quantity.__array_finalize__

## Time._apply#if:new_format not in tm.FORMATS {lead}
Make the new internal _time object corresponding to the format
in the copy.  If the format is unchanged this process is lightweight
and does not create any new arrays.

## Time.__copy__ {doc}

        Overrides the default behavior of the `copy.copy` function in
        the python stdlib to behave like `Time.copy`. Does *not* make a
        copy of the JD arrays - only copies by reference.
        

## Time.__deepcopy__ {doc}

        Overrides the default behavior of the `copy.deepcopy` function
        in the python stdlib to behave like `Time.copy`. Does make a
        copy of the JD arrays.
        

## Time._advanced_index {doc}
Turn argmin, argmax output into an advanced index.

        Argmin, argmax output contains indices along a given axis in an array
        shaped like the other dimensions.  To use this to get values at the
        correct location, a list is constructed in which the other axes are
        indexed sequentially.  For ``keepdims`` is ``True``, the net result is
        the same as constructing an index grid with ``np.ogrid`` and then
        replacing the ``axis`` item with ``indices`` with its shaped expanded
        at ``axis``. For ``keepdims`` is ``False``, the result is the same but
        with the ``axis`` dimension removed from all list entries.

        For ``axis`` is ``None``, this calls :func:`~numpy.unravel_index`.

        Parameters
        ----------
        indices : array
            Output of argmin or argmax.
        axis : int or None
            axis along which argmin or argmax was used.
        keepdims : bool
            Whether to construct indices that keep or remove the axis along
            which argmin or argmax was used.  Default: ``False``.

        Returns
        -------
        advanced_index : list of arrays
            Suitable for use as an advanced index.
        

## Time.argmin {doc}
Return indices of the minimum values along the given axis.

        This is similar to :meth:`~numpy.ndarray.argmin`, but adapted to ensure
        that the full precision given by the two doubles ``jd1`` and ``jd2``
        is used.  See :func:`~numpy.argmin` for detailed documentation.
        

## Time.argmin#assign:jd {lead}
first get the minimum at normal precision.

## Time.argmin#if:NUMPY_LT_1_11_2/assign:approx {lead}
MaskedArray.min ignores keepdims so do it by hand

## Time.argmin#assign:dt {lead}
Approx is very close to the true minimum, and by subtracting it at
full precision, all numbers near 0 can be represented correctly,
so we can be sure we get the true minimum.
The below is effectively what would be done for
dt = (self - self.__class__(approx, format='jd')).jd
which translates to:
approx_jd1, approx_jd2 = day_frac(approx, 0.)
dt = (self.jd1 - approx_jd1) + (self.jd2 - approx_jd2)

## Time.argmax {doc}
Return indices of the maximum values along the given axis.

        This is similar to :meth:`~numpy.ndarray.argmax`, but adapted to ensure
        that the full precision given by the two doubles ``jd1`` and ``jd2``
        is used.  See :func:`~numpy.argmax` for detailed documentation.
        

## Time.argmax#assign:jd {lead}
For procedure, see comment on argmin.

## Time.argmax#if:NUMPY_LT_1_11_2/assign:approx {lead}
MaskedArray.max ignores keepdims so do it by hand (numpy <= 1.10)

## Time.argsort {doc}
Returns the indices that would sort the time array.

        This is similar to :meth:`~numpy.ndarray.argsort`, but adapted to ensure
        that the full precision given by the two doubles ``jd1`` and ``jd2``
        is used, and that corresponding attributes are copied.  Internally,
        it uses :func:`~numpy.lexsort`, and hence no sort method can be chosen.
        

## Time.min {doc}
Minimum along a given axis.

        This is similar to :meth:`~numpy.ndarray.min`, but adapted to ensure
        that the full precision given by the two doubles ``jd1`` and ``jd2``
        is used, and that corresponding attributes are copied.

        Note that the ``out`` argument is present only for compatibility with
        ``np.min``; since `Time` instances are immutable, it is not possible
        to have an actual ``out`` to store the result in.
        

## Time.max {doc}
Maximum along a given axis.

        This is similar to :meth:`~numpy.ndarray.max`, but adapted to ensure
        that the full precision given by the two doubles ``jd1`` and ``jd2``
        is used, and that corresponding attributes are copied.

        Note that the ``out`` argument is present only for compatibility with
        ``np.max``; since `Time` instances are immutable, it is not possible
        to have an actual ``out`` to store the result in.
        

## Time.ptp {doc}
Peak to peak (maximum - minimum) along a given axis.

        This is similar to :meth:`~numpy.ndarray.ptp`, but adapted to ensure
        that the full precision given by the two doubles ``jd1`` and ``jd2``
        is used.

        Note that the ``out`` argument is present only for compatibility with
        `~numpy.ptp`; since `Time` instances are immutable, it is not possible
        to have an actual ``out`` to store the result in.
        

## Time.sort {doc}
Return a copy sorted along the specified axis.

        This is similar to :meth:`~numpy.ndarray.sort`, but internally uses
        indexing with :func:`~numpy.lexsort` to ensure that the full precision
        given by the two doubles ``jd1`` and ``jd2`` is kept, and that
        corresponding attributes are properly sorted and copied as well.

        Parameters
        ----------
        axis : int or None
            Axis to be sorted.  If ``None``, the flattened array is sorted.
            By default, sort over the last axis.
        

## Time.cache~1 {doc}

        Return the cache associated with this instance.
        

## Time.__getattr__ {doc}

        Get dynamic attributes to output format or do timescale conversion.
        

## Time.__getattr__#if:attr in self.SCALES and self.scale is not None/if:attr not in cache/if:attr == self.scale/else/if:tm.shape/assign:tm.writeable {lead}
Prevent future modification of cached array-like object

## Time.__getattr__#if:attr in self.SCALES and self.scale is not None/elif:attr in TIME_SCALES {trail}
allowed ones done above (self.SCALES)

## Time.__getattr__#if:attr in self.SCALES and self.scale is not None/else/return {lead}
Should raise AttributeError

## Time._match_shape {doc}

        Ensure that `val` is matched to length of self.  If val has length 1
        then broadcast, otherwise cast to double and make sure shape matches.
        

## Time._match_shape#assign:val/arg:val {trail}
be conservative and copy

## Time._match_shape#if:val.size > 1 and val.shape != self.shape/try/assign:val {lead}
check the value can be broadcast to the shape of self.

## Time._get_delta_ut1_utc {lead}
Property for ERFA DUT arg = UT1 - UTC

## Time._get_delta_ut1_utc {doc}

        Get ERFA DUT arg = UT1 - UTC.  This getter takes optional jd1 and
        jd2 args because it gets called that way when converting time scales.
        If delta_ut1_utc is not yet set, this will interpolate them from the
        the IERS table.
        

## Time._get_delta_ut1_utc#if:not hasattr(self, '_delta_ut1_utc') {lead}
Sec. 4.3.1: the arg DUT is the quantity delta_UT1 = UT1 - UTC in
seconds. It is obtained from tables published by the IERS.

## Time._get_delta_ut1_utc#if:not hasattr(self, '_delta_ut1_utc')/if:jd1 is None {lead}
jd1, jd2 are normally set (see above), except if delta_ut1_utc
is access directly; ensure we behave as expected for that case

## Time._get_delta_ut1_utc#if:not hasattr(self, '_delta_ut1_utc')/assign:delta {lead}
interpolate UT1-UTC in IERS table

## Time._get_delta_ut1_utc#if:not hasattr(self, '_delta_ut1_utc')/if:scale == 'ut1' {lead}
if we interpolated using UT1 jds, we may be off by one
second near leap seconds (and very slightly off elsewhere)

## Time._get_delta_ut1_utc#if:not hasattr(self, '_delta_ut1_utc')/if:scale == 'ut1'/assign:jd1_utc, jd2_utc {lead}
calculate UTC using the offset we got; the ERFA routine
is tolerant of leap seconds, so will do this right

## Time._get_delta_ut1_utc#if:not hasattr(self, '_delta_ut1_utc')/if:scale == 'ut1'/assign:delta {lead}
calculate a better estimate using the nearly correct UTC

## Time._set_delta_ut1_utc#if:hasattr(val, 'to') {trail}
Matches Quantity but also TimeDelta.

## Time.delta_ut1_utc {lead}
Note can't use @property because _get_delta_tdb_tt is explicitly
called with the optional jd1 and jd2 args.

## Time._get_delta_tdb_tt {lead}
Property for ERFA DTR arg = TDB - TT

## Time._get_delta_tdb_tt#if:not hasattr(self, '_delta_tdb_tt')/if:jd1 is None or jd2 is None {lead}
If jd1 and jd2 are not provided (which is the case for property
attribute access) then require that the time scale is TT or TDB.
Otherwise the computations here are not correct.

## Time._get_delta_tdb_tt#if:not hasattr(self, '_delta_tdb_tt')/assign:njd1, njd2~1 {lead}
First go from the current input time (which is either
TDB or TT) to an approximate UT1.  Since TT and TDB are
pretty close (few msec?), assume TT.  Similarly, since the
UT1 terms are very small, use UTC instead of UT1.

## Time._get_delta_tdb_tt#if:not hasattr(self, '_delta_tdb_tt')/assign:ut {lead}
subtract 0.5, so UT is fraction of the day from midnight

## Time._get_delta_tdb_tt#if:not hasattr(self, '_delta_tdb_tt')/assign:lon {lead}
Geodetic params needed for d_tdb_tt()

## Time._set_delta_tdb_tt#if:hasattr(val, 'to') {trail}
Matches Quantity but also TimeDelta.

## Time.delta_tdb_tt {lead}
Note can't use @property because _get_delta_tdb_tt is explicitly
called with the optional jd1 and jd2 args.

## Time.__sub__#assign:other_is_delta {lead}
Tdelta - something is dealt with in TimeDelta, so we have
T      - Tdelta = T
T      - T      = Tdelta

## Time.__sub__#if:other_is_delta~1 {lead}
we need a constant scale to calculate, which is guaranteed for
TimeDelta, but not for Time (which can be UTC)

## Time.__sub__#if:other_is_delta~1 {trail}
T - Tdelta

## Time.__sub__#if:other_is_delta~1/for:attr in ('_delta_ut1_utc', '_delta_tdb_tt') {lead}
remove attributes that are invalidated by changing time

## Time.__sub__#if:other_is_delta~1/else {trail}
T - T

## Time.__sub__#if:other_is_delta~1/else/assign:out {lead}
set up TimeDelta, subtraction to be done shortly

## Time.__sub__#if:other_is_delta~2/call:out._set_scale {lead}
Go back to left-side scale if needed

## Time.__add__#if:not isinstance(other, TimeDelta) {lead}
Tdelta + something is dealt with in TimeDelta, so we have
T      + Tdelta = T
T      + T      = error

## Time.__add__#assign:out {lead}
ideally, we calculate in the scale of the Time item, since that is
what we want the output in, but this may not be possible, since
TimeDelta cannot be converted arbitrarily

## Time.__add__#for:attr in ('_delta_ut1_utc', '_delta_tdb_tt') {lead}
remove attributes that are invalidated by changing time

## Time.__add__#call:out._set_scale {lead}
Go back to left-side scale if needed

## Time._time_difference {doc}
If other is of same class as self, return difference in self.scale.
        Otherwise, raise OperandTypeError.
        

## Time.__eq__ {doc}

        If other is an incompatible object for comparison, return `False`.
        Otherwise, return `True` if the time difference between self and
        other is zero.
        

## Time.__ne__ {doc}

        If other is an incompatible object for comparison, return `True`.
        Otherwise, return `False` if the time difference between self and
        other is zero.
        

## TimeDelta._set_scale {doc}

        This is the key routine that actually does time scale conversions.
        This is not public and not connected to the read-only scale property.
        

## TimeDelta._set_scale#assign:scale_offset {lead}
For TimeDelta, there can only be a change in scale factor,
which is written as time2 - time1 = scale_offset * time1

## TimeDelta.__add__#if:isinstance(other, Time) {lead}
only deal with TimeDelta + TimeDelta

## TimeDelta.__add__#if:self.scale is not None and self.scale not in other.SCALES or other.scale is not None and other.scale not in self.SCALES {lead}
the scales should be compatible (e.g., cannot convert TDB to TAI)

## TimeDelta.__add__#if:self.scale is not None or other.scale is None {lead}
adjust the scale of other if the scale of self is set (or no scales)

## TimeDelta.__sub__#if:isinstance(other, Time) {lead}
only deal with TimeDelta - TimeDelta

## TimeDelta.__sub__#if:self.scale is not None and self.scale not in other.SCALES or other.scale is not None and other.scale not in self.SCALES {lead}
the scales should be compatible (e.g., cannot convert TDB to TAI)

## TimeDelta.__sub__#if:self.scale is not None or other.scale is None {lead}
adjust the scale of other if the scale of self is set (or no scales)

## TimeDelta.__neg__ {doc}
Negation of a `TimeDelta` object.

## TimeDelta.__abs__ {doc}
Absolute value of a `TimeDelta` object.

## TimeDelta.__mul__ {doc}
Multiplication of `TimeDelta` objects by numbers/arrays.

## TimeDelta.__mul__#if:isinstance(other, Time) {lead}
check needed since otherwise the self.jd1 * other multiplication
would enter here again (via __rmul__)

## TimeDelta.__mul__#try~1 {trail}
convert to straight float if dimensionless quantity

## TimeDelta.__mul__#try~2/except:Exception {trail}
try downgrading self to a quantity

## TimeDelta.__rmul__ {doc}
Multiplication of numbers/arrays with `TimeDelta` objects.

## TimeDelta.__div__ {doc}
Division of `TimeDelta` objects by numbers/arrays.

## TimeDelta.__rdiv__ {doc}
Division by `TimeDelta` objects of numbers/arrays.

## TimeDelta.__truediv__ {doc}
Division of `TimeDelta` objects by numbers/arrays.

## TimeDelta.__truediv__#try~1 {lead}
cannot do __mul__(1./other) as that looses precision

## TimeDelta.__truediv__#try~2 {trail}
convert to straight float if dimensionless quantity

## TimeDelta.__truediv__#try~2/except:Exception {trail}
try downgrading self to a quantity

## TimeDelta.__rtruediv__ {doc}
Division by `TimeDelta` objects of numbers/arrays.

## TimeDelta._make_value_equivalent {doc}
Coerce setitem value into an equivalent TimeDelta object

## _make_array {doc}

    Take ``val`` and convert/reshape to an array.  If ``copy`` is `True`
    then copy input values.

    Returns
    -------
    val : ndarray
        Array version of ``val``.
    

## _make_array#if:not (val.dtype == np.float64 or val.dtype.kind in 'OSUa') {lead}
Allow only float64, string or object arrays as input
(object is for datetime, maybe add more specific test later?)
This also ensures the right byteorder for float64 (closes #2942).

## _check_for_masked_and_fill {doc}

    If ``val`` or ``val2`` are masked arrays then fill them and cast
    to ndarray.

    Returns a mask corresponding to the logical-or of masked elements
    in ``val`` and ``val2``.  If neither is masked then the return ``mask``
    is ``None``.

    If either ``val`` or ``val2`` are masked then they are replaced
    with filled versions of themselves.

    Parameters
    ----------
    val : ndarray or MaskedArray
        Input val
    val2 : ndarray or MaskedArray
        Input val2

    Returns
    -------
    mask, val, val2: ndarray or None
        Mask: (None or bool ndarray), val, val2: ndarray
    

## _check_for_masked_and_fill.get_as_filled_ndarray {doc}

        Fill the given MaskedArray ``val`` from the first non-masked
        element in the array.  This ensures that upstream Time initialization
        will succeed.

        Note that nothing happens if there are no masked elements.
        

## _check_for_masked_and_fill.get_as_filled_ndarray#if:np.any(val.mask)/assign:mask {lead}
Final mask is the logical-or of inputs

## _check_for_masked_and_fill.get_as_filled_ndarray#if:np.any(val.mask)/assign:val_unmasked {lead}
First unmasked element.  If all elements are masked then
use fill_value=None from above which will use val.fill_value.
As long as the user has set this appropriately then all will
be fine.

## _check_for_masked_and_fill.get_as_filled_ndarray#if:np.any(val.mask)/assign:val_unmasked {trail}
1-d ndarray of unmasked values

## _check_for_masked_and_fill.get_as_filled_ndarray#assign:val {lead}
Fill the input ``val``.  If fill_value is None then this just returns
an ndarray view of val (no copy).
