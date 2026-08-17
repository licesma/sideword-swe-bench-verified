---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

Currently the only site accessible without internet access is the Royal
Greenwich Observatory, as an example (and for testing purposes).  In future
releases, a canonical set of sites may be bundled into astropy for when the
online registry is unavailable.

Additions or corrections to the observatory list can be submitted via Pull
Request to the [astropy-data GitHub repository](https://github.com/astropy/astropy-data),
updating the ``location.json`` file.


## SiteRegistry {doc}

    A bare-bones registry of EarthLocation objects.

    This acts as a mapping (dict-like object) but with the important caveat that
    it's always transforms its inputs to lower-case.  So keys are always all
    lower-case, and even if you ask for something that's got mixed case, it will
    be interpreted as the all lower-case version.
    

## SiteRegistry._lowercase_names_to_locations {lead}
the keys to this are always lower-case

## SiteRegistry._names {lead}
these can be whatever case is appropriate

## SiteRegistry.__getitem__ {doc}

        Returns an EarthLocation for a known site in this registry.

        Parameters
        ----------
        site_name : str
            Name of the observatory (case-insensitive).

        Returns
        -------
        site : `~astropy.coordinates.EarthLocation`
            The location of the observatory.
        

## SiteRegistry.__getitem__#if:site_name.lower() not in self._lowercase_names_to_locations/assign:close_names~1 {lead}
If site name not found, find close matches and suggest them in error

## SiteRegistry.names {doc}

        The names in this registry.  Note that these are *not* exactly the same
        as the keys: keys are always lower-case, while `names` is what you
        should use for the actual readable names (which may be case-sensitive).

        Returns
        -------
        site : list of str
            The names of the sites in this registry
        

## SiteRegistry.add_site {doc}

        Adds a location to the registry.

        Parameters
        ----------
        names : list of str
            All the names this site should go under
        locationobj : `~astropy.coordinates.EarthLocation`
            The actual site object
        

## SiteRegistry.from_json#for:site in jsondb/assign:location.info.meta {trail}
whatever is left

## get_builtin_sites {doc}

    Load observatory database from data/observatories.json and parse them into
    a SiteRegistry.
    

## get_downloaded_sites {doc}

    Load observatory database from data.astropy.org and parse into a SiteRegistry.
    

## get_downloaded_sites#if:jsonurl is None {lead}
we explicitly set the encoding because the default is to leave it set by
the users' locale, which may fail if it's not matched to the sites.json
