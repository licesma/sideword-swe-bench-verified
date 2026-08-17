---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}
 This module contains functions to determine where configuration and
data/cache files used by Astropy should be placed.


## _find_home {doc}
Locates and return the home directory (or best approximation) on this
    system.

    Raises
    ------
    OSError
        If the home directory cannot be located - usually means you are running
        Astropy on some obscure platform that doesn't have standard home
        directories.
    

## _find_home#try/except:Exception/if:os.name == 'posix' {lead}
Linux, Unix, AIX, OS X

## _find_home#try/except:Exception/if:os.name == 'posix'/elif:os.name == 'nt' {trail}
This is for all modern Windows (NT or after)

## _find_home#try/except:Exception/if:os.name == 'posix'/elif:os.name == 'nt'/if:'MSYSTEM' in os.environ and os.environ.get('HOME')/assign:homedir {lead}
Likely using an msys shell; use whatever it is using for its
$HOME directory

## _find_home#try/except:Exception/if:os.name == 'posix'/elif:os.name == 'nt'/if:'MSYSTEM' in os.environ and os.environ.get('HOME')/elif:'HOMEDRIVE' in os.environ and 'HOMEPATH' in os.environ {lead}
See if there's a local home

## _find_home#try/except:Exception/if:os.name == 'posix'/elif:os.name == 'nt'/if:'MSYSTEM' in os.environ and os.environ.get('HOME')/elif:'USERPROFILE' in os.environ {lead}
Maybe a user profile?

## _find_home#try/except:Exception/if:os.name == 'posix'/elif:os.name == 'nt'/if:'MSYSTEM' in os.environ and os.environ.get('HOME')/else/try/except:Exception/if:'HOME' in os.environ {lead}
As a final possible resort, see if HOME is present

## _find_home#try/except:Exception/if:os.name == 'posix'/else/if:'HOME' in os.environ {lead}
for other platforms, try HOME, although it probably isn't there

## get_config_dir {doc}

    Determines the package configuration directory name and creates the
    directory if it doesn't exist.

    This directory is typically ``$HOME/.astropy/config``, but if the
    XDG_CONFIG_HOME environment variable is set and the
    ``$XDG_CONFIG_HOME/astropy`` directory exists, it will be that directory.
    If neither exists, the former will be created and symlinked to the latter.

    Parameters
    ----------
    rootname : str
        Name of the root configuration directory. For example, if ``rootname =
        'pkgname'``, the configuration directory would be ``<home>/.pkgname/``
        rather than ``<home>/.astropy`` (depending on platform).

    Returns
    -------
    configdir : str
        The absolute path to the configuration directory.

    

## get_config_dir#assign:linkto {lead}
symlink will be set to this if the directory is created

## get_config_dir#if:set_temp_config._temp_path is not None {lead}
If using set_temp_config, that overrides all

## get_config_dir#assign:xch {lead}
first look for XDG_CONFIG_HOME

## get_cache_dir {doc}

    Determines the Astropy cache directory name and creates the directory if it
    doesn't exist.

    This directory is typically ``$HOME/.astropy/cache``, but if the
    XDG_CACHE_HOME environment variable is set and the
    ``$XDG_CACHE_HOME/astropy`` directory exists, it will be that directory.
    If neither exists, the former will be created and symlinked to the latter.

    Parameters
    ----------
    rootname : str
        Name of the root cache directory. For example, if
        ``rootname = 'pkgname'``, the cache directory will be
        ``<cache>/.pkgname/``.

    Returns
    -------
    cachedir : str
        The absolute path to the cache directory.

    

## get_cache_dir#assign:linkto {lead}
symlink will be set to this if the directory is created

## get_cache_dir#if:set_temp_cache._temp_path is not None {lead}
If using set_temp_cache, that overrides all

## get_cache_dir#assign:xch {lead}
first look for XDG_CACHE_HOME

## _SetTempPath.__call__ {doc}
Implements use as a decorator.

## set_temp_config {doc}

    Context manager to set a temporary path for the Astropy config, primarily
    for use with testing.

    If the path set by this context manager does not already exist it will be
    created, if possible.

    This may also be used as a decorator on a function to set the config path
    just within that function.

    Parameters
    ----------

    path : str, optional
        The directory (which must exist) in which to find the Astropy config
        files, or create them if they do not already exist.  If None, this
        restores the config path to the user's default config path as returned
        by `get_config_dir` as though this context manager were not in effect
        (this is useful for testing).  In this case the ``delete`` argument is
        always ignored.

    delete : bool, optional
        If True, cleans up the temporary directory after exiting the temp
        context (default: False).
    

## set_temp_config.__enter__#import:.configuration {lead}
Special case for the config case, where we need to reset all the
cached config objects.  We do keep the cache, since some of it
may have been set programmatically rather than be stored in the
config file (e.g., iers.conf.auto_download=False for our tests).

## set_temp_cache {doc}

    Context manager to set a temporary path for the Astropy download cache,
    primarily for use with testing (though there may be other applications
    for setting a different cache directory, for example to switch to a cache
    dedicated to large files).

    If the path set by this context manager does not already exist it will be
    created, if possible.

    This may also be used as a decorator on a function to set the cache path
    just within that function.

    Parameters
    ----------

    path : str
        The directory (which must exist) in which to find the Astropy cache
        files, or create them if they do not already exist.  If None, this
        restores the cache path to the user's default cache path as returned
        by `get_cache_dir` as though this context manager were not in effect
        (this is useful for testing).  In this case the ``delete`` argument is
        always ignored.

    delete : bool, optional
        If True, cleans up the temporary directory after exiting the temp
        context (default: False).
    

## _find_or_create_root_dir#if:not os.path.exists(maindir)/if:not os.path.exists(innerdir) {lead}
first create .astropy dir if needed
