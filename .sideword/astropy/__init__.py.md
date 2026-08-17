---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## __minimum_python_version__ {lead}
This is the same check as the one at the top of setup.py

## _is_astropy_source {doc}

    Returns whether the source for this module is directly in an astropy
    source distribution or checkout.
    

## _is_astropy_source#if:path is None {lead}
If this __init__.py file is in ./astropy/ then import is within a source
dir .astropy-root is a file distributed with the source, but that should
not installed

## _is_astropy_setup {doc}

    Returns whether we are currently being imported in the context of running
    Astropy's setup.py.
    

## <module>#try~1 {lead}
this indicates whether or not we are in astropy's setup.py

## <module>#try~1/except:NameError/assign:builtins._ASTROPY_SETUP_ {lead}
This will set the _ASTROPY_SETUP_ to True by default if
we are running Astropy's setup.py

## __version__ {lead}
TODO: Issue a warning using the logging framework

## __githash__ {lead}
TODO: Issue a warning using the logging framework

## <module>#if:'dev' in __version__ {lead}
The location of the online documentation for astropy
This location will normally point to the current released version of astropy

## _check_numpy {doc}

    Check that Numpy is installed and it is of the minimum version we
    require.
    

## _check_numpy#assign:requirement_met {lead}
Note: We could have used distutils.version for this comparison,
but it seems like overkill to import distutils at runtime.

## Conf {doc}

    Configuration parameters for `astropy`.
    

## <module>#import:.tests.runner {lead}
Create the test() function

## _initialize_astropy {lead}
if we are *not* in setup mode, import the logger and possibly populate the
configuration file with the defaults

## _initialize_astropy._rollback_import#call:_teardown_log {lead}
Now disable exception logging to avoid an annoying error in the
exception logger before we raise the import error:

## _initialize_astropy._rollback_import#for:key in list(sys.modules) {lead}
Roll back any astropy sub-modules that have been imported thus
far

## _initialize_astropy#try~1/except:ImportError/if:_is_astropy_source()/try/except:BaseException/if:not isinstance(exc, Exception) {lead}
Reraise the Exception only in case it wasn't an Exception,
for example if a "SystemExit" or "KeyboardInterrupt" was
invoked.

## _initialize_astropy#try~1/except:ImportError/if:_is_astropy_source()/else/raise {lead}
Outright broken installation; don't be nice.

## _initialize_astropy#assign:config_dir {lead}
add these here so we only need to cleanup the namespace at the end

## _rebuild_extensions#try~2 {lead}
Try re-loading module-level globals from the astropy.version module,
which may not have existed before this function ran

## _get_bibtex {lead}
Set the bibtex entry to the article referenced in CITATION

## log {lead}
Use the root logger as a dummy log before initilizing Astropy's logger

## online_help {doc}

    Search the online Astropy documentation for the given query.
    Opens the results in the default web browser.  Requires an active
    Internet connection.

    Parameters
    ----------
    query : str
        The search query.
    

## <module>#for:varname in dir() {lead}
Clean up top-level namespace--delete everything that isn't in __dir__
or is a magic attribute, and that isn't a submodule of this package

## <module>#for:varname in dir()/if:not ((varname.startswith('__') and varname.endswith('__')) or varname in __dir__ or (varname[0] != '_' and isinstance(locals()[varname], __module_type__) and locals()[varname].__name__.startswith(__name__ + '.')))/del:locals()[varname] {lead}
The last clause in the the above disjunction deserves explanation:
When using relative imports like ``from .. import config``, the
``config`` variable is automatically created in the namespace of
whatever module ``..`` resolves to (in this case astropy).  This
happens a few times just in the module setup above.  This allows
the cleanup to keep any public submodules of the astropy package
