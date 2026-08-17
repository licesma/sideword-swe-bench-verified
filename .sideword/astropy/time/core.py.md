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


## <module>#import:.formats~1 {lead}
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

## _LeapSecondsCheck.NOT_STARTED {trail}
No thread has reached the check

## _LeapSecondsCheck.RUNNING {trail}
A thread is running update_leap_seconds (_LEAP_SECONDS_LOCK is held)

## _LeapSecondsCheck.DONE {trail}
update_leap_seconds has completed

## _compress_array_dims {doc}
Compress array by allowing at most 2 * edgeitems + 1 in each dimension.

    Parameters
    ----------
    arr : array-like
        Array to compress.

    Returns
    -------
    out : array-like
        Compressed array.
    

## _compress_array_dims#for:dim in range(arr.ndim) {lead}
Build up a list of index arrays for each dimension, allowing no more than
2 * edgeitems + 1 elements in each dimension.

## _compress_array_dims#for:dim in range(arr.ndim)/if:arr.shape[dim] > 2 * edgeitems/call:idxs.append {lead}
The middle [edgeitems] value does not matter as it gets replaced
by ... in the output.

## _compress_array_dims#assign:idxs_ix {lead}
Use the magic np.ix_ function to effectively treat each index array as a
slicing operator.

## TimeInfoBase {doc}

    Container for meta information like name, description, format.  This is
    required when the object is used as a mixin column within a table, but can
    be used as a general way to store meta information.

    This base class is common between TimeInfo and TimeDeltaInfo.
    

## TimeInfoBase._represent_as_dict_extra_attrs {lead}
The usual tuple of attributes needed for serialization is replaced
by a property, since Time can be serialized different ways.

## TimeInfoBase._represent_as_dict_primary_data {lead}
When serializing, write out the `value` attribute using the column name.

## TimeInfoBase.__init__#if:bound {lead}
If bound to a data object instance then create the dict of attributes
which stores the info attribute values.

## TimeInfoBase.serialize_method {lead}
Specify how to serialize this object depending on context.
If ``True`` for a context, then use formatted ``value`` attribute
(e.g. the ISO time string).  If ``False`` then use float jd1 and jd2.

## TimeInfoBase.get_sortable_arrays {doc}

        Return a list of arrays which can be lexically sorted to represent
        the order of the parent column.

        Returns
        -------
        arrays : list of ndarray
        

## TimeInfoBase.info_summary_stats {post}
When Time has mean, std, min, max methods:
funcs = [lambda x: getattr(x, stat)() for stat_name in MixinInfo._stats])

## TimeInfoBase._construct_from_dict#if:"jd1" in map and "jd2" in map/assign:format {lead}
Initialize as JD but revert to desired format and out_subfmt (if needed)

## TimeInfoBase.new_like {doc}

        Return a new Time instance which is consistent with the input Time objects
        ``cols`` and has ``length`` rows.

        This is intended for creating an empty Time instance whose elements can
        be set in-place for table operations like join or vstack.  It checks
        that the input locations and attributes are consistent.  This is used
        when a Time object is used as a mixin column in an astropy Table.

        Parameters
        ----------
        cols : list
            List of input columns (Time objects)
        length : int
            Length of the output column object
        metadata_conflicts : str ('warn'|'error'|'silent')
            How to handle metadata conflicts
        name : str
            Output column name

        Returns
        -------
        col : Time (or subclass)
            Empty instance of this class consistent with ``cols``

        

## TimeInfoBase.new_like#assign:attrs {lead}
Get merged info attributes like shape, dtype, format, description, etc.

## TimeInfoBase.new_like#call:attrs.pop/arg:"dtype" {trail}
Not relevant for Time

## TimeInfoBase.new_like#for:col in cols[1:] {lead}
Check that location is consistent for all Time objects

## TimeInfoBase.new_like#for:col in cols[1:]/try {lead}
This is the method used by __setitem__ to ensure that the right side
has a consistent location (and coerce data if necessary, but that does
not happen in this case since `col` is already a Time object).  If this
passes then any subsequent table operations via setitem will work.

## TimeInfoBase.new_like#assign:shape {lead}
Make a new Time object with the desired shape and attributes

## TimeInfoBase.new_like#assign:jd2000 {trail}
Arbitrary JD value J2000.0 that will work with ERFA

## TimeInfoBase.new_like#for:attr, value in attrs.items() {lead}
Set remaining info attributes

## TimeInfo {doc}

    Container for meta information like name, description, format.  This is
    required when the object is used as a mixin column within a table, but can
    be used as a general way to store meta information.
    

## TimeInfo._represent_as_dict {doc}
Get the values for the parent ``attrs`` and return as a dict.

        By default, uses '_represent_as_dict_attrs'.
        

## TimeInfo._represent_as_dict#if:self._serialize_context == "ecsv" and map["format"] == "datetime64" and "value" in map {lead~1}
TODO: refactor these special cases into the TimeFormat classes?

## TimeInfo._represent_as_dict#if:self._serialize_context == "ecsv" and map["format"] == "datetime64" and "value" in map {lead~2}
The datetime64 format requires special handling for ECSV (see #12840).
The `value` has numpy dtype datetime64 but this is not an allowed
datatype for ECSV. Instead convert to a string representation.

## TimeInfo._represent_as_dict#if:map["format"] == "datetime" and "value" in map {lead}
The datetime format is serialized as ISO with no loss of precision.

## TimeInfo._construct_from_dict#if:map["format"] == "datetime64" and "value" in map and map["value"].dtype.kind == "U" {lead}
See comment above. May need to convert string back to datetime64.
Note that _serialize_context is not set here so we just look for the
string value directly.

## TimeInfo._construct_from_dict#if:map["format"] == "datetime" and "value" in map {lead}
Convert back to datetime objects for datetime format.

## TimeDeltaInfo {doc}

    Container for meta information like name, description, format.  This is
    required when the object is used as a mixin column within a table, but can
    be used as a general way to store meta information.
    

## TimeDeltaInfo.new_like {doc}

        Return a new TimeDelta instance which is consistent with the input Time objects
        ``cols`` and has ``length`` rows.

        This is intended for creating an empty Time instance whose elements can
        be set in-place for table operations like join or vstack.  It checks
        that the input locations and attributes are consistent.  This is used
        when a Time object is used as a mixin column in an astropy Table.

        Parameters
        ----------
        cols : list
            List of input columns (Time objects)
        length : int
            Length of the output column object
        metadata_conflicts : str ('warn'|'error'|'silent')
            How to handle metadata conflicts
        name : str
            Output column name

        Returns
        -------
        col : Time (or subclass)
            Empty instance of this class consistent with ``cols``

        

## TimeDeltaInfo.new_like#assign:attrs {lead}
Get merged info attributes like shape, dtype, format, description, etc.

## TimeDeltaInfo.new_like#call:attrs.pop/arg:"dtype" {trail}
Not relevant for Time

## TimeDeltaInfo.new_like#assign:shape {lead}
Make a new Time object with the desired shape and attributes

## TimeDeltaInfo.new_like#for:attr, value in attrs.items() {lead}
Set remaining info attributes

## TimeBase {doc}
Base time class from which Time and TimeDelta inherit.

## TimeBase.__array_priority__ {lead}
Make sure that reverse arithmetic (e.g., TimeDelta.__rmul__)
gets called over the __mul__ of Numpy arrays.

## TimeBase._astropy_column_attrs {lead}
Declare that Time can be used as a Table column by defining the
attribute where column attributes will be stored.

## TimeBase._init_from_vals {doc}

        Set the internal _format, scale, and _time attrs from user
        inputs.  This handles coercion into the correct shapes and
        some basic input validation.
        

## TimeBase._init_from_vals#assign:val {lead}
Coerce val into an array

## TimeBase._init_from_vals#if:val2 is not None {lead}
If val2 is not None, ensure consistency

## TimeBase._init_from_vals#assign:mask, val, val2 {lead}
If either of the input val, val2 are masked arrays then
find the masked elements and fill them.

## TimeBase._time {lead}
Parse / convert input values into internal jd1, jd2 based on format

## TimeBase._init_from_vals#if:hasattr(self._time, "_location") {lead}
Hack from #9969 to allow passing the location value that has been
collected by the TimeAstropyTime format class up to the Time level.
TODO: find a nicer way.

## TimeBase._init_from_vals#if:mask is not False {lead}
If any inputs were masked then masked jd2 accordingly.  From above
routine ``mask`` must be either Python bool False or an bool ndarray
with shape broadcastable to jd2.

## TimeBase._init_from_vals#if:mask is not False/assign:self._time.jd1[mask] {trail}
Set to JD for 2000-01-01

## TimeBase._get_time_fmt {doc}

        Given the supplied val, val2, format and scale try to instantiate
        the corresponding TimeFormat class to convert the input values into
        the internal jd1 and jd2.

        If format is `None` and the input is a string-type or object array then
        guess available formats and stop when one matches.
        

## TimeBase._get_time_fmt#if:format is None and ( val.dtype.kind in ("S", "U", "O", "M") or val.dtype.names )/assign:formats {lead}
Input is a string, object, datetime, or a table-like ndarray
(structured array, recarray). These input types can be
uniquely identified by the format classes.

## TimeBase._get_time_fmt#if:format is None and ( val.dtype.kind in ("S", "U", "O", "M") or val.dtype.names )/call:formats.append {lead}
AstropyTime is a pseudo-format that isn't in the TIME_FORMATS registry,
but try to guess it at the end.

## TimeBase._get_time_fmt#for:name, cls in formats/try/except:(ValueError, TypeError)/if:len(formats) == 1 {lead}
If ``format`` specified then there is only one possibility, so raise
immediately and include the upstream exception message to make it
easier for user to see what is wrong.

## TimeBase.format~2 {doc}
Set time format.

## TimeBase.format~2#assign:self._time {lead}
Get the new TimeFormat object to contain time in new format.  Possibly
coerce in/out_subfmt to '*' (default) if existing subfmt values are
not valid in the new format.

## TimeBase.to_string {doc}
Output a string representation of the Time or TimeDelta object.

        Similar to ``str(self.value)`` (which uses numpy array formatting) but
        array values are evaluated only for the items that actually are output.
        For large arrays this can be a substantial performance improvement.

        Returns
        -------
        out : str
            String representation of the time values.

        

## TimeBase.to_string#if:self.size < npo["threshold"]/else/assign:tm {lead}
Compress time object by allowing at most 2 * npo["edgeitems"] + 1
in each dimension. Then force numpy to use "summary mode" of
showing only the edge items by setting the size threshold to 0.
TODO: use np.core.arrayprint._leading_trailing if we have support for
np.concatenate. See #8610.

## TimeBase.scale {doc}
Time scale.

## TimeBase._set_scale {doc}

        This is the key routine that actually does time scale conversions.
        This is not public and not connected to the read-only scale property.
        

## TimeBase._set_scale#if:scale == "utc" or self.scale == "utc"/call:_check_leapsec {lead}
If doing a transform involving UTC then check that the leap
seconds table is up to date.

## TimeBase._set_scale#assign:xform {lead}
Determine the chain of scale transformations to get from the current
scale to the new scale.  MULTI_HOPS contains a dict of all
transformations (xforms) that require intermediate xforms.
The MULTI_HOPS dict is keyed by (sys1, sys2) in alphabetical order.

## TimeBase._set_scale#if:xform_sort != xform {lead}
If we made the reverse xform then reverse it now.

## TimeBase._set_scale#assign:jd1, jd2~1 {lead}
Transform the jd1,2 pairs through the chain of scale xforms.

## TimeBase._set_scale#for:sys1, sys2 in zip(xforms[:-1], xforms[1:])/assign:args {lead}
Some xforms require an additional delta_ argument that is
provided through Time methods.  These values may be supplied by
the user or computed based on available approximations.  The
get_delta_ methods are available for only one combination of
sys1, sys2 though the property applies for both xform directions.

## TimeBase.precision~1 {doc}

        Decimal precision when outputting seconds as floating point (int
        value between 0 and 9 inclusive).
        

## TimeBase.in_subfmt~1 {doc}

        Unix wildcard pattern to select subformats for parsing string input
        times.
        

## TimeBase.out_subfmt~1 {doc}

        Unix wildcard pattern to select subformats for outputting times.
        

## TimeBase.out_subfmt~2#assign:self._time.out_subfmt {lead}
Setting the out_subfmt property here does validation of ``val``

## TimeBase.shape~1 {doc}
The shape of the time instances.

        Like `~numpy.ndarray.shape`, can be set to a new shape by assigning a
        tuple.  Note that if different instances share some but not all
        underlying data, setting the shape of one instance can make the other
        instance unusable.  Hence, it is strongly recommended to get new,
        reshaped instances with the ``reshape`` method.

        Raises
        ------
        ValueError
            If the new shape has the wrong total number of elements.
        AttributeError
            If the shape of the ``jd1``, ``jd2``, ``location``,
            ``delta_ut1_utc``, or ``delta_tdb_tt`` attributes cannot be changed
            without the arrays being copied.  For these cases, use the
            `Time.reshape` method (which copies any arrays that cannot be
            reshaped in-place).
        

## TimeBase.shape~2#assign:reshaped {lead}
We have to keep track of arrays that were already reshaped,
since we may have to return those to their original shape if a later
shape-setting fails.

## TimeBase.shape~2#for:obj, attr in ( (self._time, "jd1"), (self._time, "jd2"), (self, "_delta_ut1_utc"), (self, "_delta_tdb_tt"), (self, "location"), ) {lead}
In-place reshape of data/attributes.  Need to access _time.jd1/2 not
self.jd1/2 because the latter are not guaranteed to be the actual
data, and in fact should not be directly changeable from the public
API.

## TimeBase._shaped_like_input#if:self._time.jd1.shape/else/if:isinstance(value, np.ndarray) and not value.shape and not np.ma.is_masked(value) {lead}
zero-dimensional array, is it safe to unbox?

## TimeBase._shaped_like_input#if:self._time.jd1.shape/else/if:isinstance(value, np.ndarray) and not value.shape and not np.ma.is_masked(value)/if:value.dtype.kind == "M"/return {lead}
existing test doesn't want datetime64 converted

## TimeBase._shaped_like_input#if:self._time.jd1.shape/else/if:isinstance(value, np.ndarray) and not value.shape and not np.ma.is_masked(value)/if:value.dtype.kind == "M"/elif:value.dtype.fields/return {lead}
Unpack but keep field names; .item() doesn't
Still don't get python types in the fields

## TimeBase.jd1 {doc}

        First of the two doubles that internally store time value(s) in JD.
        

## TimeBase.jd2 {doc}

        Second of the two doubles that internally store time value(s) in JD.
        

## TimeBase.to_value {doc}
Get time values expressed in specified output format.

        This method allows representing the ``Time`` object in the desired
        output ``format`` and optional sub-format ``subfmt``.  Available
        built-in formats include ``jd``, ``mjd``, ``iso``, and so forth. Each
        format can have its own sub-formats

        For built-in numerical formats like ``jd`` or ``unix``, ``subfmt`` can
        be one of 'float', 'long', 'decimal', 'str', or 'bytes'.  Here, 'long'
        uses ``numpy.longdouble`` for somewhat enhanced precision (with
        the enhancement depending on platform), and 'decimal'
        :class:`decimal.Decimal` for full precision.  For 'str' and 'bytes', the
        number of digits is also chosen such that time values are represented
        accurately.

        For built-in date-like string formats, one of 'date_hms', 'date_hm', or
        'date' (or 'longdate_hms', etc., for 5-digit years in
        `~astropy.time.TimeFITS`).  For sub-formats including seconds, the
        number of digits used for the fractional seconds is as set by
        `~astropy.time.Time.precision`.

        Parameters
        ----------
        format : str
            The format in which one wants the time values. Default: the current
            format.
        subfmt : str or None, optional
            Value or wildcard pattern to select the sub-format in which the
            values should be given.  The default of '*' picks the first
            available for a given format, i.e., 'float' or 'date_hms'.
            If `None`, use the instance's ``out_subfmt``.

        

## TimeBase.to_value#if:format not in self.FORMATS {lead}
TODO: add a precision argument (but ensure it is keyword argument
only, to make life easier for TimeDelta.to_value()).

## TimeBase.to_value#assign:key {lead}
Try to keep cache behaviour like it was in astropy < 4.0.

## TimeBase.to_value#if:key not in cache/assign:kwargs {lead}
Some TimeFormat subclasses may not be able to handle being passes
on a out_subfmt. This includes some core classes like
TimeBesselianEpochString that do not have any allowed subfmts. But
those do deal with `self.out_subfmt` internally, so if subfmt is
the same, we do not pass it on.

## TimeBase.to_value#if:key not in cache/try/except:TypeError/call:tm._time._select_subfmts {lead}
Try validating subfmt, e.g. for formats like 'jyear_str' that
do not implement out_subfmt in to_value() (because there are
no allowed subformats).  If subfmt is not valid this gives the
same exception as would have occurred if the call to
`to_value()` had succeeded.

## TimeBase.to_value#if:key not in cache/try/except:TypeError/if:"unexpected keyword argument 'out_subfmt'" in str(exc) {lead}
Subfmt was valid, so fall back to the original exception to see
if it was lack of support for out_subfmt as a call arg.

## TimeBase.to_value#if:key not in cache/try/except:TypeError/if:"unexpected keyword argument 'out_subfmt'" in str(exc)/else/raise {lead}
Some unforeseen exception so raise.

## TimeBase.value {doc}
Time value(s) in current format.

## TimeBase.insert {doc}

        Insert values before the given indices in the column and return
        a new `~astropy.time.Time` or  `~astropy.time.TimeDelta` object.

        The values to be inserted must conform to the rules for in-place setting
        of ``Time`` objects (see ``Get and set values`` in the ``Time``
        documentation).

        The API signature matches the ``np.insert`` API, but is more limited.
        The specification of insert index ``obj`` must be a single integer,
        and the ``axis`` must be ``0`` for simple row insertion before the
        index.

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
        out : `~astropy.time.Time` subclass
            New time object with inserted value(s)

        

## TimeBase.insert#try {lead}
Validate inputs: obj arg is integer, axis=0, self is not a scalar, and
input index is in bounds.

## TimeBase.insert#if:idx0 < 0 {lead}
Turn negative index into positive

## TimeBase.insert#if:not isinstance(values, self.__class__) {lead}
For non-Time object, use numpy to help figure out the length.  (Note annoying
case of a string input that has a length which is not the length we want).

## TimeBase.insert#assign:out {lead}
Finally make the new object with the correct length and set values for the
three sections, before insert, the insert, and after the insert.

## TimeBase.insert#assign:out[idx0 : idx0 + n_values] {lead}
This uses the Time setting machinery to coerce and validate as necessary.

## TimeBase.__setitem__#del:self.cache {lead}
Any use of setitem results in immediate cache invalidation

## TimeBase.__setitem__#for:attr in ("_delta_tdb_tt", "_delta_ut1_utc") {lead}
Setting invalidates transform deltas

## TimeBase.__setitem__#if:self.scale is not None {lead}
Finally directly set the jd1/2 values.  Locations are known to match.

## TimeBase.isclose {doc}
Returns a boolean or boolean array where two Time objects are
        element-wise equal within a time tolerance.

        This evaluates the expression below::

          abs(self - other) <= atol

        Parameters
        ----------
        other : `~astropy.time.Time`
            Time object for comparison.
        atol : `~astropy.units.Quantity` or `~astropy.time.TimeDelta`
            Absolute tolerance for equality with units of time (e.g. ``u.s`` or
            ``u.day``). Default is two bits in the 128-bit JD time representation,
            equivalent to about 40 picosecs.
        

## TimeBase.isclose#if:atol is None/assign:atol {lead}
Note: use 2 bits instead of 1 bit based on experience in precision
tests, since taking the difference with a UTC time means one has
to do a scale change.

## TimeBase.isclose#try/assign:dt~1 {lead}
Separate these out so user sees where the problem is

## TimeBase.copy {doc}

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
        

## TimeBase.replicate {doc}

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
        

## TimeBase._apply {doc}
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
        

## TimeBase._apply#assign:tm {lead}
Get a new instance of our class and set its attributes directly.

## TimeBase._apply#for:attr in ("_delta_ut1_utc", "_delta_tdb_tt", "location") {lead}
Optional ndarray attributes.

## TimeBase._apply#for:attr in ("_delta_ut1_utc", "_delta_tdb_tt", "location")/if:apply_method/if:getattr(val, "shape", ()) {lead}
Apply the method to any value arrays (though skip if there is
only an array scalar and the method would return a view,
since in that case nothing would change).

## TimeBase._apply#for:attr in ("_delta_ut1_utc", "_delta_tdb_tt", "location")/if:apply_method/if:getattr(val, "shape", ())/elif:method == "copy" or method == "flatten"/assign:val {lead}
flatten should copy also for a single element array, but
we cannot use it directly for array scalars, since it
always returns a one-dimensional array. So, just copy.

## TimeBase._apply#if:"info" in self.__dict__ {lead}
Copy other 'info' attr only if it has actually been defined and the
time object is not a scalar (issue #10688).
See PR #3898 for further explanation and justification, along
with Quantity.__array_finalize__

## TimeBase._apply#if:new_format not in tm.FORMATS {lead}
Make the new internal _time object corresponding to the format
in the copy.  If the format is unchanged this process is lightweight
and does not create any new arrays.

## TimeBase.__copy__ {doc}

        Overrides the default behavior of the `copy.copy` function in
        the python stdlib to behave like `Time.copy`. Does *not* make a
        copy of the JD arrays - only copies by reference.
        

## TimeBase.__deepcopy__ {doc}

        Overrides the default behavior of the `copy.deepcopy` function
        in the python stdlib to behave like `Time.copy`. Does make a
        copy of the JD arrays.
        

## TimeBase._advanced_index {doc}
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
        

## TimeBase.argmin {doc}
Return indices of the minimum values along the given axis.

        This is similar to :meth:`~numpy.ndarray.argmin`, but adapted to ensure
        that the full precision given by the two doubles ``jd1`` and ``jd2``
        is used.  See :func:`~numpy.argmin` for detailed documentation.
        

## TimeBase.argmin#assign:jd1, jd2 {lead}
First get the minimum at normal precision.

## TimeBase.argmin#assign:dt {lead}
Approx is very close to the true minimum, and by subtracting it at
full precision, all numbers near 0 can be represented correctly,
so we can be sure we get the true minimum.
The below is effectively what would be done for
dt = (self - self.__class__(approx, format='jd')).jd
which translates to:
approx_jd1, approx_jd2 = day_frac(approx, 0.)
dt = (self.jd1 - approx_jd1) + (self.jd2 - approx_jd2)

## TimeBase.argmax {doc}
Return indices of the maximum values along the given axis.

        This is similar to :meth:`~numpy.ndarray.argmax`, but adapted to ensure
        that the full precision given by the two doubles ``jd1`` and ``jd2``
        is used.  See :func:`~numpy.argmax` for detailed documentation.
        

## TimeBase.argmax#assign:jd1, jd2 {lead}
For procedure, see comment on argmin.

## TimeBase.argsort {doc}
Returns the indices that would sort the time array.

        This is similar to :meth:`~numpy.ndarray.argsort`, but adapted to ensure
        that the full precision given by the two doubles ``jd1`` and ``jd2``
        is used, and that corresponding attributes are copied.  Internally,
        it uses :func:`~numpy.lexsort`, and hence no sort method can be chosen.
        

## TimeBase.argsort#assign:jd1, jd2 {lead}
For procedure, see comment on argmin.

## TimeBase.min {doc}
Minimum along a given axis.

        This is similar to :meth:`~numpy.ndarray.min`, but adapted to ensure
        that the full precision given by the two doubles ``jd1`` and ``jd2``
        is used, and that corresponding attributes are copied.

        Note that the ``out`` argument is present only for compatibility with
        ``np.min``; since `Time` instances are immutable, it is not possible
        to have an actual ``out`` to store the result in.
        

## TimeBase.max {doc}
Maximum along a given axis.

        This is similar to :meth:`~numpy.ndarray.max`, but adapted to ensure
        that the full precision given by the two doubles ``jd1`` and ``jd2``
        is used, and that corresponding attributes are copied.

        Note that the ``out`` argument is present only for compatibility with
        ``np.max``; since `Time` instances are immutable, it is not possible
        to have an actual ``out`` to store the result in.
        

## TimeBase.ptp {doc}
Peak to peak (maximum - minimum) along a given axis.

        This is similar to :meth:`~numpy.ndarray.ptp`, but adapted to ensure
        that the full precision given by the two doubles ``jd1`` and ``jd2``
        is used.

        Note that the ``out`` argument is present only for compatibility with
        `~numpy.ptp`; since `Time` instances are immutable, it is not possible
        to have an actual ``out`` to store the result in.
        

## TimeBase.sort {doc}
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
        

## TimeBase.mean {doc}
Mean along a given axis.

        This is similar to :meth:`~numpy.ndarray.mean`, but adapted to ensure
        that the full precision given by the two doubles ``jd1`` and ``jd2`` is
        used, and that corresponding attributes are copied.

        Note that the ``out`` argument is present only for compatibility with
        ``np.mean``; since `Time` instances are immutable, it is not possible
        to have an actual ``out`` to store the result in.

        Similarly, the ``dtype`` argument is also present for compatibility
        only; it has no meaning for `Time`.

        Parameters
        ----------
        axis : None or int or tuple of ints, optional
            Axis or axes along which the means are computed. The default is to
            compute the mean of the flattened array.
        dtype : None
            Only present for compatibility with :meth:`~numpy.ndarray.mean`,
            must be `None`.
        out : None
            Only present for compatibility with :meth:`~numpy.ndarray.mean`,
            must be `None`.
        keepdims : bool, optional
            If this is set to True, the axes which are reduced are left
            in the result as dimensions with size one. With this option,
            the result will broadcast correctly against the input array.
        where : array_like of bool, optional
            Elements to include in the mean. See `~numpy.ufunc.reduce` for
            details.

        Returns
        -------
        m : Time
            A new Time instance containing the mean values
        

## TimeBase.cache~1 {doc}

        Return the cache associated with this instance.
        

## TimeBase.__getattr__ {doc}

        Get dynamic attributes to output format or do timescale conversion.
        

## TimeBase.__getattr__#if:attr in self.SCALES and self.scale is not None/if:attr not in cache/if:attr == self.scale/else/if:tm.shape/assign:tm.writeable {lead}
Prevent future modification of cached array-like object

## TimeBase.__getattr__#if:attr in self.SCALES and self.scale is not None/elif:attr in TIME_SCALES {trail}
allowed ones done above (self.SCALES)

## TimeBase.__getattr__#if:attr in self.SCALES and self.scale is not None/else/return {lead}
Should raise AttributeError

## TimeBase._match_shape {doc}

        Ensure that `val` is matched to length of self.  If val has length 1
        then broadcast, otherwise cast to double and make sure shape matches.
        

## TimeBase._match_shape#assign:val/arg:val {trail}
be conservative and copy

## TimeBase._match_shape#if:val.size > 1 and val.shape != self.shape/try/assign:val {lead}
check the value can be broadcast to the shape of self.

## TimeBase._time_comparison {doc}
If other is of same class as self, compare difference in self.scale.
        Otherwise, return NotImplemented.
        

## TimeBase._time_comparison#if:other.__class__ is not self.__class__/try/except:Exception/return {lead}
Let other have a go.

## TimeBase._time_comparison#if:self.scale is not None and self.scale not in other.SCALES or other.scale is not None and other.scale not in self.SCALES/raise:TypeError {lead}
Other will also not be able to do it, so raise a TypeError
immediately, allowing us to explain why it doesn't work.

## TimeBase.__eq__ {doc}

        If other is an incompatible object for comparison, return `False`.
        Otherwise, return `True` if the time difference between self and
        other is zero.
        

## TimeBase.__ne__ {doc}

        If other is an incompatible object for comparison, return `True`.
        Otherwise, return `False` if the time difference between self and
        other is zero.
        

## Time.__init__#if:isinstance(val, Time)/if:precision is not None {lead}
Update _time formatting parameters if explicitly specified

## Time.__init__#if:self.location is not None and ( self.location.size > 1 and self.location.shape != self.shape )/try/assign:self.location {lead}
check the location can be broadcast to self's shape.

## Time._make_value_equivalent {doc}
Coerce setitem value into an equivalent Time object.

## Time._make_value_equivalent#if:self.location is not None and self.location.shape {lead}
If there is a vector location then broadcast to the Time shape
and then select with ``item``

## Time._make_value_equivalent#if:isinstance(value, Time)/if:self_location is None and value.location is None {lead}
Make sure locations are compatible.  Location can be either None or
a Location object.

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
        nowtime : :class:`~astropy.time.Time`
            A new `Time` object (or a subclass of `Time` if this is called from
            such a subclass) at the current time.
        

## Time.now#assign:dtnow {lead}
call `utcnow` immediately to be sure it's ASAP

## Time.strftime {doc}

        Convert Time to a string or a numpy.array of strings according to a
        format specification.
        See `time.strftime` documentation for format specification.

        Parameters
        ----------
        format_spec : str
            Format definition of return string.

        Returns
        -------
        formatted : str or numpy.array
            String or numpy.array of strings formatted according to the given
            format string.

        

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
            Also, the time conversion to BJD will then include the relativistic correction as well.
        

## Time.light_travel_time#if:not skycoord.is_transformable_to(ICRS()) {lead}
ensure sky location is ICRS compatible

## Time.light_travel_time#try {lead}
get location of observatory in ITRS coordinates at this Time

## Time.light_travel_time#with:solar_system_ephemeris.set(ephemeris)/if:kind.lower() == "heliocentric"/assign:cpos {lead}
convert to heliocentric coordinates, aligned with ICRS

## Time.light_travel_time#with:solar_system_ephemeris.set(ephemeris)/if:kind.lower() == "heliocentric"/else/assign:gcrs_coo {lead}
first we need to convert to GCRS coordinates with the correct
obstime, since ICRS coordinates have no frame time

## Time.light_travel_time#with:solar_system_ephemeris.set(ephemeris)/if:kind.lower() == "heliocentric"/else/assign:cpos {lead}
convert to barycentric (BCRS) coordinates, aligned with ICRS

## Time.light_travel_time#assign:spos~1 {lead}
get unit ICRS vector to star

## Time.light_travel_time#assign:cpos {lead}
Move X,Y,Z to last dimension, to enable possible broadcasting below.

## Time.light_travel_time#assign:tcor_val {lead}
calculate light travel time correction

## Time.earth_rotation_angle {doc}
Calculate local Earth rotation angle.

        Parameters
        ----------
        longitude : `~astropy.units.Quantity`, `~astropy.coordinates.EarthLocation`, str, or None; optional
            The longitude on the Earth at which to compute the Earth rotation
            angle (taken from a location as needed).  If `None` (default), taken
            from the ``location`` attribute of the Time instance. If the special
            string 'tio', the result will be relative to the Terrestrial
            Intermediate Origin (TIO) (i.e., the output of `~erfa.era00`).

        Returns
        -------
        `~astropy.coordinates.Longitude`
            Local Earth rotation angle with units of hourangle.

        See Also
        --------
        astropy.time.Time.sidereal_time

        References
        ----------
        IAU 2006 NFA Glossary
        (currently located at: https://syrte.obspm.fr/iauWGnfa/NFA_Glossary.html)

        Notes
        -----
        The difference between apparent sidereal time and Earth rotation angle
        is the equation of the origins, which is the angle between the Celestial
        Intermediate Origin (CIO) and the equinox. Applying apparent sidereal
        time to the hour angle yields the true apparent Right Ascension with
        respect to the equinox, while applying the Earth rotation angle yields
        the intermediate (CIRS) Right Ascension with respect to the CIO.

        The result includes the TIO locator (s'), which positions the Terrestrial
        Intermediate Origin on the equator of the Celestial Intermediate Pole (CIP)
        and is rigorously corrected for polar motion.
        (except when ``longitude='tio'``).

        

## Time.sidereal_time {doc}
Calculate sidereal time.

        Parameters
        ----------
        kind : str
            ``'mean'`` or ``'apparent'``, i.e., accounting for precession
            only, or also for nutation.
        longitude : `~astropy.units.Quantity`, `~astropy.coordinates.EarthLocation`, str, or None; optional
            The longitude on the Earth at which to compute the Earth rotation
            angle (taken from a location as needed).  If `None` (default), taken
            from the ``location`` attribute of the Time instance. If the special
            string  'greenwich' or 'tio', the result will be relative to longitude
            0 for models before 2000, and relative to the Terrestrial Intermediate
            Origin (TIO) for later ones (i.e., the output of the relevant ERFA
            function that calculates greenwich sidereal time).
        model : str or None; optional
            Precession (and nutation) model to use.  The available ones are:
            - {0}: {1}
            - {2}: {3}
            If `None` (default), the last (most recent) one from the appropriate
            list above is used.

        Returns
        -------
        `~astropy.coordinates.Longitude`
            Local sidereal time, with units of hourangle.

        See Also
        --------
        astropy.time.Time.earth_rotation_angle

        References
        ----------
        IAU 2006 NFA Glossary
        (currently located at: https://syrte.obspm.fr/iauWGnfa/NFA_Glossary.html)

        Notes
        -----
        The difference between apparent sidereal time and Earth rotation angle
        is the equation of the origins, which is the angle between the Celestial
        Intermediate Origin (CIO) and the equinox. Applying apparent sidereal
        time to the hour angle yields the true apparent Right Ascension with
        respect to the equinox, while applying the Earth rotation angle yields
        the intermediate (CIRS) Right Ascension with respect to the CIO.

        For the IAU precession models from 2000 onwards, the result includes the
        TIO locator (s'), which positions the Terrestrial Intermediate Origin on
        the equator of the Celestial Intermediate Pole (CIP) and is rigorously
        corrected for polar motion (except when ``longitude='tio'`` or ``'greenwich'``).

        

## Time.sidereal_time {lead}
(docstring is formatted below)

## Time._sid_time_or_earth_rot_ang {doc}
Calculate a local sidereal time or Earth rotation angle.

        Parameters
        ----------
        longitude : `~astropy.units.Quantity`, `~astropy.coordinates.EarthLocation`, str, or None; optional
            The longitude on the Earth at which to compute the Earth rotation
            angle (taken from a location as needed).  If `None` (default), taken
            from the ``location`` attribute of the Time instance.
        function : callable
            The ERFA function to use.
        scales : tuple of str
            The time scales that the function requires on input.
        include_tio : bool, optional
            Whether to includes the TIO locator corrected for polar motion.
            Should be `False` for pre-2000 IAU models.  Default: `True`.

        Returns
        -------
        `~astropy.coordinates.Longitude`
            Local sidereal time or Earth rotation angle, with units of hourangle.

        

## Time._sid_time_or_earth_rot_ang#if:longitude is None/else/assign:longitude {lead}
Sanity check on input; default unit is degree.

## Time._sid_time_or_earth_rot_ang#if:include_tio/assign:sp {lead}
TODO: this duplicates part of coordinates.erfa_astrom.ErfaAstrom.apio;
maybe posisble to factor out to one or the other.

## Time._sid_time_or_earth_rot_ang#if:include_tio/assign:r {lead}
Form the rotation matrix, CIRS to apparent [HA,Dec].

## Time._sid_time_or_earth_rot_ang#if:include_tio/assign:angle {lead}
Solve for angle.

## Time._call_erfa#assign:erfa_parameters {lead}
TODO: allow erfa functions to be used on Time with __array_ufunc__.

## Time._get_delta_ut1_utc {lead}
Property for ERFA DUT arg = UT1 - UTC

## Time._get_delta_ut1_utc {doc}

        Get ERFA DUT arg = UT1 - UTC.  This getter takes optional jd1 and
        jd2 args because it gets called that way when converting time scales.
        If delta_ut1_utc is not yet set, this will interpolate them from the
        the IERS table.
        

## Time._get_delta_ut1_utc#if:not hasattr(self, "_delta_ut1_utc") {lead}
Sec. 4.3.1: the arg DUT is the quantity delta_UT1 = UT1 - UTC in
seconds. It is obtained from tables published by the IERS.

## Time._get_delta_ut1_utc#if:not hasattr(self, "_delta_ut1_utc")/if:jd1 is None {lead}
jd1, jd2 are normally set (see above), except if delta_ut1_utc
is access directly; ensure we behave as expected for that case

## Time._get_delta_ut1_utc#if:not hasattr(self, "_delta_ut1_utc")/assign:delta {lead}
interpolate UT1-UTC in IERS table

## Time._get_delta_ut1_utc#if:not hasattr(self, "_delta_ut1_utc")/if:scale == "ut1" {lead}
if we interpolated using UT1 jds, we may be off by one
second near leap seconds (and very slightly off elsewhere)

## Time._get_delta_ut1_utc#if:not hasattr(self, "_delta_ut1_utc")/if:scale == "ut1"/assign:jd1_utc, jd2_utc {lead}
calculate UTC using the offset we got; the ERFA routine
is tolerant of leap seconds, so will do this right

## Time._get_delta_ut1_utc#if:not hasattr(self, "_delta_ut1_utc")/if:scale == "ut1"/assign:delta {lead}
calculate a better estimate using the nearly correct UTC

## Time._set_delta_ut1_utc#if:hasattr(val, "to") {trail}
Matches Quantity but also TimeDelta.

## Time.delta_ut1_utc {lead}
Note can't use @property because _get_delta_tdb_tt is explicitly
called with the optional jd1 and jd2 args.

## Time._get_delta_tdb_tt {lead}
Property for ERFA DTR arg = TDB - TT

## Time._get_delta_tdb_tt#if:not hasattr(self, "_delta_tdb_tt")/if:jd1 is None or jd2 is None {lead}
If jd1 and jd2 are not provided (which is the case for property
attribute access) then require that the time scale is TT or TDB.
Otherwise the computations here are not correct.

## Time._get_delta_tdb_tt#if:not hasattr(self, "_delta_tdb_tt")/assign:njd1, njd2~1 {lead}
First go from the current input time (which is either
TDB or TT) to an approximate UT1.  Since TT and TDB are
pretty close (few msec?), assume TT.  Similarly, since the
UT1 terms are very small, use UTC instead of UT1.

## Time._get_delta_tdb_tt#if:not hasattr(self, "_delta_tdb_tt")/assign:ut {lead}
subtract 0.5, so UT is fraction of the day from midnight

## Time._delta_tdb_tt {lead}
Assume geocentric.

## Time._get_delta_tdb_tt#if:not hasattr(self, "_delta_tdb_tt")/if:self.location is None/else/assign:lon {lead}
Geodetic params needed for d_tdb_tt()

## Time._set_delta_tdb_tt#if:hasattr(val, "to") {trail}
Matches Quantity but also TimeDelta.

## Time.delta_tdb_tt {lead}
Note can't use @property because _get_delta_tdb_tt is explicitly
called with the optional jd1 and jd2 args.

## Time.__sub__#assign:other_is_delta {lead}
T      - Tdelta = T
T      - T      = Tdelta

## Time.__sub__#if:other_is_delta~1 {trail}
T - Tdelta

## Time.__sub__#if:other_is_delta~1/if:not isinstance(other, TimeDelta) {lead}
Check other is really a TimeDelta or something that can initialize.

## Time.__sub__#if:other_is_delta~1/assign:out {lead}
we need a constant scale to calculate, which is guaranteed for
TimeDelta, but not for Time (which can be UTC)

## Time.__sub__#if:other_is_delta~1/for:attr in ("_delta_ut1_utc", "_delta_tdb_tt") {lead}
remove attributes that are invalidated by changing time

## Time.__sub__#if:other_is_delta~1/else {trail}
T - T

## Time.__sub__#if:other_is_delta~1/else/if:other.scale not in self.SCALES {lead}
the scales should be compatible (e.g., cannot convert TDB to LOCAL)

## Time.__sub__#if:other_is_delta~1/else/assign:out {lead}
set up TimeDelta, subtraction to be done shortly

## Time.__sub__#if:other_is_delta~2/call:out._set_scale {lead}
Go back to left-side scale if needed

## Time.__add__#if:isinstance(other, Time) {lead}
T      + Tdelta = T
T      + T      = error

## Time.__add__#if:not isinstance(other, TimeDelta) {lead}
Check other is really a TimeDelta or something that can initialize.

## Time.__add__#assign:out {lead}
ideally, we calculate in the scale of the Time item, since that is
what we want the output in, but this may not be possible, since
TimeDelta cannot be converted arbitrarily

## Time.__add__#for:attr in ("_delta_ut1_utc", "_delta_tdb_tt") {lead}
remove attributes that are invalidated by changing time

## Time.__add__#call:out._set_scale {lead}
Go back to left-side scale if needed

## Time.__radd__ {lead}
Reverse addition is possible: <something-Tdelta-ish> + T
but there is no case of <something> - T, so no __rsub__.

## Time.__array_function__ {doc}

        Wrap numpy functions.

        Parameters
        ----------
        function : callable
            Numpy function to wrap
        types : iterable of classes
            Classes that provide an ``__array_function__`` override. Can
            in principle be used to interact with other classes. Below,
            mostly passed on to `~numpy.ndarray`, which can only interact
            with subclasses.
        args : tuple
            Positional arguments provided in the function call.
        kwargs : dict
            Keyword arguments provided in the function call.
        

## Time.to_datetime#assign:tm {lead}
TODO: this could likely go through to_value, as long as that
had an **kwargs part that was just passed on to _time.

## TimeDeltaMissingUnitWarning {doc}
Warning for missing unit or format in TimeDelta.

## TimeDelta.to_datetime {doc}

        Convert to ``datetime.timedelta`` object.
        

## TimeDelta._set_scale {doc}

        This is the key routine that actually does time scale conversions.
        This is not public and not connected to the read-only scale property.
        

## TimeDelta._set_scale#assign:scale_offset {lead}
For TimeDelta, there can only be a change in scale factor,
which is written as time2 - time1 = scale_offset * time1

## TimeDelta._add_sub {doc}
Perform common elements of addition / subtraction for two delta times.

## TimeDelta._add_sub#if:not isinstance(other, TimeDelta) {lead}
If not a TimeDelta then see if it can be turned into a TimeDelta.

## TimeDelta._add_sub#if:self.scale is not None and self.scale not in other.SCALES or other.scale is not None and other.scale not in self.SCALES {lead}
the scales should be compatible (e.g., cannot convert TDB to TAI)

## TimeDelta._add_sub#if:self.scale is not None or other.scale is None {lead}
adjust the scale of other if the scale of self is set (or no scales)

## TimeDelta.__add__#if:isinstance(other, Time) {lead}
If other is a Time then use Time.__add__ to do the calculation.

## TimeDelta.__sub__#if:isinstance(other, Time) {lead}
TimeDelta - Time is an error

## TimeDelta.__neg__ {doc}
Negation of a `TimeDelta` object.

## TimeDelta.__abs__ {doc}
Absolute value of a `TimeDelta` object.

## TimeDelta.__mul__ {doc}
Multiplication of `TimeDelta` objects by numbers/arrays.

## TimeDelta.__mul__#if:isinstance(other, Time) {lead}
Check needed since otherwise the self.jd1 * other multiplication
would enter here again (via __rmul__)

## TimeDelta.__mul__#try {lead}
If other is something consistent with a dimensionless quantity
(could just be a float or an array), then we can just multiple in.

## TimeDelta.__mul__#try/except:Exception/try {lead}
If not consistent with a dimensionless quantity, try downgrading
self to a quantity and see if things work.

## TimeDelta.__mul__#try/except:Exception/try/except:Exception/return {lead}
The various ways we could multiply all failed;
returning NotImplemented to give other a final chance.

## TimeDelta.__rmul__ {doc}
Multiplication of numbers/arrays with `TimeDelta` objects.

## TimeDelta.__truediv__ {doc}
Division of `TimeDelta` objects by numbers/arrays.

## TimeDelta.__truediv__#if:(isinstance(other, u.UnitBase) and other == u.dimensionless_unscaled) or ( isinstance(other, str) and other == "" ) {lead}
Cannot do __mul__(1./other) as that looses precision

## TimeDelta.__truediv__#try {lead}
If other is something consistent with a dimensionless quantity
(could just be a float or an array), then we can just divide in.

## TimeDelta.__truediv__#try/except:Exception/try {lead}
If not consistent with a dimensionless quantity, try downgrading
self to a quantity and see if things work.

## TimeDelta.__truediv__#try/except:Exception/try/except:Exception/return {lead}
The various ways we could divide all failed;
returning NotImplemented to give other a final chance.

## TimeDelta.__rtruediv__ {doc}
Division by `TimeDelta` objects of numbers/arrays.

## TimeDelta.__rtruediv__#return {lead}
Here, we do not have to worry about returning NotImplemented,
since other has already had a chance to look at us.

## TimeDelta.to {doc}

        Convert to a quantity in the specified unit.

        Parameters
        ----------
        unit : unit-like
            The unit to convert to.
        equivalencies : list of tuple
            A list of equivalence pairs to try if the units are not directly
            convertible (see :ref:`astropy:unit_equivalencies`). If `None`, no
            equivalencies will be applied at all, not even any set globallyq
            or within a context.

        Returns
        -------
        quantity : `~astropy.units.Quantity`
            The quantity in the units specified.

        See Also
        --------
        to_value : get the numerical value in a given unit.
        

## TimeDelta.to_value {doc}
Get time delta values expressed in specified output format or unit.

        This method is flexible and handles both conversion to a specified
        ``TimeDelta`` format / sub-format AND conversion to a specified unit.
        If positional argument(s) are provided then the first one is checked
        to see if it is a valid ``TimeDelta`` format, and next it is checked
        to see if it is a valid unit or unit string.

        To convert to a ``TimeDelta`` format and optional sub-format the options
        are::

          tm = TimeDelta(1.0 * u.s)
          tm.to_value('jd')  # equivalent of tm.jd
          tm.to_value('jd', 'decimal')  # convert to 'jd' as a Decimal object
          tm.to_value('jd', subfmt='decimal')
          tm.to_value(format='jd', subfmt='decimal')

        To convert to a unit with optional equivalencies, the options are::

          tm.to_value('hr')  # convert to u.hr (hours)
          tm.to_value('hr', [])  # specify equivalencies as a positional arg
          tm.to_value('hr', equivalencies=[])
          tm.to_value(unit='hr', equivalencies=[])

        The built-in `~astropy.time.TimeDelta` options for ``format`` are:
        {'jd', 'sec', 'datetime'}.

        For the two numerical formats 'jd' and 'sec', the available ``subfmt``
        options are: {'float', 'long', 'decimal', 'str', 'bytes'}. Here, 'long'
        uses ``numpy.longdouble`` for somewhat enhanced precision (with the
        enhancement depending on platform), and 'decimal' instances of
        :class:`decimal.Decimal` for full precision.  For the 'str' and 'bytes'
        sub-formats, the number of digits is also chosen such that time values
        are represented accurately.  Default: as set by ``out_subfmt`` (which by
        default picks the first available for a given format, i.e., 'float').

        Parameters
        ----------
        format : str, optional
            The format in which one wants the `~astropy.time.TimeDelta` values.
            Default: the current format.
        subfmt : str, optional
            Possible sub-format in which the values should be given. Default: as
            set by ``out_subfmt`` (which by default picks the first available
            for a given format, i.e., 'float' or 'date_hms').
        unit : `~astropy.units.UnitBase` instance or str, optional
            The unit in which the value should be given.
        equivalencies : list of tuple
            A list of equivalence pairs to try if the units are not directly
            convertible (see :ref:`astropy:unit_equivalencies`). If `None`, no
            equivalencies will be applied at all, not even any set globally or
            within a context.

        Returns
        -------
        value : ndarray or scalar
            The value in the format or units specified.

        See Also
        --------
        to : Convert to a `~astropy.units.Quantity` instance in a given unit.
        value : The time value in the current format.

        

## TimeDelta.to_value#if:"format" in kwargs or ( args != () and (args[0] is None or args[0] in self.FORMATS) ) {lead}
TODO: maybe allow 'subfmt' also for units, keeping full precision
(effectively, by doing the reverse of quantity_day_frac)?
This way, only equivalencies could lead to possible precision loss.

## TimeDelta.to_value#if:"format" in kwargs or ( args != () and (args[0] is None or args[0] in self.FORMATS) )/return {lead}
Super-class will error with duplicate arguments, etc.

## TimeDelta.to_value#if:args {lead}
With positional arguments, we try parsing the first one as a unit,
so that on failure we can give a more informative exception.

## TimeDelta._make_value_equivalent {doc}
Coerce setitem value into an equivalent TimeDelta object.

## TimeDelta.isclose {doc}
Returns a boolean or boolean array where two TimeDelta objects are
        element-wise equal within a time tolerance.

        This effectively evaluates the expression below::

          abs(self - other) <= atol + rtol * abs(other)

        Parameters
        ----------
        other : `~astropy.units.Quantity` or `~astropy.time.TimeDelta`
            Quantity or TimeDelta object for comparison.
        atol : `~astropy.units.Quantity` or `~astropy.time.TimeDelta`
            Absolute tolerance for equality with units of time (e.g. ``u.s`` or
            ``u.day``). Default is one bit in the 128-bit JD time representation,
            equivalent to about 20 picosecs.
        rtol : float
            Relative tolerance for equality
        

## _make_array {doc}

    Take ``val`` and convert/reshape to an array.  If ``copy`` is `True`
    then copy input values.

    Returns
    -------
    val : ndarray
        Array version of ``val``.
    

## _make_array#if:val.dtype.kind == "f" and val.dtype.itemsize >= np.dtype(np.float64).itemsize {lead}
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

## _check_leapsec#if:_LEAP_SECONDS_CHECK != _LeapSecondsCheck.DONE/with:_LEAP_SECONDS_LOCK/if:_LEAP_SECONDS_CHECK == _LeapSecondsCheck.NOT_STARTED {lead}
There are three ways we can get here:
1. First call (NOT_STARTED).
2. Re-entrant call (RUNNING). We skip the initialisation
   and don't worry about leap second errors.
3. Another thread which raced with the first call
   (RUNNING). The first thread has relinquished the
   lock to us, so initialization is complete.

## update_leap_seconds {doc}
If the current ERFA leap second table is out of date, try to update it.

    Uses `astropy.utils.iers.LeapSeconds.auto_open` to try to find an
    up-to-date table.  See that routine for the definition of "out of date".

    In order to make it safe to call this any time, all exceptions are turned
    into warnings,

    Parameters
    ----------
    files : list of path-like, optional
        List of files/URLs to attempt to open.  By default, uses defined by
        `astropy.utils.iers.LeapSeconds.auto_open`, which includes the table
        used by ERFA itself, so if that is up to date, nothing will happen.

    Returns
    -------
    n_update : int
        Number of items updated.

    
