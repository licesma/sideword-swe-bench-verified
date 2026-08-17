---
style: plain
---

## GEOIP_SETTINGS {lead}
Creating the settings dictionary with any settings, if needed.

## GeoIP2.MODE_AUTO {lead}
The flags for GeoIP memory caching.
Try MODE_MMAP_EXT, MODE_MMAP, MODE_FILE in that order.

## GeoIP2.MODE_MMAP_EXT {lead}
Use the C extension with memory map.

## GeoIP2.MODE_MMAP {lead}
Read from memory map. Pure Python.

## GeoIP2.MODE_FILE {lead}
Read database as standard file. Pure Python.

## GeoIP2.MODE_MEMORY {lead}
Load database into memory. Pure Python.

## GeoIP2._city_file {lead}
Paths to the city & country binary databases.

## GeoIP2._city {lead}
Initially, pointers to GeoIP file references are NULL.

## GeoIP2.__init__ {doc}

        Initialize the GeoIP object. No parameters are required to use default
        settings. Keyword arguments may be passed in to customize the locations
        of the GeoIP datasets.

        * path: Base directory to where GeoIP data is located or the full path
            to where the city or country data files (*.mmdb) are located.
            Assumes that both the city and country data sets are located in
            this directory; overrides the GEOIP_PATH setting.

        * cache: The cache settings when opening up the GeoIP datasets. May be
            an integer in (0, 1, 2, 4, 8) corresponding to the MODE_AUTO,
            MODE_MMAP_EXT, MODE_MMAP, MODE_FILE, and MODE_MEMORY,
            `GeoIPOptions` C API settings,  respectively. Defaults to 0,
            meaning MODE_AUTO.

        * country: The name of the GeoIP country data file. Defaults to
            'GeoLite2-Country.mmdb'; overrides the GEOIP_COUNTRY setting.

        * city: The name of the GeoIP city data file. Defaults to
            'GeoLite2-City.mmdb'; overrides the GEOIP_CITY setting.
        

## GeoIP2.__init__#if:cache in self.cache_options {lead}
Checking the given cache option.

## GeoIP2.__init__#if:not path {lead}
Getting the GeoIP data path.

## GeoIP2.__init__#if:os.path.isdir(path)/assign:country_db {lead}
Constructing the GeoIP database filenames using the settings
dictionary. If the database files for the GeoLite country
and/or city datasets exist, then try to open them.

## GeoIP2.__init__#if:os.path.isdir(path)/elif:os.path.isfile(path)/assign:reader {lead}
Otherwise, some detective work will be needed to figure out
whether the given database path is for the GeoIP country or city
databases.

## GeoIP2.__init__#if:os.path.isdir(path)/elif:os.path.isfile(path)/if:db_type.endswith('City')/assign:self._city {lead}
GeoLite City database detected.

## GeoIP2.__init__#if:os.path.isdir(path)/elif:os.path.isfile(path)/if:db_type.endswith('City')/elif:db_type.endswith('Country')/assign:self._country {lead}
GeoIP Country database detected.

## GeoIP2.__del__#if:self._reader {lead}
Cleanup any GeoIP file handles lying around.

## GeoIP2._check_query {doc}
Helper routine for checking the query and database availability.

## GeoIP2._check_query#if:not isinstance(query, six.string_types) {lead}
Making sure a string was passed in for the query.

## GeoIP2._check_query#if:city_or_country and not (self._country or self._city) {lead}
Extra checks for the existence of country and city databases.

## GeoIP2._check_query#if:not (ipv4_re.match(query) or is_valid_ipv6_address(query)) {lead}
Return the query string back to the caller. GeoIP2 only takes IP addresses.

## GeoIP2.city {doc}

        Return a dictionary of city information for the given IP address or
        Fully Qualified Domain Name (FQDN). Some information in the dictionary
        may be undefined (None).
        

## GeoIP2.country_code {doc}
Return the country code for the given IP Address or FQDN.

## GeoIP2.country_name {doc}
Return the country name for the given IP Address or FQDN.

## GeoIP2.country {doc}

        Return a dictionary with the country code and name when given an
        IP address or a Fully Qualified Domain Name (FQDN). For example, both
        '24.124.1.80' and 'djangoproject.com' are valid parameters.
        

## GeoIP2.country#assign:enc_query {lead}
Returning the country code and name

## GeoIP2.coords {lead}
\#### Coordinate retrieval routines ####

## GeoIP2.lon_lat {doc}
Return a tuple of the (longitude, latitude) for the given query.

## GeoIP2.lat_lon {doc}
Return a tuple of the (latitude, longitude) for the given query.

## GeoIP2.geos {doc}
Return a GEOS Point object for the given query.

## GeoIP2.info#decorator:property {lead}
\#### GeoIP Database Information Routines ####

## GeoIP2.info {doc}
Return information about the GeoIP library and databases in use.
