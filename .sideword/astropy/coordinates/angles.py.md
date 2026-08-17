---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

This module contains the fundamental classes used for representing
coordinates in astropy.


## hms_tuple {lead}
these are used by the `hms` and `dms` attributes

## Angle.__new__#if:not isinstance(angle, u.Quantity)/if:isinstance(angle, tuple)/elif:isinstance(angle, str)/if:angle_unit is not unit/assign:angle {lead}
Possible conversion to `unit` will be done below.

## Angle._tuple_to_float {doc}

        Converts an angle represented as a 3-tuple or 2-tuple into a floating
        point number in the given unit.
        

## Angle._tuple_to_float#if:unit == u.hourangle {lead}
TODO: Numpy array of tuples?

## Angle.hour {doc}

        The angle's value in hours (read-only property).
        

## Angle.hms {doc}
The angle's value in hours, as a named tuple with ``(h, m, s)`` members.

## Angle.dms {doc}
The angle's value in degrees, as a ``(d, m, s)`` named tuple.

## Angle.signed_dms {doc}
The angle's value in degrees, as a ``(sign, d, m, s)`` named tuple.

        The ``d``, ``m``, ``s`` are thus always positive, and the sign of
        the angle is given by ``sign``.

        This is primarily intended for use with `dms` to generate string
        representations of coordinates that are correct for negative angles.
        

## Angle.to_string {doc}
A string representation of the angle.

        Parameters
        ----------
        unit : `~astropy.units.UnitBase`, optional
            Specifies the unit.  Must be an angular unit.  If not
            provided, the unit used to initialize the angle will be
            used.

        decimal : bool, optional
            If `False`, the returned string will be in sexagesimal form
            if possible (for units of degrees or hourangle).  If `True`,
            a decimal representation will be used. In that case, no unit
            will be appended if ``format`` is not explicitly given.

        sep : str, optional
            The separator between numbers in a sexagesimal
            representation.  E.g., if it is ':', the result is
            ``'12:41:11.1241'``. Also accepts 2 or 3 separators. E.g.,
            ``sep='hms'`` would give the result ``'12h41m11.1241s'``, or
            sep='-:' would yield ``'11-21:17.124'``.  Alternatively, the
            special string 'fromunit' means 'dms' if the unit is
            degrees, or 'hms' if the unit is hours.

        precision : int, optional
            The level of decimal precision.  If ``decimal`` is `True`,
            this is the raw precision, otherwise it gives the
            precision of the last place of the sexagesimal
            representation (seconds).  If `None`, or not provided, the
            number of decimal places is determined by the value, and
            will be between 0-8 decimal places as required.

        alwayssign : bool, optional
            If `True`, include the sign no matter what.  If `False`,
            only include the sign if it is negative.

        pad : bool, optional
            If `True`, include leading zeros when needed to ensure a
            fixed number of characters for sexagesimal representation.

        fields : int, optional
            Specifies the number of fields to display when outputting
            sexagesimal notation.  For example:

                - fields == 1: ``'5d'``
                - fields == 2: ``'5d45m'``
                - fields == 3: ``'5d45m32.5s'``

            By default, all fields are displayed.

        format : str, optional
            The format of the result.  If not provided, an unadorned
            string is returned.  Supported values are:

            - 'latex': Return a LaTeX-formatted string

            - 'latex_inline': Return a LaTeX-formatted string which is the
              same as with ``format='latex'`` for |Angle| instances

            - 'unicode': Return a string containing non-ASCII unicode
              characters, such as the degree symbol

        Returns
        -------
        strrepr : str or array
            A string representation of the angle. If the angle is an array, this
            will be an array with a unicode dtype.

        

## Angle.to_string#assign:separators["latex_inline"] {lead}
'latex_inline' provides no functionality beyond what 'latex' offers,
but it should be implemented to avoid ValueErrors in user code.

## Angle.to_string#assign:separators[None] {lead}
Default separators are as for generic.

## Angle.to_string#if:not decimal and (unit_is_deg := unit == u.degree or unit == u.hourangle) {lead}
Create an iterator so we can format each element of what
might be an array.

## Angle.to_string#if:not decimal and (unit_is_deg := unit == u.degree or unit == u.hourangle)/if:sep == "fromunit" {lead}
Sexagesimal.

## Angle.to_string#if:not decimal and (unit_is_deg := unit == u.degree or unit == u.hourangle)/else/if:not (decimal and format is None) {lead}
Don't add unit by default for decimal.
TODO: could we use Quantity.to_string() here?

## Angle.to_string#if:not decimal and (unit_is_deg := unit == u.degree or unit == u.hourangle)/else/if:not (decimal and format is None)/if:format == "latex" or format == "latex_inline"/if:"^" in unit_string {lead}
Remove $ and add space in front if unit is not a superscript.

## Angle.to_string#if:not decimal and (unit_is_deg := unit == u.degree or unit == u.hourangle)/else/if:not (decimal and format is None)/if:format == "latex" or format == "latex_inline"/elif:len(unit_string) > 1/assign:unit_string {lead}
Length one for angular units can only happen for
superscript degree, arcmin, arcsec, hour, minute, second,
and those should not get an extra space.

## Angle.to_string.do_format#if:not np.isnan(val) {lead}
Check if value is not nan to avoid ValueErrors when turning it into
a hexagesimal string.

## Angle._wrap_at {doc}

        Implementation that assumes ``angle`` is already validated
        and that wrapping is inplace.
        

## Angle._wrap_at#assign:a360 {lead}
Convert the wrap angle and 360 degrees to the native unit of
this Angle, then do all the math on raw Numpy arrays rather
than Quantity objects for speed.

## Angle._wrap_at#with:np.errstate(invalid="ignore") {lead}
Do the wrapping, but only if any angles need to be wrapped

Catch any invalid warnings from the floor division.

## Angle._wrap_at#if:np.any(valid)/assign:self_angle[self_angle >= wrap_angle] {lead}
Rounding errors can cause problems.

## Angle.wrap_at#assign:wrap_angle/arg:wrap_angle {trail}
Convert to an Angle

## _no_angle_subclass {doc}
Return any Angle subclass objects as an Angle objects.

    This is used to ensure that Latitude and Longitude change to Angle
    objects when they are used in calculations (such as lon/2.)
    

## Latitude {doc}

    Latitude-like angle(s) which must be in the range -90 to +90 deg.

    A Latitude object is distinguished from a pure
    :class:`~astropy.coordinates.Angle` by virtue of being constrained
    so that::

      -90.0 * u.deg <= angle(s) <= +90.0 * u.deg

    Any attempt to set a value outside that range will result in a
    `ValueError`.

    The input angle(s) can be specified either as an array, list,
    scalar, tuple (see below), string,
    :class:`~astropy.units.Quantity` or another
    :class:`~astropy.coordinates.Angle`.

    The input parser is flexible and supports all of the input formats
    supported by :class:`~astropy.coordinates.Angle`.

    Parameters
    ----------
    angle : array, list, scalar, `~astropy.units.Quantity`, `~astropy.coordinates.Angle`
        The angle value(s). If a tuple, will be interpreted as ``(h, m, s)``
        or ``(d, m, s)`` depending on ``unit``. If a string, it will be
        interpreted following the rules described for
        :class:`~astropy.coordinates.Angle`.

        If ``angle`` is a sequence or array of strings, the resulting
        values will be in the given ``unit``, or if `None` is provided,
        the unit will be taken from the first given value.

    unit : unit-like, optional
        The unit of the value specified for the angle.  This may be
        any string that `~astropy.units.Unit` understands, but it is
        better to give an actual unit object.  Must be an angular
        unit.

    Raises
    ------
    `~astropy.units.UnitsError`
        If a unit is not provided or it is not an angular unit.
    `TypeError`
        If the angle parameter is an instance of :class:`~astropy.coordinates.Longitude`.
    

## Latitude.__new__#if:isinstance(angle, Longitude) {lead}
Forbid creating a Lat from a Long.

## Latitude._validate_angles {doc}
Check that angles are between -90 and 90 degrees.
        If not given, the check is done on the object itself.
        

## Latitude._validate_angles#if:angles is None {lead}
Convert the lower and upper bounds to the "native" unit of
this angle.  This limits multiplication to two values,
rather than the N values in `self.value`.  Also, the
comparison is performed on raw arrays, rather than Quantity
objects, for speed.

## Latitude._validate_angles#if:angles.unit is u.deg {lead}
For speed, compare using "is", which is not strictly guaranteed to hold,
but if it doesn't we'll just convert correctly in the 'else' clause.

## Latitude._validate_angles#assign:angles_view {lead}
Ensure ndim>=1 so that comparison is done using the angle dtype.
Otherwise, e.g., np.array(np.pi/2, 'f4') > np.pi/2 will yield True.
(This feels like a bug -- see https://github.com/numpy/numpy/issues/23247)
Note that we should avoid using `angles.dtype` directly since for
structured arrays like Distribution this will be `void`.

## Latitude.__setitem__#if:isinstance(value, Longitude) {lead}
Forbid assigning a Long to a Lat.

## Latitude.__setitem__#if:value is not np.ma.masked {lead}
first check bounds

## Latitude.__array_ufunc__ {lead}
Any calculation should drop to Angle

## Longitude {doc}

    Longitude-like angle(s) which are wrapped within a contiguous 360 degree range.

    A ``Longitude`` object is distinguished from a pure
    :class:`~astropy.coordinates.Angle` by virtue of a ``wrap_angle``
    property.  The ``wrap_angle`` specifies that all angle values
    represented by the object will be in the range::

      wrap_angle - 360 * u.deg <= angle(s) < wrap_angle

    The default ``wrap_angle`` is 360 deg.  Setting ``wrap_angle=180 *
    u.deg`` would instead result in values between -180 and +180 deg.
    Setting the ``wrap_angle`` attribute of an existing ``Longitude``
    object will result in re-wrapping the angle values in-place.

    The input angle(s) can be specified either as an array, list,
    scalar, tuple, string, :class:`~astropy.units.Quantity`
    or another :class:`~astropy.coordinates.Angle`.

    The input parser is flexible and supports all of the input formats
    supported by :class:`~astropy.coordinates.Angle`.

    Parameters
    ----------
    angle : tuple or angle-like
        The angle value(s). If a tuple, will be interpreted as ``(h, m s)`` or
        ``(d, m, s)`` depending on ``unit``. If a string, it will be interpreted
        following the rules described for :class:`~astropy.coordinates.Angle`.

        If ``angle`` is a sequence or array of strings, the resulting
        values will be in the given ``unit``, or if `None` is provided,
        the unit will be taken from the first given value.

    unit : unit-like ['angle'], optional
        The unit of the value specified for the angle.  This may be
        any string that `~astropy.units.Unit` understands, but it is
        better to give an actual unit object.  Must be an angular
        unit.

    wrap_angle : angle-like or None, optional
        Angle at which to wrap back to ``wrap_angle - 360 deg``.
        If ``None`` (default), it will be taken to be 360 deg unless ``angle``
        has a ``wrap_angle`` attribute already (i.e., is a ``Longitude``),
        in which case it will be taken from there.

    Raises
    ------
    `~astropy.units.UnitsError`
        If a unit is not provided or it is not an angular unit.
    `TypeError`
        If the angle parameter is an instance of :class:`~astropy.coordinates.Latitude`.
    

## Longitude.__new__#if:isinstance(angle, Latitude) {lead}
Forbid creating a Long from a Lat.

## Longitude.__new__#assign:self.wrap_angle {trail}
angle-like b/c property setter

## Longitude.__setitem__#if:isinstance(value, Latitude) {lead}
Forbid assigning a Lat to a Long.

## Longitude.__array_ufunc__ {lead}
Any calculation should drop to Angle
