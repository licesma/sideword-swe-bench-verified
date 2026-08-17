

import os
import re
import socket
import urllib.error
import urllib.parse
import urllib.request

from astropy import units as u
from astropy.utils import data
from astropy.utils.data import download_file, get_file_contents
from astropy.utils.state import ScienceState

from .sky_coordinate import SkyCoord

__all__ = ["get_icrs_coordinates"]


class sesame_url(ScienceState):

    _value = [
        "http://cdsweb.u-strasbg.fr/cgi-bin/nph-sesame/",
        "http://vizier.cfa.harvard.edu/viz-bin/nph-sesame/",
    ]

    @classmethod
    def validate(cls, value):
        return value


class sesame_database(ScienceState):

    _value = "all"

    @classmethod
    def validate(cls, value):
        if value not in ["all", "simbad", "ned", "vizier"]:
            raise ValueError(f"Unknown database '{value}'")
        return value


class NameResolveError(Exception):
    pass


def _parse_response(resp_data):
    pattr = re.compile(r"%J\s*([0-9\.]+)\s*([\+\-\.0-9]+)")
    matched = pattr.search(resp_data)

    if matched is None:
        return None, None
    else:
        ra, dec = matched.groups()
        return ra, dec


def get_icrs_coordinates(name, parse=False, cache=False):
    if parse:
        from . import jparser

        if jparser.search(name):
            return jparser.to_skycoord(name)
        else:
            pass

    database = sesame_database.get()
    db = database.upper()[0]

    urls = []
    domains = []
    for url in sesame_url.get():
        domain = urllib.parse.urlparse(url).netloc

        if domain not in domains:
            domains.append(domain)

            fmt_url = os.path.join(url, "{db}?{name}")
            fmt_url = fmt_url.format(name=urllib.parse.quote(name), db=db)
            urls.append(fmt_url)

    exceptions = []
    for url in urls:
        try:
            resp_data = get_file_contents(
                download_file(url, cache=cache, show_progress=False)
            )
            break
        except urllib.error.URLError as e:
            exceptions.append(e)
            continue
        except socket.timeout as e:
            e.reason = (
                "Request took longer than the allowed "
                f"{data.conf.remote_timeout:.1f} seconds"
            )
            exceptions.append(e)
            continue

    else:
        messages = [f"{url}: {e.reason}" for url, e in zip(urls, exceptions)]
        raise NameResolveError(
            "All Sesame queries failed. Unable to retrieve coordinates. See errors per"
            f" URL below: \n {os.linesep.join(messages)}"
        )

    ra, dec = _parse_response(resp_data)

    if ra is None or dec is None:
        if db == "A":
            err = f"Unable to find coordinates for name '{name}' using {url}"
        else:
            err = (
                f"Unable to find coordinates for name '{name}' in database"
                f" {database} using {url}"
            )

        raise NameResolveError(err)

    sc = SkyCoord(ra=ra, dec=dec, unit=(u.degree, u.degree), frame="icrs")
    return sc
