---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## TCTYP_RE_TYPE {lead~1}
The following is based on the FITS WCS Paper IV, "Representations of time
coordinates in FITS".
https://ui.adsabs.harvard.edu/abs/2015A%26A...574A..36R

## TCTYP_RE_TYPE {lead~2}
FITS WCS standard specified "4-3" form for non-linear coordinate types

## FITS_TIME_UNIT {lead}
FITS Time standard specified time units

## TIME_KEYWORDS {lead}
Global time reference coordinate keywords

## COLUMN_TIME_KEYWORDS {lead}
Column-specific time override keywords

## COLUMN_TIME_KEYWORD_REGEXP {lead}
Column-specific keywords regex

## is_time_column_keyword {doc}

    Check if the FITS header keyword is a time column-specific keyword.

    Parameters
    ----------
    keyword : str
        FITS keyword.
    

## GLOBAL_TIME_INFO {lead}
Set astropy time global information

## _verify_global_info {doc}

    Given the global time reference frame information, verify that
    each global time coordinate attribute will be given a valid value.

    Parameters
    ----------
    global_info : dict
        Global time reference frame information.
    

## _verify_global_info#assign:global_info['scale'] {lead}
Translate FITS deprecated scale into astropy scale, or else just convert
to lower case for further checks.

## _verify_global_info#if:global_info['scale'] not in Time.SCALES {lead}
Verify global time scale

## _verify_global_info#if:global_info['scale'] not in Time.SCALES/if:global_info['scale'] == 'gps' {lead}
'GPS' and 'LOCAL' are FITS recognized time scale values
but are not supported by astropy.

## _verify_global_info#if:global_info['scale'] not in Time.SCALES/if:global_info['scale'] == 'gps'/assign:global_info['scale'] {lead}
Assume that the values are in GPS format

## _verify_global_info#if:global_info['scale'] not in Time.SCALES/if:global_info['scale'] == 'local'/assign:global_info['scale'] {lead}
Default scale 'UTC'

## _verify_global_info#if:global_info['scale'] not in Time.SCALES/else/assign:global_info['format'] {lead}
Scale is already set

## _verify_global_info#assign:obs_geo {lead}
Check if geocentric global location is specified

## _verify_global_info#if:len(obs_geo) == 3 {lead}
Location full specification is (X, Y, Z)

## _verify_global_info#if:len(obs_geo) == 3/assign:global_info['location']/arg:*obs_geo {post}
Check if geodetic global location is specified (since geocentric failed)

## _verify_global_info#if:len(obs_geo) == 3/else/if:obs_geo {lead}
First warn the user if geocentric location is partially specified

## _verify_global_info#if:len(obs_geo) == 3/else/assign:obs_geo {lead}
Check geodetic location

## _verify_global_info#if:len(obs_geo) == 3/else/if:len(obs_geo) == 3/assign:global_info['location']/arg:*obs_geo {post}
Since both geocentric and geodetic locations are not specified,
location will be None.

## _verify_global_info#if:len(obs_geo) == 3/else/if:len(obs_geo) == 3/else/if:obs_geo {lead}
Warn the user if geodetic location is partially specified

## _verify_global_info#for:key, format_ in (('MJDREF', 'mjd'), ('JDREF', 'jd'), ('DATEREF', 'fits')) {lead}
Get global time reference
Keywords are listed in order of precedence, as stated by the standard

## _verify_global_info#for:key, format_ in (('MJDREF', 'mjd'), ('JDREF', 'jd'), ('DATEREF', 'fits'))/else/assign:global_info['ref_time'] {lead}
If none of the three keywords is present, MJDREF = 0.0 must be assumed

## _verify_column_info {doc}

    Given the column-specific time reference frame information, verify that
    each column-specific time coordinate attribute has a valid value.
    Return True if the coordinate column is time, or else return False.

    Parameters
    ----------
    global_info : dict
        Global time reference frame information.
    column_info : dict
        Column-specific time reference frame override information.
    

## _verify_column_info#if:scale is not None/if:TCTYP_RE_TYPE.match(scale[:5]) and TCTYP_RE_ALGO.match(scale[5:]) {lead}
Non-linear coordinate types have "4-3" form and are not time coordinates

## _verify_column_info#if:scale is not None/if:TCTYP_RE_TYPE.match(scale[:5]) and TCTYP_RE_ALGO.match(scale[5:])/elif:scale == 'TIME' {lead}
TCTYPn (scale) = 'TIME' indicates that the column scale is
controlled by the global scale.

## _verify_column_info#if:scale is not None/if:TCTYP_RE_TYPE.match(scale[:5]) and TCTYP_RE_ALGO.match(scale[5:])/else/return {lead}
Coordinate type is either an unrecognized local time scale
or a linear coordinate type

## _verify_column_info#if:scale is not None/elif:(unit is not None and unit in FITS_TIME_UNIT) or location is not None {lead}
If TCUNIn is a time unit or TRPOSn is specified, the column is a time
coordinate. This has to be tested since TCTYP (scale) is not specified.

## _verify_column_info#if:scale is not None/else {lead}
None of the conditions for time coordinate columns is satisfied

## _verify_column_info#if:location is not None {lead}
Check if column-specific reference position TRPOSn is specified

## _verify_column_info#if:location is not None/if:location == 'TOPOCENTER' {lead}
Observatory position (location) needs to be specified only
for 'TOPOCENTER'.

## _verify_column_info#if:location is not None/elif:global_info['TREFPOS'] == 'TOPOCENTER' {lead}
Warn user about ignoring global reference position when TRPOSn is
not specified

## _verify_column_info#assign:column_info['ref_time'] {lead}
Get reference time

## _get_info_if_time_column {doc}

    Check if a column without corresponding time column keywords in the
    FITS header represents time or not. If yes, return the time column
    information needed for its conversion to Time.
    This is only applicable to the special-case where a column has the
    name 'TIME' and a time unit.
    

## _get_info_if_time_column#if:col.info.name.upper() == 'TIME' and col.info.unit in FITS_TIME_UNIT {lead}
Column with TTYPEn = 'TIME' and lacking any TC*n or time
specific keywords will be controlled by the global keywords.

## _convert_global_time {doc}

    Convert the table metadata for time informational keywords
    to astropy Time.

    Parameters
    ----------
    table : `~astropy.table.Table`
        The table whose time metadata is to be converted.
    global_info : dict
        Global time reference frame information.
    

## _convert_global_time#for:key, value in global_info.items() {lead}
Read in Global Informational keywords as Time

## _convert_global_time#for:key, value in global_info.items()/if:key not in table.meta {lead}
FITS uses a subset of ISO-8601 for DATE-xxx

## _convert_time_key {doc}

    Convert a time metadata key to a Time object.

    Parameters
    ----------
    global_info : dict
        Global time reference frame information.
    key : str
        Time key.

    Returns
    -------
    astropy.time.Time

    Raises
    ------
    ValueError
        If key is not a valid global time keyword.
    

## _convert_time_key#if:key.startswith('DATE')/elif:key.startswith('MJD-') {lead}
MJD-xxx in MJD according to TIMESYS

## _convert_time_column {doc}

    Convert time columns to astropy Time columns.

    Parameters
    ----------
    col : `~astropy.table.Column`
        The time coordinate column to be converted to Time.
    column_info : dict
        Column-specific time reference frame override information.
    

## _convert_time_column#try {lead}
The code might fail while attempting to read FITS files not written by astropy.

## _convert_time_column#try/if:col.info.dtype.kind in ['S', 'U'] {lead}
ISO-8601 is the only string representation of time in FITS

## _convert_time_column#try/if:col.info.dtype.kind in ['S', 'U']/assign:precision {lead}
[+/-C]CCYY-MM-DD[Thh:mm:ss[.s...]] where the number of characters
from index 20 to the end of string represents the precision

## _convert_time_column#try/if:column_info['ref_time']['val'] == 0 and column_info['ref_time']['format'] in ['jd', 'mjd'] {lead}
If reference value is 0 for JD or MJD, the column values can be
directly converted to Time, as they are absolute (relative
to a globally accepted zero point).

## _convert_time_column#try/if:column_info['ref_time']['val'] == 0 and column_info['ref_time']['format'] in ['jd', 'mjd']/if:col.shape[-1] == 2 and col.ndim > 1 {lead}
(jd1, jd2) where jd = jd1 + jd2

## _convert_time_column#try/assign:ref_time {lead}
Reference time

## _convert_time_column#try/if:col.shape[-1] == 2 and col.ndim > 1 {lead}
Elapsed time since reference time

## fits_to_time {doc}

    Read FITS binary table time columns as `~astropy.time.Time`.

    This method reads the metadata associated with time coordinates, as
    stored in a FITS binary table header, converts time columns into
    `~astropy.time.Time` columns and reads global reference times as
    `~astropy.time.Time` instances.

    Parameters
    ----------
    hdr : `~astropy.io.fits.header.Header`
        FITS Header
    table : `~astropy.table.Table`
        The table whose time columns are to be read as Time

    Returns
    -------
    hdr : `~astropy.io.fits.header.Header`
        Modified FITS Header (time metadata removed)
    

## fits_to_time#assign:global_info {lead}
Set defaults for global time scale, reference, etc.

## fits_to_time#assign:time_columns {lead}
Set default dictionary for time columns

## fits_to_time#assign:hcopy {lead}
Make a "copy" (not just a view) of the input header, since it
may get modified.  the data is still a "view" (for now)

## fits_to_time#for:key, value, comment in hdr.cards {lead}
Scan the header for global and column-specific time keywords

## fits_to_time#call:_verify_global_info {lead}
Verify and get the global time reference frame information

## fits_to_time#if:time_columns {lead}
Columns with column-specific time (coordinate) keywords

## fits_to_time#if:time_columns/for:idx, column_info in time_columns.items()/if:_verify_column_info(column_info, global_info) {lead}
Check if the column is time coordinate (not spatial)

## fits_to_time#if:time_columns/for:idx, column_info in time_columns.items()/if:_verify_column_info(column_info, global_info)/assign:table[colname] {lead}
Convert to Time

## fits_to_time#for:idx, colname in enumerate(table.colnames) {lead}
Check for special-cases of time coordinate columns

## time_to_fits {doc}

    Replace Time columns in a Table with non-mixin columns containing
    each element as a vector of two doubles (jd1, jd2) and return a FITS
    header with appropriate time coordinate keywords.
    jd = jd1 + jd2 represents time in the Julian Date format with
    high-precision.

    Parameters
    ----------
    table : `~astropy.table.Table`
        The table whose Time columns are to be replaced.

    Returns
    -------
    table : `~astropy.table.Table`
        The table with replaced Time columns
    hdr : `~astropy.io.fits.header.Header`
        Header containing global time reference frame FITS keywords
    

## time_to_fits#assign:new_cols {lead}
Make a light copy of table (to the extent possible) and clear any indices along
the way. Indices are not serialized and cause problems later, but they are not
needed here so just drop.  For Column subclasses take advantage of copy() method,
but for others it is required to actually copy the data if there are attached
indices.  See #8077 and #9009 for further discussion.

## time_to_fits#for:col in table.itercols()/if:isinstance(col, Column)/assign:new_col/arg:copy_data {trail}
Also drops any indices

## time_to_fits#assign:hdr {lead}
Global time coordinate frame keywords

## time_to_fits#assign:newtable.meta['__coordinate_columns__'] {lead}
Store coordinate column-specific metadata

## time_to_fits#assign:location {lead}
Geocentric location

## time_to_fits#for:col in time_cols/assign:col_cls {lead}
By default, Time objects are written in full precision, i.e. we store both
jd1 and jd2 (serialize_method['fits'] = 'jd1_jd2'). Formatted values for
Time can be stored if the user explicitly chooses to do so.

## time_to_fits#for:col in time_cols/assign:jd12 {lead}
The following is necessary to deal with multi-dimensional ``Time`` objects
(i.e. where Time.shape is non-trivial).

## time_to_fits#for:col in time_cols/call:newtable.replace_column {lead}
Roll the 0th (innermost) axis backwards, until it lies in the last position
(jd12.ndim)

## time_to_fits#for:col in time_cols/assign:coord_meta[col.info.name]['coord_type'] {lead}
Time column-specific override keywords

## time_to_fits#for:col in time_cols/if:getattr(col, 'location') is None {lead}
Time column reference position

## time_to_fits#for:col in time_cols/if:getattr(col, 'location') is None/else/if:col.scale in BARYCENTRIC_SCALES {lead}
Compatibility of Time Scales and Reference Positions

## time_to_fits#for:col in time_cols/if:getattr(col, 'location') is None/else/if:location is None/assign:location {lead}
Set global geocentric location
