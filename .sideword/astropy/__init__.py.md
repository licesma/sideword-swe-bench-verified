---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

Astropy is a package intended to contain core functionality and some
common tools needed for performing astronomy and astrophysics research with
Python. It also provides an index for other astronomy packages and tools for
managing them.


## _is_astropy_source {doc}

    Returns whether the source for this module is directly in an astropy
    source distribution or checkout.
    

## _is_astropy_source#if:path is None {lead}
If this __init__.py file is in ./astropy/ then import is within a source
dir .astropy-root is a file distributed with the source, but that should
not installed

## <module>#if:'dev' in __version__ {lead}
The location of the online documentation for astropy
This location will normally point to the current released version of astropy

## Conf {doc}

    Configuration parameters for `astropy`.
    

## <module>#import:.utils.state {lead}
Define a base ScienceState for configuring constants and units

## base_constants_version {doc}

    Base class for the real version-setters below
    

## base_constants_version.set {doc}

        Set the current constants value.
        

## physical_constants {doc}

    The version of physical constants to use
    

## physical_constants._value {lead}
Maintainers: update when new constants are added

## astronomical_constants {doc}

    The version of astronomical constants to use
    

## astronomical_constants._value {lead}
Maintainers: update when new constants are added

## <module>#import:.tests.runner {lead}
Create the test() function

## _initialize_astropy {lead}
if we are *not* in setup mode, import the logger and possibly populate the
configuration file with the defaults

## _initialize_astropy#try/except:ImportError/if:_is_astropy_source()/else/raise {lead}
Outright broken installation, just raise standard error

## _get_bibtex {lead}
Set the bibtex entry to the article referenced in CITATION.

## online_help {doc}

    Search the online Astropy documentation for the given query.
    Opens the results in the default web browser.  Requires an active
    Internet connection.

    Parameters
    ----------
    query : str
        The search query.
    

## <module>#for:varname in dir() {lead}
Clean up top-level namespace--delete everything that isn't in __dir_inc__
or is a magic attribute, and that isn't a submodule of this package

## <module>#for:varname in dir()/if:not ((varname.startswith('__') and varname.endswith('__')) or varname in __dir_inc__ or (varname[0] != '_' and isinstance(locals()[varname], __module_type__) and locals()[varname].__name__.startswith(__name__ + '.')))/del:locals()[varname] {lead}
The last clause in the the above disjunction deserves explanation:
When using relative imports like ``from .. import config``, the
``config`` variable is automatically created in the namespace of
whatever module ``..`` resolves to (in this case astropy).  This
happens a few times just in the module setup above.  This allows
the cleanup to keep any public submodules of the astropy package
