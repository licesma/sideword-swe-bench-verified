---
style: plain
---

## free_regex {lead}
Regular expressions for recognizing the GeoIP free database editions.

## GeoIP.GEOIP_STANDARD {lead}
The flags for GeoIP memory caching.
GEOIP_STANDARD - read database from filesystem, uses least memory.

GEOIP_MEMORY_CACHE - load database into memory, faster performance
       but uses more memory

GEOIP_CHECK_CACHE - check for updated database.  If database has been
       updated, reload filehandle and/or memory cache.  This option
       is not thread safe.

GEOIP_INDEX_CACHE - just cache the most frequently accessed index
       portion of the database, resulting in faster lookups than
       GEOIP_STANDARD, but less memory usage than GEOIP_MEMORY_CACHE -
       useful for larger databases such as GeoIP Organization and
       GeoIP City.  Note, for GeoIP Country, Region and Netspeed
       databases, GEOIP_INDEX_CACHE is equivalent to GEOIP_MEMORY_CACHE

GEOIP_MMAP_CACHE - load database into mmap shared memory ( not available
      on Windows).

## GeoIP._city_file {lead}
Paths to the city & country binary databases.

## GeoIP._city {lead}
Initially, pointers to GeoIP file references are NULL.

## GeoIP.__init__ {doc}

        Initializes the GeoIP object, no parameters are required to use default
        settings.  Keyword arguments may be passed in to customize the locations
        of the GeoIP data sets.

        * path: Base directory to where GeoIP data is located or the full path
            to where the city or country data files (*.dat) are located.
            Assumes that both the city and country data sets are located in
            this directory; overrides the GEOIP_PATH settings attribute.

        * cache: The cache settings when opening up the GeoIP datasets,
            and may be an integer in (0, 1, 2, 4, 8) corresponding to
            the GEOIP_STANDARD, GEOIP_MEMORY_CACHE, GEOIP_CHECK_CACHE,
            GEOIP_INDEX_CACHE, and GEOIP_MMAP_CACHE, `GeoIPOptions` C API
            settings,  respectively.  Defaults to 0, meaning that the data is read
            from the disk.

        * country: The name of the GeoIP country data file.  Defaults to
            'GeoIP.dat'; overrides the GEOIP_COUNTRY settings attribute.

        * city: The name of the GeoIP city data file.  Defaults to
            'GeoLiteCity.dat'; overrides the GEOIP_CITY settings attribute.
        

## GeoIP.__init__#if:cache in self.cache_options {lead}
Checking the given cache option.

## GeoIP.__init__#if:not path {lead}
Getting the GeoIP data path.

## GeoIP.__init__#if:os.path.isdir(path)/assign:country_db {lead}
Constructing the GeoIP database filenames using the settings
dictionary.  If the database files for the GeoLite country
and/or city datasets exist, then try and open them.

## GeoIP.__init__#if:os.path.isdir(path)/elif:os.path.isfile(path)/assign:ptr {lead}
Otherwise, some detective work will be needed to figure
out whether the given database path is for the GeoIP country
or city databases.

## GeoIP.__init__#if:os.path.isdir(path)/elif:os.path.isfile(path)/if:lite_regex.match(info)/assign:self._city {lead}
GeoLite City database detected.

## GeoIP.__init__#if:os.path.isdir(path)/elif:os.path.isfile(path)/if:lite_regex.match(info)/elif:free_regex.match(info)/assign:self._country {lead}
GeoIP Country database detected.

## GeoIP.__del__#if:GeoIP_delete is None {lead}
Cleaning any GeoIP file handles lying around.

## GeoIP._check_query {doc}
Helper routine for checking the query and database availability.

## GeoIP._check_query#if:not isinstance(query, six.string_types) {lead}
Making sure a string was passed in for the query.

## GeoIP._check_query#if:city_or_country and not (self._country or self._city) {lead}
Extra checks for the existence of country and city databases.

## GeoIP._check_query#return {lead}
Return the query string back to the caller. GeoIP only takes bytestrings.

## GeoIP.city {doc}

        Returns a dictionary of city information for the given IP address or
        Fully Qualified Domain Name (FQDN).  Some information in the dictionary
        may be undefined (None).
        

## GeoIP.city#if:ipv4_re.match(query)/return {lead}
If an IP address was passed in

## GeoIP.city#if:ipv4_re.match(query)/else/return {lead}
If a FQDN was passed in.

## GeoIP.country_code {doc}
Returns the country code for the given IP Address or FQDN.

## GeoIP.country_name {doc}
Returns the country name for the given IP Address or FQDN.

## GeoIP.country {doc}

        Returns a dictionary with the country code and name when given an
        IP address or a Fully Qualified Domain Name (FQDN).  For example, both
        '24.124.1.80' and 'djangoproject.com' are valid parameters.
        

## GeoIP.country#return {lead}
Returning the country code and name

## GeoIP.coords {lead}
\#### Coordinate retrieval routines ####

## GeoIP.lon_lat {doc}
Returns a tuple of the (longitude, latitude) for the given query.

## GeoIP.lat_lon {doc}
Returns a tuple of the (latitude, longitude) for the given query.

## GeoIP.geos {doc}
Returns a GEOS Point object for the given query.

## GeoIP.country_info#decorator:property {lead}
\#### GeoIP Database Information Routines ####

## GeoIP.country_info {doc}
Returns information about the GeoIP country database.

## GeoIP.city_info {doc}
Returns information about the GeoIP city database.

## GeoIP.info {doc}
Returns information about the GeoIP library and databases in use.

## GeoIP.open#decorator:classmethod {lead}
\#### Methods for compatibility w/the GeoIP-Python API. ####
