---
style: plain
---

## <module> {doc}

Extracts the version of the PostgreSQL server.


## VERSION_RE {lead}
This reg-exp is intentionally fairly flexible here.
Needs to be able to handle stuff like:
  PostgreSQL #.#.#
  EnterpriseDB #.#
  PostgreSQL #.# beta#
  PostgreSQL #.#beta#

## _parse_version {doc}
Internal parsing method. Factored out for testing purposes.

## get_version {doc}

    Returns an integer representing the major, minor and revision number of the
    server. Format is the one used for the return value of libpq
    PQServerVersion()/``server_version`` connection attribute (available in
    newer psycopg2 versions.)

    For example, 90304 for 9.3.4. The last two digits will be 00 in the case of
    releases (e.g., 90400 for 'PostgreSQL 9.4') or in the case of beta and
    prereleases (e.g. 90100 for 'PostgreSQL 9.1beta2').

    PQServerVersion()/``server_version`` doesn't execute a query so try that
    first, then fallback to a ``SELECT version()`` query.
    
