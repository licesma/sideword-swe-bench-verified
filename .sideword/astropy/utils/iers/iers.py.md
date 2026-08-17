---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

The astropy.utils.iers package provides access to the tables provided by
the International Earth Rotation and Reference Systems Service, in
particular allowing interpolation of published UT1-UTC values for given
times.  These are used in `astropy.time` to provide UT1 values.  The polar
motions are also used for determining earth orientation for
celestial-to-terrestrial coordinate transformations
(in `astropy.coordinates`).


## IERS_A_FILE {lead}
IERS-A default file name, URL, and ReadMe with content description

## IERS_B_FILE {lead}
IERS-B default file name, URL, and ReadMe with content description

## IERS_LEAP_SECOND_FILE {lead}
LEAP SECONDS default file name, URL, and alternative format/URL

## FROM_IERS_B {lead}
Status/source values returned by IERS.ut1_utc

## IERSWarning {doc}

    Generic warning class for IERS.
    

## IERSDegradedAccuracyWarning {doc}

    IERS time conversion has degraded accuracy normally due to setting
    ``conf.auto_download = False`` and ``conf.iers_degraded_accuracy = 'warn'``.
    

## IERSStaleWarning {doc}

    Downloaded IERS table may be stale.
    

## download_file {doc}

    Overload astropy.utils.data.download_file within iers module to use a
    custom (longer) wait time.  This just passes through ``*args`` and
    ``**kwargs`` after temporarily setting the download_file remote timeout to
    the local ``iers.conf.remote_timeout`` value.
    

## _none_to_float {doc}

    Convert None to a valid floating point value.  Especially
    for auto_max_age = None.
    

## Conf {doc}

    Configuration parameters for `astropy.utils.iers`.
    

## IERSRangeError {doc}

    Any error for when dates are outside of the valid range for IERS
    

## IERS {doc}
Generic IERS table class, defining interpolation functions.

    Sub-classed from `astropy.table.QTable`.  The table should hold columns
    'MJD', 'UT1_UTC', 'dX_2000A'/'dY_2000A', and 'PM_x'/'PM_y'.
    

## IERS.open {doc}
Open an IERS table, reading it from a file if not loaded before.

        Parameters
        ----------
        file : str or None
            full local or network path to the ascii file holding IERS data,
            for passing on to the ``read`` class methods (further optional
            arguments that are available for some IERS subclasses can be added).
            If None, use the default location from the ``read`` class method.
        cache : bool
            Whether to use cache. Defaults to False, since IERS files
            are regularly updated.

        Returns
        -------
        IERS
            An IERS table class instance

        Notes
        -----
        On the first call in a session, the table will be memoized (in the
        ``iers_table`` class attribute), and further calls to ``open`` will
        return this stored table if ``file=None`` (the default).

        If a table needs to be re-read from disk, pass on an explicit file
        location or use the (sub-class) close method and re-open.

        If the location is a network location it is first downloaded via
        download_file.

        For the IERS class itself, an IERS_B sub-class instance is opened.

        

## IERS.open#if:file is not None or cls.iers_table is None/if:cls is IERS {lead}
TODO: the below is really ugly and probably a bad idea.  Instead,
there should probably be an IERSBase class, which provides
useful methods but cannot really be used on its own, and then
*perhaps* an IERS class which provides best defaults.  But for
backwards compatibility, we use the IERS_B reader for IERS here.

## IERS.close {doc}
Remove the IERS table from the class.

        This allows the table to be re-read from disk during one's session
        (e.g., if one finds it is out of date and has updated the file).
        

## IERS.mjd_utc {doc}
Turn a time to MJD, returning integer and fractional parts.

        Parameters
        ----------
        jd1 : float, array, or `~astropy.time.Time`
            first part of two-part JD, or Time object
        jd2 : float or array, optional
            second part of two-part JD.
            Default is 0., ignored if jd1 is `~astropy.time.Time`.

        Returns
        -------
        mjd : float or array
            integer part of MJD
        utc : float or array
            fractional part of MJD
        

## IERS.mjd_utc#try {trail}
see if this is a Time object

## IERS.ut1_utc {doc}
Interpolate UT1-UTC corrections in IERS Table for given dates.

        Parameters
        ----------
        jd1 : float, array of float, or `~astropy.time.Time` object
            first part of two-part JD, or Time object
        jd2 : float or float array, optional
            second part of two-part JD.
            Default is 0., ignored if jd1 is `~astropy.time.Time`.
        return_status : bool
            Whether to return status values.  If False (default),
            raise ``IERSRangeError`` if any time is out of the range covered
            by the IERS table.

        Returns
        -------
        ut1_utc : float or float array
            UT1-UTC, interpolated in IERS Table
        status : int or int array
            Status values (if ``return_status``=``True``)::
            ``iers.FROM_IERS_B``
            ``iers.FROM_IERS_A``
            ``iers.FROM_IERS_A_PREDICTION``
            ``iers.TIME_BEFORE_IERS_RANGE``
            ``iers.TIME_BEYOND_IERS_RANGE``
        

## IERS.dcip_xy {doc}
Interpolate CIP corrections in IERS Table for given dates.

        Parameters
        ----------
        jd1 : float, array of float, or `~astropy.time.Time` object
            first part of two-part JD, or Time object
        jd2 : float or float array, optional
            second part of two-part JD (default 0., ignored if jd1 is Time)
        return_status : bool
            Whether to return status values.  If False (default),
            raise ``IERSRangeError`` if any time is out of the range covered
            by the IERS table.

        Returns
        -------
        D_x : `~astropy.units.Quantity` ['angle']
            x component of CIP correction for the requested times.
        D_y : `~astropy.units.Quantity` ['angle']
            y component of CIP correction for the requested times
        status : int or int array
            Status values (if ``return_status``=``True``)::
            ``iers.FROM_IERS_B``
            ``iers.FROM_IERS_A``
            ``iers.FROM_IERS_A_PREDICTION``
            ``iers.TIME_BEFORE_IERS_RANGE``
            ``iers.TIME_BEYOND_IERS_RANGE``
        

## IERS.pm_xy {doc}
Interpolate polar motions from IERS Table for given dates.

        Parameters
        ----------
        jd1 : float, array of float, or `~astropy.time.Time` object
            first part of two-part JD, or Time object
        jd2 : float or float array, optional
            second part of two-part JD.
            Default is 0., ignored if jd1 is `~astropy.time.Time`.
        return_status : bool
            Whether to return status values.  If False (default),
            raise ``IERSRangeError`` if any time is out of the range covered
            by the IERS table.

        Returns
        -------
        PM_x : `~astropy.units.Quantity` ['angle']
            x component of polar motion for the requested times.
        PM_y : `~astropy.units.Quantity` ['angle']
            y component of polar motion for the requested times.
        status : int or int array
            Status values (if ``return_status``=``True``)::
            ``iers.FROM_IERS_B``
            ``iers.FROM_IERS_A``
            ``iers.FROM_IERS_A_PREDICTION``
            ``iers.TIME_BEFORE_IERS_RANGE``
            ``iers.TIME_BEYOND_IERS_RANGE``
        

## IERS._check_interpolate_indices {doc}

        Check that the indices from interpolation match those after clipping
        to the valid table range.  This method gets overridden in the IERS_Auto
        class because it has different requirements.
        

## IERS._check_interpolate_indices#if:np.any(indices_orig != indices_clipped)/if:conf.iers_degraded_accuracy == 'error'/elif:conf.iers_degraded_accuracy == 'warn'/assign:msg {lead}
No IERS data covering the time(s) and user requested a warning.

## IERS._check_interpolate_indices#if:np.any(indices_orig != indices_clipped)/if:conf.iers_degraded_accuracy == 'error'/elif:conf.iers_degraded_accuracy == 'warn' {post}
No IERS data covering the time(s) and user is OK with no warning.

## IERS._interpolate#assign:is_scalar {lead}
enforce array

## IERS._interpolate#if:is_scalar/elif:mjd.size == 0/return {lead}
Short-cut empty input.

## IERS._interpolate#assign:i {lead}
For typical format, will always find a match (since MJD are integer)
hence, important to define which side we will be; this ensures
self['MJD'][i-1]<=mjd<self['MJD'][i]

## IERS._interpolate#assign:i1 {lead}
Get index to MJD at or just below given mjd, clipping to ensure we
stay in range of table (status will be set below for those outside)

## IERS._interpolate#for:column in columns/if:column == 'UT1_UTC'/assign:d_val {lead}
Check & correct for possible leap second (correcting diff.,
not 1st point, since jump can only happen right at 2nd point)

## IERS._interpolate#for:column in columns/assign:val {lead}
Linearly interpolate (which is what TEMPO does for UT1-UTC, but
may want to follow IERS gazette #13 for more precise
interpolation and correction for tidal effects;
https://maia.usno.navy.mil/iers-gaz13)

## IERS._interpolate#for:column in columns/assign:val[i == 0] {lead}
Do not extrapolate outside range, instead just propagate last values.

## IERS._interpolate#if:source/assign:status {lead}
Set status to source, using the routine passed in.

## IERS._interpolate#if:source/assign:status[i == 0] {lead}
Check for out of range

## IERS._refresh_table_as_needed {doc}

        Potentially update the IERS table in place depending on the requested
        time values in ``mdj`` and the time span of the table.  The base behavior
        is not to update the table.  ``IERS_Auto`` overrides this method.
        

## IERS.ut1_utc_source {doc}
Source for UT1-UTC.  To be overridden by subclass.

## IERS.dcip_source {doc}
Source for CIP correction.  To be overridden by subclass.

## IERS.pm_source {doc}
Source for polar motion.  To be overridden by subclass.

## IERS.time_now {doc}

        Property to provide the current time, but also allow for explicitly setting
        the _time_now attribute for testing purposes.
        

## IERS._convert_col_for_table#if:getattr(col, 'unit', None) is not None and isinstance(col, MaskedColumn) {lead}
Fill masked columns with units to avoid dropped-mask warnings
when converting to Quantity.
TODO: Once we support masked quantities, we can drop this and
in the code below replace b_bad with table['UT1_UTC_B'].mask, etc.

## IERS_A {doc}
IERS Table class targeted to IERS A, provided by USNO.

    These include rapid turnaround and predicted times.
    See https://datacenter.iers.org/eop.php

    Notes
    -----
    The IERS A file is not part of astropy.  It can be downloaded from
    ``iers.IERS_A_URL`` or ``iers.IERS_A_URL_MIRROR``. See ``iers.__doc__``
    for instructions on use in ``Time``, etc.
    

## IERS_A._combine_a_b_columns {doc}

        Return a new table with appropriate combination of IERS_A and B columns.
        

## IERS_A._combine_a_b_columns#assign:table~1 {lead}
IERS A has some rows at the end that hold nothing but dates & MJD
presumably to be filled later.  Exclude those a priori -- there
should at least be a predicted UT1-UTC and PM!

## IERS_A._combine_a_b_columns#assign:table~2 {lead}
This does nothing for IERS_A, but allows IERS_Auto to ensure the
IERS B values in the table are consistent with the true ones.

## IERS_A._combine_a_b_columns#assign:b_bad~1 {lead}
Combine A and B columns, using B where possible.

## IERS_A._combine_a_b_columns#assign:b_bad~2 {lead}
Repeat for polar motions.

## IERS_A._combine_a_b_columns#assign:p_index {lead}
Get the table index for the first row that has predictive values
PolPMFlag_A  IERS (I) or Prediction (P) flag for
             Bull. A polar motion values
UT1Flag_A    IERS (I) or Prediction (P) flag for
             Bull. A UT1-UTC values
Since only 'P' and 'I' are possible and 'P' is guaranteed to come
after 'I', we can use searchsorted for 100 times speed up over
finding the first index where the flag equals 'P'.

## IERS_A._substitute_iers_b#return {lead}
See documentation in IERS_Auto.

## IERS_A.read {doc}
Read IERS-A table from a finals2000a.* file provided by USNO.

        Parameters
        ----------
        file : str
            full path to ascii file holding IERS-A data.
            Defaults to ``iers.IERS_A_FILE``.
        readme : str
            full path to ascii file holding CDS-style readme.
            Defaults to package version, ``iers.IERS_A_README``.

        Returns
        -------
        ``IERS_A`` class instance
        

## IERS_A.read#assign:table {lead}
Combine the A and B data for UT1-UTC and PM columns

## IERS_A.ut1_utc_source {doc}
Set UT1-UTC source flag for entries in IERS table

## IERS_A.dcip_source {doc}
Set CIP correction source flag for entries in IERS table

## IERS_A.pm_source {doc}
Set polar motion source flag for entries in IERS table

## IERS_B {doc}
IERS Table class targeted to IERS B, provided by IERS itself.

    These are final values; see https://www.iers.org/IERS/EN/Home/home_node.html

    Notes
    -----
    If the package IERS B file (```iers.IERS_B_FILE``) is out of date, a new
    version can be downloaded from ``iers.IERS_B_URL``.
    

## IERS_B.read {doc}
Read IERS-B table from a eopc04_iau2000.* file provided by IERS.

        Parameters
        ----------
        file : str
            full path to ascii file holding IERS-B data.
            Defaults to package version, ``iers.IERS_B_FILE``.
        readme : str
            full path to ascii file holding CDS-style readme.
            Defaults to package version, ``iers.IERS_B_README``.
        data_start : int
            starting row. Default is 14, appropriate for standard IERS files.

        Returns
        -------
        ``IERS_B`` class instance
        

## IERS_B.ut1_utc_source {doc}
Set UT1-UTC source flag for entries in IERS table

## IERS_B.dcip_source {doc}
Set CIP correction source flag for entries in IERS table

## IERS_B.pm_source {doc}
Set PM source flag for entries in IERS table

## IERS_Auto {doc}

    Provide most-recent IERS data and automatically handle downloading
    of updated values as necessary.
    

## IERS_Auto.open {doc}
If the configuration setting ``astropy.utils.iers.conf.auto_download``
        is set to True (default), then open a recent version of the IERS-A
        table with predictions for UT1-UTC and polar motion out to
        approximately one year from now.  If the available version of this file
        is older than ``astropy.utils.iers.conf.auto_max_age`` days old
        (or non-existent) then it will be downloaded over the network and cached.

        If the configuration setting ``astropy.utils.iers.conf.auto_download``
        is set to False then ``astropy.utils.iers.IERS()`` is returned.  This
        is normally the IERS-B table that is supplied with astropy.

        On the first call in a session, the table will be memoized (in the
        ``iers_table`` class attribute), and further calls to ``open`` will
        return this stored table.

        Returns
        -------
        `~astropy.table.QTable` instance
            With IERS (Earth rotation) data columns

        

## IERS_Auto.open#if:cls.iers_table is not None/if:cls.iers_table.meta.get('data_url') in all_urls {lead}
If the URL has changed, we need to redownload the file, so we
should ignore the internally cached version.

## IERS_Auto.open#for:url in all_urls/else/call:warn {lead}
Issue a warning here, perhaps user is offline.  An exception
will be raised downstream if actually trying to interpolate
predictive values.

## IERS_Auto._check_interpolate_indices {doc}
Check that the indices from interpolation match those after clipping to the
        valid table range.  The IERS_Auto class is exempted as long as it has
        sufficiently recent available data so the clipped interpolation is
        always within the confidence bounds of current Earth rotation
        knowledge.
        

## IERS_Auto._check_interpolate_indices#assign:auto_max_age {lead}
See explanation in _refresh_table_as_needed for these conditions

## IERS_Auto._refresh_table_as_needed {doc}
Potentially update the IERS table in place depending on the requested
        time values in ``mjd`` and the time span of the table.

        For IERS_Auto the behavior is that the table is refreshed from the IERS
        server if both the following apply:

        - Any of the requested IERS values are predictive.  The IERS-A table
          contains predictive data out for a year after the available
          definitive values.
        - The first predictive values are at least ``conf.auto_max_age days`` old.
          In other words the IERS-A table was created by IERS long enough
          ago that it can be considered stale for predictions.
        

## IERS_Auto._refresh_table_as_needed#assign:fpi {lead}
IERS-A table contains predictive data out for a year after
the available definitive values.

## IERS_Auto._refresh_table_as_needed#assign:auto_max_age {lead}
Update table in place if necessary

## IERS_Auto._refresh_table_as_needed#if:auto_max_age < 10 {lead}
If auto_max_age is smaller than IERS update time then repeated downloads may
occur without getting updated values (giving a IERSStaleWarning).

## IERS_Auto._refresh_table_as_needed#if:max_input_mjd > predictive_mjd and (now_mjd - predictive_mjd) > auto_max_age/try {lead}
Get the latest version

## IERS_Auto._refresh_table_as_needed#if:max_input_mjd > predictive_mjd and (now_mjd - predictive_mjd) > auto_max_age/try/except:Exception/call:warn {lead}
Issue a warning here, perhaps user is offline.  An exception
will be raised downstream when actually trying to interpolate
predictive values.

## IERS_Auto._refresh_table_as_needed#if:max_input_mjd > predictive_mjd and (now_mjd - predictive_mjd) > auto_max_age/if:new_table['MJD'][-1] > self['MJD'][-1] {lead}
New table has new values?

## IERS_Auto._refresh_table_as_needed#if:max_input_mjd > predictive_mjd and (now_mjd - predictive_mjd) > auto_max_age/if:new_table['MJD'][-1] > self['MJD'][-1]/assign:new_fpi {lead}
Replace *replace* current values from the first predictive index through
the end of the current table.  This replacement is much faster than just
deleting all rows and then using add_row for the whole duration.

## IERS_Auto._refresh_table_as_needed#if:max_input_mjd > predictive_mjd and (now_mjd - predictive_mjd) > auto_max_age/if:new_table['MJD'][-1] > self['MJD'][-1]/if:new_table['MJD'][new_fpi + n_replace] - self['MJD'][-1] != 1.0 * u.d {lead}
Sanity check for continuity

## IERS_Auto._refresh_table_as_needed#if:max_input_mjd > predictive_mjd and (now_mjd - predictive_mjd) > auto_max_age/if:new_table['MJD'][-1] > self['MJD'][-1]/for:row in new_table[new_fpi + n_replace:] {lead}
Now add new rows in place

## IERS_Auto._substitute_iers_b {doc}
Substitute IERS B values with those from a real IERS B table.

        IERS-A has IERS-B values included, but for reasons unknown these
        do not match the latest IERS-B values (see comments in #4436).
        Here, we use the bundled astropy IERS-B table to overwrite the values
        in the downloaded IERS-A table.
        

## IERS_Auto._substitute_iers_b#assign:mjd_b {lead}
Substitute IERS-B values for existing B values in IERS-A table

## IERS_Auto._substitute_iers_b#if:n_iers_b > 0 {lead}
If there is overlap then replace IERS-A values from available IERS-B

## IERS_Auto._substitute_iers_b#if:n_iers_b > 0/if:not u.allclose(table['MJD'][:n_iers_b], iers_b['MJD']) {lead}
Sanity check that we are overwriting the correct values

## IERS_Auto._substitute_iers_b#if:n_iers_b > 0/assign:table['UT1_UTC_B'][:n_iers_b] {lead}
Finally do the overwrite

## LeapSeconds {doc}
Leap seconds class, holding TAI-UTC differences.

    The table should hold columns 'year', 'month', 'tai_utc'.

    Methods are provided to initialize the table from IERS ``Leap_Second.dat``,
    IETF/ntp ``leap-seconds.list``, or built-in ERFA/SOFA, and to update the
    list used by ERFA.

    Notes
    -----
    Astropy has a built-in ``iers.IERS_LEAP_SECONDS_FILE``. Up to date versions
    can be downloaded from ``iers.IERS_LEAP_SECONDS_URL`` or
    ``iers.LEAP_SECONDS_LIST_URL``.  Many systems also store a version
    of ``leap-seconds.list`` for use with ``ntp`` (e.g., on Debian/Ubuntu
    systems, ``/usr/share/zoneinfo/leap-seconds.list``).

    To prevent querying internet resources if the available local leap second
    file(s) are out of date, set ``iers.conf.auto_download = False``. This
    must be done prior to performing any ``Time`` scale transformations related
    to UTC (e.g. converting from UTC to TAI).
    

## LeapSeconds._re_expires {lead}
Note: Time instances in this class should use scale='tai' to avoid
needing leap seconds in their creation or interpretation.

## LeapSeconds.open {doc}
Open a leap-second list.

        Parameters
        ----------
        file : path-like or None
            Full local or network path to the file holding leap-second data,
            for passing on to the various ``from_`` class methods.
            If 'erfa', return the data used by the ERFA library.
            If `None`, use default locations from file and configuration to
            find a table that is not expired.
        cache : bool
            Whether to use cache. Defaults to False, since leap-second files
            are regularly updated.

        Returns
        -------
        leap_seconds : `~astropy.utils.iers.LeapSeconds`
            Table with 'year', 'month', and 'tai_utc' columns, plus possibly
            others.

        Notes
        -----
        Bulletin C is released about 10 days after a possible leap second is
        introduced, i.e., mid-January or mid-July.  Expiration days are thus
        generally at least 150 days after the present.  For the auto-loading,
        a list comprised of the table shipped with astropy, and files and
        URLs in `~astropy.utils.iers.Conf` are tried, returning the first
        that is sufficiently new, or the newest among them all.
        

## LeapSeconds.open#try {lead}
Just try both reading methods.

## LeapSeconds._today#assign:s {lead}
Get current day in scale='tai' without going through a scale change
(so we do not need leap seconds).

## LeapSeconds.auto_open {doc}
Attempt to get an up-to-date leap-second list.

        The routine will try the files in sequence until it finds one
        whose expiration date is "good enough" (see below).  If none
        are good enough, it returns the one with the most recent expiration
        date, warning if that file is expired.

        For remote files that are cached already, the cached file is tried
        first before attempting to retrieve it again.

        Parameters
        ----------
        files : list of path-like, optional
            List of files/URLs to attempt to open.  By default, uses
            ``cls._auto_open_files``.

        Returns
        -------
        leap_seconds : `~astropy.utils.iers.LeapSeconds`
            Up to date leap-second table

        Notes
        -----
        Bulletin C is released about 10 days after a possible leap second is
        introduced, i.e., mid-January or mid-July.  Expiration days are thus
        generally at least 150 days after the present.  We look for a file
        that expires more than 180 - `~astropy.utils.iers.Conf.auto_max_age`
        after the present.
        

## LeapSeconds.auto_open#if:files is None/assign:files {lead}
Basic files to go over (entries in _auto_open_files can be
configuration items, which we want to be sure are up to date).

## LeapSeconds.auto_open#assign:files {lead}
Remove empty entries.

## LeapSeconds.auto_open#assign:trials {lead}
Our trials start with normal files and remote ones that are
already in cache.  The bools here indicate that the cache
should be used.

## LeapSeconds.auto_open#if:conf.auto_download {lead}
If we are allowed to download, we try downloading new versions
if none of the above worked.

## LeapSeconds.auto_open#for:f, allow_cache in trials {lead}
Go through all entries, and return the first one that
is not expired, or the most up to date one.

## LeapSeconds.expires {doc}
The limit of validity of the table.

## LeapSeconds._read_leap_seconds {doc}
Read a file, identifying expiration by matching 'File expires'

## LeapSeconds._read_leap_seconds#with:get_readable_fileobj(file) {lead}
Find expiration date.

## LeapSeconds.from_iers_leap_seconds {doc}
Create a table from a file like the IERS ``Leap_Second.dat``.

        Parameters
        ----------
        file : path-like, optional
            Full local or network path to the file holding leap-second data
            in a format consistent with that used by IERS.  By default, uses
            ``iers.IERS_LEAP_SECOND_FILE``.

        Notes
        -----
        The file *must* contain the expiration date in a comment line, like
        '#  File expires on 28 June 2020'
        

## LeapSeconds.from_leap_seconds_list {doc}
Create a table from a file like the IETF ``leap-seconds.list``.

        Parameters
        ----------
        file : path-like, optional
            Full local or network path to the file holding leap-second data
            in a format consistent with that used by IETF.  Up to date versions
            can be retrieved from ``iers.IETF_LEAP_SECOND_URL``.

        Notes
        -----
        The file *must* contain the expiration date in a comment line, like
        '# File expires on:  28 June 2020'
        

## LeapSeconds.from_leap_seconds_list#import:astropy.io.ascii/item:convert_numpy {trail}
Here to avoid circular import

## LeapSeconds.from_leap_seconds_list#assign:self {lead}
Note: ntp_seconds does not fit in 32 bit, so causes problems on
32-bit systems without the np.int64 converter.

## LeapSeconds.from_leap_seconds_list#assign:isot {lead}
Note: cannot use Time.ymdhms, since that might require leap seconds.

## LeapSeconds.from_erfa {doc}
Create table from the leap-second list in ERFA.

        Parameters
        ----------
        built_in : bool
            If `False` (default), retrieve the list currently used by ERFA,
            which may have been updated.  If `True`, retrieve the list shipped
            with erfa.
        

## LeapSeconds.from_erfa#try/call:erfa.leap_seconds.set/arg:None {trail}
reset to defaults

## LeapSeconds.update_erfa_leap_seconds {doc}
Add any leap seconds not already present to the ERFA table.

        This method matches leap seconds with those present in the ERFA table,
        and extends the latter as necessary.

        Parameters
        ----------
        initialize_erfa : bool, or 'only', or 'empty'
            Initialize the ERFA leap second table to its built-in value before
            trying to expand it.  This is generally not needed but can help
            in case it somehow got corrupted.  If equal to 'only', the ERFA
            table is reinitialized and no attempt it made to update it.
            If 'empty', the leap second table is emptied before updating, i.e.,
            it is overwritten altogether (note that this may break things in
            surprising ways, as most leap second tables do not include pre-1970
            pseudo leap-seconds; you were warned).

        Returns
        -------
        n_update : int
            Number of items updated.

        Raises
        ------
        ValueError
            If the leap seconds in the table are not on 1st of January or July,
            or if the matches are inconsistent.  This would normally suggest
            a corrupted leap second table, but might also indicate that the
            ERFA table was corrupted.  If needed, the ERFA table can be reset
            by calling this method with an appropriate value for
            ``initialize_erfa``.
        

## LeapSeconds.update_erfa_leap_seconds#if:initialize_erfa == 'empty'/call:erfa.leap_seconds.set {lead}
Initialize to empty and update is the same as overwrite.
