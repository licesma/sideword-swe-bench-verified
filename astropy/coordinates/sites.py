

import json
from collections.abc import Mapping
from difflib import get_close_matches

from astropy import units as u
from astropy.utils.data import get_file_contents, get_pkg_data_contents

from .earth import EarthLocation
from .errors import UnknownSiteException


class SiteRegistry(Mapping):

    def __init__(self):
        self._lowercase_names_to_locations = {}
        self._names = []

    def __getitem__(self, site_name):
        if site_name.lower() not in self._lowercase_names_to_locations:
            close_names = get_close_matches(
                site_name, self._lowercase_names_to_locations
            )
            close_names = sorted(close_names, key=len)

            raise UnknownSiteException(
                site_name, "the 'names' attribute", close_names=close_names
            )

        return self._lowercase_names_to_locations[site_name.lower()]

    def __len__(self):
        return len(self._lowercase_names_to_locations)

    def __iter__(self):
        return iter(self._lowercase_names_to_locations)

    def __contains__(self, site_name):
        return site_name.lower() in self._lowercase_names_to_locations

    @property
    def names(self):
        return sorted(self._names)

    def add_site(self, names, locationobj):
        for name in names:
            self._lowercase_names_to_locations[name.lower()] = locationobj
            self._names.append(name)

    @classmethod
    def from_json(cls, jsondb):
        reg = cls()
        for site in jsondb:
            site_info = jsondb[site].copy()
            location = EarthLocation.from_geodetic(
                site_info.pop("longitude") * u.Unit(site_info.pop("longitude_unit")),
                site_info.pop("latitude") * u.Unit(site_info.pop("latitude_unit")),
                site_info.pop("elevation") * u.Unit(site_info.pop("elevation_unit")),
            )
            name = site_info.pop("name")
            location.info.name = name
            aliases = [alias for alias in site_info.pop("aliases") if alias]
            if name not in aliases and name != site:
                aliases.append(name)
            location.info.meta = site_info

            reg.add_site([site] + aliases, location)

        reg._loaded_jsondb = jsondb
        return reg


def get_builtin_sites():
    jsondb = json.loads(get_pkg_data_contents("data/sites.json"))
    return SiteRegistry.from_json(jsondb)


def get_downloaded_sites(jsonurl=None):
    if jsonurl is None:
        content = get_pkg_data_contents("coordinates/sites.json", encoding="UTF-8")
    else:
        content = get_file_contents(jsonurl, encoding="UTF-8")

    jsondb = json.loads(content)
    return SiteRegistry.from_json(jsondb)
