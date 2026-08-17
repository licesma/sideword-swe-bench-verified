---
style: numpy
---

## <module> {lead~1}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {lead~2}
This module includes files automatically generated from ply (these end in
_lextab.py and _parsetab.py). To generate these files, remove them from this
folder, then build astropy and run the tests in-place:

  python setup.py build_ext --inplace
  pytest astropy/coordinates

You can then commit the changes to the re-generated _lextab.py and
_parsetab.py files.

## <module> {doc}

This module contains utility functions that are for internal use in
astropy.coordinates.angles. Mainly they are conversions from one format
of data to another.


## _AngleParser {doc}

    Parses the various angle formats including:

       * 01:02:30.43 degrees
       * 1 2 0 hours
       * 1°2′3″
       * 1d2m3s
       * -1h2m3s

    This class should not be used directly.  Use `parse_angle`
    instead.
    

## _AngleParser.__init__#if:'_parser' not in _AngleParser.__dict__ {lead}
TODO: in principle, the parser should be invalidated if we change unit
system (from CDS to FITS, say).  Might want to keep a link to the
unit_registry used, and regenerate the parser/lexer if it changes.
Alternatively, perhaps one should not worry at all and just pre-
generate the parser for each release (as done for unit formats).
For some discussion of this problem, see
https://github.com/astropy/astropy/issues/5350#issuecomment-248770151

## _AngleParser._get_simple_unit_names#for:unit in simple_units {lead}
We filter out degree and hourangle, since those are treated
separately.

## _AngleParser._make_parser#assign:tokens {lead}
List of token names.

## _AngleParser._make_parser.t_UFLOAT {lead}
NOTE THE ORDERING OF THESE RULES IS IMPORTANT!!
Regular expression rules for simple tokens

## _AngleParser._make_parser.t_UFLOAT#assign:t.value {lead}
The above includes Unicode "MINUS SIGN" \u2212.  It is
important to include the hyphen last, or the regex will
treat this as a range.

## _AngleParser._make_parser.t_SIGN#if:t.value == '+' {lead}
The above include Unicode "MINUS SIGN" \u2212.  It is
important to include the hyphen last, or the regex will
treat this as a range.

## _AngleParser._make_parser#assign:t_ignore {lead}
A string containing ignored characters (spaces)

## _AngleParser._make_parser.t_error {lead}
Error handling rule

## _AngleParser._make_parser#assign:lexer {lead}
Build the lexer

## _check_hour_range {doc}

    Checks that the given value is in the range (-24, 24).
    

## _check_minute_range {doc}

    Checks that the given value is in the range [0,60].  If the value
    is equal to 60, then a warning is raised.
    

## _check_minute_range#if:np.any(m == 60.)/elif:np.any(m < -60.) or np.any(m > 60.)/raise:IllegalMinuteError {lead}
"Error: minutes not in range [-60,60) ({0}).".format(min))

## _check_second_range {doc}

    Checks that the given value is in the range [0,60].  If the value
    is equal to 60, then a warning is raised.
    

## _check_second_range#if:np.any(sec == 60.)/elif:np.any(sec < -60.) or np.any(sec > 60.)/raise:IllegalSecondError {lead}
"Error: seconds not in range [-60,60) ({0}).".format(sec))

## check_hms_ranges {doc}

    Checks that the given hour, minute and second are all within
    reasonable range.
    

## parse_angle {doc}

    Parses an input string value into an angle value.

    Parameters
    ----------
    angle : str
        A string representing the angle.  May be in one of the following forms:

            * 01:02:30.43 degrees
            * 1 2 0 hours
            * 1°2′3″
            * 1d2m3s
            * -1h2m3s

    unit : `~astropy.units.UnitBase` instance, optional
        The unit used to interpret the string.  If ``unit`` is not
        provided, the unit must be explicitly represented in the
        string, either at the end or as number separators.

    debug : bool, optional
        If `True`, print debugging information from the parser.

    Returns
    -------
    value, unit : tuple
        ``value`` is the value as a floating point number or three-part
        tuple, and ``unit`` is a `Unit` instance which is either the
        unit passed in or the one explicitly mentioned in the input
        string.
    

## degrees_to_dms {doc}

    Convert a floating-point degree value into a ``(degree, arcminute,
    arcsecond)`` tuple.
    

## degrees_to_dms#assign:(df, d)/arg:np.abs(d)/arg:d {trail}
(degree fraction, degree)

## degrees_to_dms#assign:(mf, m)/arg:df * 60. {trail}
(minute fraction, minute)

## dms_to_degrees {doc}

    Convert degrees, arcminute, arcsecond to a float degrees value.
    

## dms_to_degrees#assign:sign {lead}
determine sign

## hms_to_hours {doc}

    Convert hour, minute, second to a float hour value.
    

## hms_to_hours#assign:sign {lead}
determine sign

## hms_to_degrees {doc}

    Convert hour, minute, second to a float degrees value.
    

## hms_to_radians {doc}

    Convert hour, minute, second to a float radians value.
    

## hms_to_dms {doc}

    Convert degrees, arcminutes, arcseconds to an ``(hour, minute, second)``
    tuple.
    

## hours_to_decimal {doc}

    Convert any parseable hour value into a float value.
    

## hours_to_radians {doc}

    Convert an angle in Hours to Radians.
    

## hours_to_hms {doc}

    Convert an floating-point hour value into an ``(hour, minute,
    second)`` tuple.
    

## hours_to_hms#assign:(hf, h)/arg:np.abs(h)/arg:h {trail}
(degree fraction, degree)

## hours_to_hms#assign:(mf, m)/arg:hf * 60.0 {trail}
(minute fraction, minute)

## radians_to_degrees {doc}

    Convert an angle in Radians to Degrees.
    

## radians_to_hours {doc}

    Convert an angle in Radians to Hours.
    

## radians_to_hms {doc}

    Convert an angle in Radians to an ``(hour, minute, second)`` tuple.
    

## radians_to_dms {doc}

    Convert an angle in Radians to an ``(degree, arcminute,
    arcsecond)`` tuple.
    

## sexagesimal_to_string {doc}

    Given an already separated tuple of sexagesimal values, returns
    a string.

    See `hours_to_string` and `degrees_to_string` for a higher-level
    interface to this functionality.
    

## sexagesimal_to_string#assign:sign {lead}
Check to see if values[0] is negative, using np.copysign to handle -0

## sexagesimal_to_string#assign:values {lead}
If the coordinates are negative, we need to take the absolute values.
We use np.abs because abs(-0) is -0
TODO: Is this true? (MHvK, 2018-02-01: not on my system)

## sexagesimal_to_string#if:not sep {trail}
empty string, False, or None, etc.

## sexagesimal_to_string#if:precision is None {lead}
Simplify the expression based on the requested precision.  For
example, if the seconds will round up to 60, we should convert
it to 0 and carry upwards.  If the field is hidden (by the
fields kwarg) we round up around the middle, 30.0.

## hours_to_string {doc}

    Takes a decimal hour value and returns a string formatted as hms with
    separator specified by the 'sep' parameter.

    ``h`` must be a scalar.
    

## degrees_to_string {doc}

    Takes a decimal hour value and returns a string formatted as dms with
    separator specified by the 'sep' parameter.

    ``d`` must be a scalar.
    

## angular_separation {doc}

    Angular separation between two points on a sphere.

    Parameters
    ----------
    lon1, lat1, lon2, lat2 : `Angle`, `~astropy.units.Quantity` or float
        Longitude and latitude of the two points. Quantities should be in
        angular units; floats in radians.

    Returns
    -------
    angular separation : `~astropy.units.Quantity` or float
        Type depends on input; `Quantity` in angular units, or float in
        radians.

    Notes
    -----
    The angular separation is calculated using the Vincenty formula [1]_,
    which is slightly more complex and computationally expensive than
    some alternatives, but is stable at at all distances, including the
    poles and antipodes.

    .. [1] https://en.wikipedia.org/wiki/Great-circle_distance
    

## position_angle {doc}

    Position Angle (East of North) between two points on a sphere.

    Parameters
    ----------
    lon1, lat1, lon2, lat2 : `Angle`, `~astropy.units.Quantity` or float
        Longitude and latitude of the two points. Quantities should be in
        angular units; floats in radians.

    Returns
    -------
    pa : `~astropy.coordinates.Angle`
        The (positive) position angle of the vector pointing from position 1 to
        position 2.  If any of the angles are arrays, this will contain an array
        following the appropriate `numpy` broadcasting rules.

    
