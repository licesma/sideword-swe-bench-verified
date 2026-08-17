---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

This module contains convenience functions for getting a coordinate object
for a named object by querying SESAME and getting the first returned result.
Note that this is intended to be a convenience, and is very simple. If you
need precise coordinates for an object you should find the appropriate
reference for that measurement and input the coordinates manually.


## <module>#import:os {lead}
Standard library

## <module>#import:astropy {lead}
Astropy

## sesame_url {doc}

    The URL(s) to Sesame's web-queryable database.
    

## sesame_url.validate#return {lead}
TODO: Implement me

## sesame_database {doc}

    This specifies the default database that SESAME will query when
    using the name resolve mechanism in the coordinates
    subpackage. Default is to search all databases, but this can be
    'all', 'simbad', 'ned', or 'vizier'.
    

## _parse_response {doc}

    Given a string response from SESAME, parse out the coordinates by looking
    for a line starting with a J, meaning ICRS J2000 coordinates.

    Parameters
    ----------
    resp_data : str
        The string HTTP response from SESAME.

    Returns
    -------
    ra : str
        The string Right Ascension parsed from the HTTP response.
    dec : str
        The string Declination parsed from the HTTP response.
    

## get_icrs_coordinates {doc}

    Retrieve an ICRS object by using an online name resolving service to
    retrieve coordinates for the specified name. By default, this will
    search all available databases until a match is found. If you would like
    to specify the database, use the science state
    ``astropy.coordinates.name_resolve.sesame_database``. You can also
    specify a list of servers to use for querying Sesame using the science
    state ``astropy.coordinates.name_resolve.sesame_url``. This will try
    each one in order until a valid response is returned. By default, this
    list includes the main Sesame host and a mirror at vizier.  The
    configuration item `astropy.utils.data.Conf.remote_timeout` controls the
    number of seconds to wait for a response from the server before giving
    up.

    Parameters
    ----------
    name : str
        The name of the object to get coordinates for, e.g. ``'M42'``.
    parse : bool
        Whether to attempt extracting the coordinates from the name by
        parsing with a regex. For objects catalog names that have
        J-coordinates embedded in their names eg:
        'CRTS SSS100805 J194428-420209', this may be much faster than a
        sesame query for the same object name. The coordinates extracted
        in this way may differ from the database coordinates by a few
        deci-arcseconds, so only use this option if you do not need
        sub-arcsecond accuracy for coordinates.
    cache : bool, str, optional
        Determines whether to cache the results or not. Passed through to
        `~astropy.utils.data.download_file`, so pass "update" to update the
        cached value.

    Returns
    -------
    coord : `astropy.coordinates.ICRS` object
        The object's coordinates in the ICRS frame.

    

## get_icrs_coordinates#if:parse {lead}
if requested, first try extract coordinates embedded in the object name.
Do this first since it may be much faster than doing the sesame query

## get_icrs_coordinates#if:parse/if:jparser.search(name)/else/pass {lead}
if the parser failed, fall back to sesame query.

## get_icrs_coordinates#if:parse/if:jparser.search(name)/else/pass {post}
maybe emit a warning instead of silently falling back to sesame?

## get_icrs_coordinates#assign:db {lead}
The web API just takes the first letter of the database name

## get_icrs_coordinates#assign:urls {lead}
Make sure we don't have duplicates in the url list

## get_icrs_coordinates#for:url in sesame_url.get()/if:domain not in domains {lead}
Check for duplicates

## get_icrs_coordinates#for:url in sesame_url.get()/if:domain not in domains/assign:fmt_url~1 {lead}
Add the query to the end of the url, add to url list

## get_icrs_coordinates#for:url in urls/try/except:socket.timeout/assign:e.reason {lead}
There are some cases where urllib2 does not catch socket.timeout
especially while receiving response data on an already previously
working request

## get_icrs_coordinates#for:url in urls/else {lead}
All Sesame URL's failed...

## get_icrs_coordinates#assign:sc {lead}
Return SkyCoord object
