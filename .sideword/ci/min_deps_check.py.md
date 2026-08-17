---
style: plain
---

## <module> {doc}
Fetch from conda database all available versions of the xarray dependencies and their
publication date. Compare it against requirements/py36-min-all-deps.yml to verify the
policy on obsolete dependencies is being followed. Print a pretty report :)


## POLICY_OVERRIDE#key:dask {lead}
dask < 2.9 has trouble with nan-reductions
TODO remove this special case and the matching note in installing.rst
     after January 2021.

## POLICY_OVERRIDE#key:setuptools {lead}
setuptools-scm doesn't work with setuptools < 36.7 (Nov 2017).
The conda metadata is malformed for setuptools < 38.4 (Jan 2018)
(it's missing a timestamp which prevents this tool from working).
TODO remove this special case and the matching note in installing.rst
     after July 2021.

## parse_requirements {doc}
Load requirements/py36-min-all-deps.yml

    Yield (package name, major version, minor version, [patch version])
    

## query_conda {doc}
Query the conda repository for a specific package

    Return map of {(major version, minor version): publication date}
    

## query_conda#if:pkg == "python" {lead}
Hardcoded fix to work around incorrect dates in conda

## process_pkg {doc}
Compare package version from requirements file to available versions in conda.
    Return row to build pandas dataframe:

    - package name
    - major.minor.[patch] version in requirements file
    - publication date of version in requirements file (YYYY-MM-DD)
    - major.minor version suggested by policy
    - publication date of version suggested by policy (YYYY-MM-DD)
    - status ("<", "=", "> (!)")
    
