---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module>#expr:"""Available ellipsoids (defined in erfam.h, with numbers exposed in erfa).""" {post}
Note: they get filled by the creation of the geodetic classes.

## _get_json_result#import:.name_resolve {lead}
need to do this here to prevent a series of complicated circular imports

## _get_json_result#try/assign:resp {lead}
Retrieve JSON response from Google maps API

## _get_json_result#try/except:urllib.error.URLError/if:isinstance(e.reason, socket.timeout) {lead}
This catches a timeout error, see:
  http://stackoverflow.com/questions/2712524/handling-urllib2s-timeout-python

## _get_json_result#try/except:socket.timeout/raise:NameResolveError {lead}
There are some cases where urllib2 does not catch socket.timeout
especially while receiving response data on an already previously
working request

## _get_json_result#if:use_google/else {trail}
OpenStreetMap returns a list

## EarthLocationInfo {doc}

    Container for meta information like name, description, format.  This is
    required when the object is used as a mixin column within a table, but can
    be used as a general way to store meta information.
    

## EarthLocationInfo._construct_from_dict#assign:ellipsoid {lead}
Need to pop ellipsoid off and update post-instantiation.  This is
on the to-fix list in #4261.

## EarthLocationInfo.new_like {doc}

        Return a new EarthLocation instance which is consistent with the
        input ``cols`` and has ``length`` rows.

        This is intended for creating an empty column object whose elements can
        be set in-place for table operations like join or vstack.

        Parameters
        ----------
        cols : list
            List of input columns
        length : int
            Length of the output column object
        metadata_conflicts : str ('warn'|'error'|'silent')
            How to handle metadata conflicts
        name : str
            Output column name

        Returns
        -------
        col : EarthLocation (or subclass)
            Empty instance of this class consistent with ``cols``
        

## EarthLocationInfo.new_like#assign:attrs {lead}
Very similar to QuantityInfo.new_like, but the creation of the
map is different enough that this needs its own rouinte.
Get merged info attributes shape, dtype, format, description.

## EarthLocationInfo.new_like#call:attrs.pop {lead}
The above raises an error if the dtypes do not match, but returns
just the string representation, which is not useful, so remove.

## EarthLocationInfo.new_like#assign:shape {lead}
Make empty EarthLocation using the dtype and unit of the last column.
Use zeros so we do not get problems for possible conversion to
geodetic coordinates.

## EarthLocationInfo.new_like#assign:map {lead}
Get arguments needed to reconstruct class

## EarthLocationInfo.new_like#for:attr, value in attrs.items() {lead}
Set remaining info attributes

## EarthLocation {doc}

    Location on the Earth.

    Initialization is first attempted assuming geocentric (x, y, z) coordinates
    are given; if that fails, another attempt is made assuming geodetic
    coordinates (longitude, latitude, height above a reference ellipsoid).
    When using the geodetic forms, Longitudes are measured increasing to the
    east, so west longitudes are negative. Internally, the coordinates are
    stored as geocentric.

    To ensure a specific type of coordinates is used, use the corresponding
    class methods (`from_geocentric` and `from_geodetic`) or initialize the
    arguments with names (``x``, ``y``, ``z`` for geocentric; ``lon``, ``lat``,
    ``height`` for geodetic).  See the class methods for details.


    Notes
    -----
    This class fits into the coordinates transformation framework in that it
    encodes a position on the `~astropy.coordinates.ITRS` frame.  To get a
    proper `~astropy.coordinates.ITRS` object from this object, use the ``itrs``
    property.
    

## EarthLocation.__new__#if:len(args) == 1 and len(kwargs) == 0 and isinstance(args[0], EarthLocation) {lead}
TODO: needs copy argument and better dealing with inputs.

## EarthLocation.from_geocentric {doc}

        Location on Earth, initialized from geocentric coordinates.

        Parameters
        ----------
        x, y, z : `~astropy.units.Quantity` or array-like
            Cartesian coordinates.  If not quantities, ``unit`` should be given.
        unit : unit-like or None
            Physical unit of the coordinate values.  If ``x``, ``y``, and/or
            ``z`` are quantities, they will be converted to this unit.

        Raises
        ------
        astropy.units.UnitsError
            If the units on ``x``, ``y``, and ``z`` do not match or an invalid
            unit is given.
        ValueError
            If the shapes of ``x``, ``y``, and ``z`` do not match.
        TypeError
            If ``x`` is not a `~astropy.units.Quantity` and no unit is given.
        

## EarthLocation.from_geodetic {doc}

        Location on Earth, initialized from geodetic coordinates.

        Parameters
        ----------
        lon : `~astropy.coordinates.Longitude` or float
            Earth East longitude.  Can be anything that initialises an
            `~astropy.coordinates.Angle` object (if float, in degrees).
        lat : `~astropy.coordinates.Latitude` or float
            Earth latitude.  Can be anything that initialises an
            `~astropy.coordinates.Latitude` object (if float, in degrees).
        height : `~astropy.units.Quantity` ['length'] or float, optional
            Height above reference ellipsoid (if float, in meters; default: 0).
        ellipsoid : str, optional
            Name of the reference ellipsoid to use (default: 'WGS84').
            Available ellipsoids are:  'WGS84', 'GRS80', 'WGS72'.

        Raises
        ------
        astropy.units.UnitsError
            If the units on ``lon`` and ``lat`` are inconsistent with angular
            ones, or that on ``height`` with a length.
        ValueError
            If ``lon``, ``lat``, and ``height`` do not have the same shape, or
            if ``ellipsoid`` is not recognized as among the ones implemented.

        Notes
        -----
        For the conversion to geocentric coordinates, the ERFA routine
        ``gd2gc`` is used.  See https://github.com/liberfa/erfa
        

## EarthLocation.from_geodetic#assign:lon {lead}
As wrapping fails on readonly input, we do so manually

## EarthLocation.from_geodetic#if:not isinstance(height, u.Quantity) {lead}
don't convert to m by default, so we can use the height unit below.

## EarthLocation.from_geodetic#assign:geodetic {lead}
get geocentric coordinates.

## EarthLocation.of_address {doc}

        Return an object of this class for a given address by querying either
        the OpenStreetMap Nominatim tool [1]_ (default) or the Google geocoding
        API [2]_, which requires a specified API key.

        This is intended as a quick convenience function to get easy access to
        locations. If you need to specify a precise location, you should use the
        initializer directly and pass in a longitude, latitude, and elevation.

        In the background, this just issues a web query to either of
        the APIs noted above. This is not meant to be abused! Both
        OpenStreetMap and Google use IP-based query limiting and will ban your
        IP if you send more than a few thousand queries per hour [2]_.

        .. warning::
            If the query returns more than one location (e.g., searching on
            ``address='springfield'``), this function will use the **first**
            returned location.

        Parameters
        ----------
        address : str
            The address to get the location for. As per the Google maps API,
            this can be a fully specified street address (e.g., 123 Main St.,
            New York, NY) or a city name (e.g., Danbury, CT), or etc.
        get_height : bool, optional
            This only works when using the Google API! See the ``google_api_key``
            block below. Use the retrieved location to perform a second query to
            the Google maps elevation API to retrieve the height of the input
            address [3]_.
        google_api_key : str, optional
            A Google API key with the Geocoding API and (optionally) the
            elevation API enabled. See [4]_ for more information.

        Returns
        -------
        location : `~astropy.coordinates.EarthLocation` (or subclass) instance
            The location of the input address.
            Will be type(this class)

        References
        ----------
        .. [1] https://nominatim.openstreetmap.org/
        .. [2] https://developers.google.com/maps/documentation/geocoding/start
        .. [3] https://developers.google.com/maps/documentation/elevation/start
        .. [4] https://developers.google.com/maps/documentation/geocoding/get-api-key

        

## EarthLocation.of_address#if:not use_google and get_height {lead}
Fail fast if invalid options are passed:

## EarthLocation.of_address#if:use_google~1 {trail}
Google

## EarthLocation.of_address#if:use_google~1/else {trail}
OpenStreetMap

## EarthLocation.of_address#assign:err_str {lead}
get longitude and latitude location

## EarthLocation.of_address#if:use_google~2/else/assign:lat/arg:loc["lat"] {trail}
strings are returned by OpenStreetMap

## EarthLocation.get_site_names {doc}

        Get list of names of observatories for use with
        `~astropy.coordinates.EarthLocation.of_site`.

        .. note::
            This function is meant to access the site registry from the astropy
            data server, which is saved in the user's local cache.  If you would
            like a site to be added there, issue a pull request to the
            `astropy-data repository <https://github.com/astropy/astropy-data>`_ .
            If the cache already exists the function will use it even if the
            version in the astropy-data repository has been updated unless the
            ``refresh_cache=True`` option is used.  If there is no cache and the
            online version cannot be reached, this function falls back on a
            built-in list, which currently only contains the Greenwich Royal
            Observatory as an example case.

        Parameters
        ----------
        refresh_cache : bool, optional
            If `True`, force replacement of the cached registry with a
            newly downloaded version.  (Default: `False`)

            .. versionadded:: 5.3

        Returns
        -------
        names : list of str
            List of valid observatory names

        See Also
        --------
        of_site : Gets the actual location object for one of the sites names
            this returns.
        

## EarthLocation._get_site_registry {doc}

        Gets the site registry.  The first time this either downloads or loads
        from the data file packaged with astropy.  Subsequent calls will use the
        cached version unless explicitly overridden.

        Parameters
        ----------
        force_download : bool or str
            If not False, force replacement of the cached registry with a
            downloaded version. If a str, that will be used as the URL to
            download from (if just True, the default URL will be used).
        force_builtin : bool
            If True, load from the data file bundled with astropy and set the
            cache to that.

        Returns
        -------
        reg : astropy.coordinates.sites.SiteRegistry
        

## EarthLocation._get_site_registry#import:.sites {lead}
need to do this here at the bottom to avoid circular dependencies

## EarthLocation.ellipsoid~1 {doc}
The default ellipsoid used to convert to geodetic coordinates.

## EarthLocation.geodetic {doc}
Convert to geodetic coordinates for the default ellipsoid.

## EarthLocation.to_geodetic {doc}
Convert to geodetic coordinates.

        Parameters
        ----------
        ellipsoid : str, optional
            Reference ellipsoid to use.  Default is the one the coordinates
            were initialized with.  Available are: 'WGS84', 'GRS80', 'WGS72'

        Returns
        -------
        lon, lat, height : `~astropy.units.Quantity`
            The tuple is a ``GeodeticLocation`` namedtuple and is comprised of
            instances of `~astropy.coordinates.Longitude`,
            `~astropy.coordinates.Latitude`, and `~astropy.units.Quantity`.

        Raises
        ------
        ValueError
            if ``ellipsoid`` is not recognized as among the ones implemented.

        Notes
        -----
        For the conversion to geodetic coordinates, the ERFA routine
        ``gc2gd`` is used.  See https://github.com/liberfa/erfa
        

## EarthLocation.lon {doc}
Longitude of the location, for the default ellipsoid.

## EarthLocation.lat {doc}
Latitude of the location, for the default ellipsoid.

## EarthLocation.height {doc}
Height of the location, for the default ellipsoid.

## EarthLocation.geocentric#decorator:property {lead}
mostly for symmetry with geodetic and to_geodetic.

## EarthLocation.geocentric {doc}
Convert to a tuple with X, Y, and Z as quantities.

## EarthLocation.to_geocentric {doc}
Convert to a tuple with X, Y, and Z as quantities.

## EarthLocation.get_itrs {doc}

        Generates an `~astropy.coordinates.ITRS` object with the location of
        this object at the requested ``obstime``, either geocentric, or
        topocentric relative to a given ``location``.

        Parameters
        ----------
        obstime : `~astropy.time.Time` or None
            The ``obstime`` to apply to the new `~astropy.coordinates.ITRS`, or
            if None, the default ``obstime`` will be used.
        location : `~astropy.coordinates.EarthLocation` or None
            A possible observer's location, for a topocentric ITRS position.
            If not given (default), a geocentric ITRS object will be created.

        Returns
        -------
        itrs : `~astropy.coordinates.ITRS`
            The new object in the ITRS frame, either geocentric or topocentric
            relative to the given ``location``.
        

## EarthLocation.get_itrs#if:obstime and self.size == 1 and obstime.shape {lead}
Broadcast for a single position at multiple times, but don't attempt
to be more general here.

## EarthLocation.get_itrs#import:.builtin_frames {lead}
do this here to prevent a series of complicated circular imports

## EarthLocation.get_itrs#if:location is None/return {lead}
No location provided, return geocentric ITRS coordinates

## EarthLocation.get_gcrs {doc}
GCRS position with velocity at ``obstime`` as a GCRS coordinate.

        Parameters
        ----------
        obstime : `~astropy.time.Time`
            The ``obstime`` to calculate the GCRS position/velocity at.

        Returns
        -------
        gcrs : `~astropy.coordinates.GCRS` instance
            With velocity included.
        

## EarthLocation.get_gcrs#import:.builtin_frames {lead}
do this here to prevent a series of complicated circular imports

## EarthLocation._get_gcrs_posvel {doc}
Calculate GCRS position and velocity given transformation matrices.

        The reference frame z axis must point to the Celestial Intermediate Pole
        (as is the case for CIRS and TETE).

        This private method is used in intermediate_rotation_transforms,
        where some of the matrices are already available for the coordinate
        transformation.

        The method is faster by an order of magnitude than just adding a zero
        velocity to ITRS and transforming to GCRS, because it avoids calculating
        the velocity via finite differencing of the results of the transformation
        at three separate times.
        

## EarthLocation._get_gcrs_posvel#assign:ref_to_gcrs {lead}
The simplest route is to transform to the reference frame where the
z axis is properly aligned with the Earth's rotation axis (CIRS or
TETE), then calculate the velocity, and then transform this
reference position and velocity to GCRS.  For speed, though, we
transform the coordinates to GCRS in one step, and calculate the
velocities by rotating around the earth's axis transformed to GCRS.

## EarthLocation._get_gcrs_posvel#assign:rot_vec_gcrs {lead}
Earth's rotation vector in the ref frame is rot_vec_ref = (0,0,OMEGA_EARTH),
so in GCRS it is rot_vec_gcrs[..., 2] @ OMEGA_EARTH.

## EarthLocation._get_gcrs_posvel#assign:itrs_cart {lead}
Get the position in the GCRS frame.
Since we just need the cartesian representation of ITRS, avoid get_itrs().

## EarthLocation.get_gcrs_posvel {doc}

        Calculate the GCRS position and velocity of this object at the
        requested ``obstime``.

        Parameters
        ----------
        obstime : `~astropy.time.Time`
            The ``obstime`` to calculate the GCRS position/velocity at.

        Returns
        -------
        obsgeoloc : `~astropy.coordinates.CartesianRepresentation`
            The GCRS position of the object
        obsgeovel : `~astropy.coordinates.CartesianRepresentation`
            The GCRS velocity of the object
        

## EarthLocation.get_gcrs_posvel#import:.builtin_frames.intermediate_rotation_transforms {lead}
Local import to prevent circular imports.

## EarthLocation.get_gcrs_posvel#return {lead}
Get gcrs_posvel by transforming via CIRS (slightly faster than TETE).

## EarthLocation.gravitational_redshift {doc}
Return the gravitational redshift at this EarthLocation.

        Calculates the gravitational redshift, of order 3 m/s, due to the
        requested solar system bodies.

        Parameters
        ----------
        obstime : `~astropy.time.Time`
            The ``obstime`` to calculate the redshift at.

        bodies : iterable, optional
            The bodies (other than the Earth) to include in the redshift
            calculation.  List elements should be any body name
            `get_body_barycentric` accepts.  Defaults to Jupiter, the Sun, and
            the Moon.  Earth is always included (because the class represents
            an *Earth* location).

        masses : dict[str, `~astropy.units.Quantity`], optional
            The mass or gravitational parameters (G * mass) to assume for the
            bodies requested in ``bodies``. Can be used to override the
            defaults for the Sun, Jupiter, the Moon, and the Earth, or to
            pass in masses for other bodies.

        Returns
        -------
        redshift : `~astropy.units.Quantity`
            Gravitational redshift in velocity units at given obstime.
        

## EarthLocation.gravitational_redshift#import:.solar_system {lead}
needs to be here to avoid circular imports

## EarthLocation.gravitational_redshift#if:"earth" in bodies {lead}
Ensure earth is included and last in the list.

## EarthLocation.gravitational_redshift#assign:distances {lead}
Calculate distances to objects other than earth.

## EarthLocation.gravitational_redshift#call:distances.append {lead}
Append distance from Earth's center for Earth's contribution.

## EarthLocation.gravitational_redshift#assign:redshifts {lead}
Get redshifts due to all objects.

## EarthLocation.gravitational_redshift#return {lead}
Reverse order of summing, to go from small to big, and to get
"earth" first, which gives m/s as unit.

## EarthLocation.x {doc}
The X component of the geocentric coordinates.

## EarthLocation.y {doc}
The Y component of the geocentric coordinates.

## EarthLocation.z {doc}
The Z component of the geocentric coordinates.

## EarthLocation._to_value {doc}
Helper method for to and to_value.

## EarthLocation._to_value#assign:array_view {lead}
Conversion to another unit in both ``to`` and ``to_value`` goes
via this routine. To make the regular quantity routines work, we
temporarily turn the structured array into a regular one.

## BaseGeodeticRepresentation {doc}
Base geodetic representation.

## BaseGeodeticRepresentation.to_cartesian {doc}

        Converts WGS84 geodetic coordinates to 3D rectangular (geocentric)
        cartesian coordinates.
        

## BaseGeodeticRepresentation.from_cartesian {doc}

        Converts 3D rectangular cartesian coordinates (assumed geocentric) to
        WGS84 geodetic coordinates.
        

## WGS84GeodeticRepresentation {doc}
Representation of points in WGS84 3D geodetic coordinates.

## WGS72GeodeticRepresentation {doc}
Representation of points in WGS72 3D geodetic coordinates.

## GRS80GeodeticRepresentation {doc}
Representation of points in GRS80 3D geodetic coordinates.
