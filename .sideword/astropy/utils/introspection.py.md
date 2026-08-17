---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}
Functions related to Python runtime introspection.

## packages_distributions {doc}

        Return a mapping of top-level packages to their distributions.
        Note: copied from https://github.com/python/importlib_metadata/pull/287
        

## resolve_name#if:len(parts) == 1/assign:cursor {lead}
No dots in the name--just a straight up module import

## minversion#if:module_version is None/try/except:metadata.PackageNotFoundError/assign:dist_names {lead}
Maybe the distribution name is different from package name.
Calling packages_distributions is costly so we do it only
if necessary, as only a few packages don't have the same
distribution name.

## _get_module_from_frame {doc}
Uses inspect.getmodule() to get the module that the current frame's
    code is running in.

    However, this does not work reliably for code imported from a zip file,
    so this provides a fallback mechanism for that case which is less
    reliable in general, but more reliable than inspect.getmodule() for this
    particular case.
    

## _get_module_from_frame#if:'__file__' in frm.f_globals and '__name__' in frm.f_globals {lead}
Check to see if we're importing from a bundle file. First ensure that
__file__ is available in globals; this is cheap to check to bail out
immediately if this fails

## _get_module_from_frame#if:'__file__' in frm.f_globals and '__name__' in frm.f_globals/if:filename[-4:].lower() in ('.pyc', '.pyo') {lead}
Using __file__ from the frame's globals and getting it into the form
of an absolute path name with .py at the end works pretty well for
looking up the module using the same means as inspect.getmodule

## _get_module_from_frame#if:'__file__' in frm.f_globals and '__name__' in frm.f_globals/if:filename.lower() in inspect.modulesbyfile {lead}
On Windows, inspect.modulesbyfile appears to have filenames stored
in lowercase, so we check for this case too.

## _get_module_from_frame#return {lead}
Otherwise there are still some even trickier things that might be possible
to track down the module, but we'll leave those out unless we find a case
where it's really necessary.  So return None if the module is not found.

## find_mod_objs {doc}
 Returns all the public attributes of a module referenced by name.

    .. note::
        The returned list *not* include subpackages or modules of
        ``modname``, nor does it include private attributes (those that
        begin with '_' or are not in `__all__`).

    Parameters
    ----------
    modname : str
        The name of the module to search.
    onlylocals : bool or list of str
        If `True`, only attributes that are either members of ``modname`` OR
        one of its modules or subpackages will be included. If it is a list
        of strings, those specify the possible packages that will be
        considered "local".

    Returns
    -------
    localnames : list of str
        A list of the names of the attributes as they are named in the
        module ``modname`` .
    fqnames : list of str
        A list of the full qualified names of the attributes (e.g.,
        ``astropy.utils.introspection.find_mod_objs``). For attributes that are
        simple variables, this is based on the local name, but for functions or
        classes it can be different if they are actually defined elsewhere and
        just referenced in ``modname``.
    objs : list of objects
        A list of the actual attributes themselves (in the same order as
        the other arguments)

    

## find_mod_objs#assign:ismodule {lead}
filter out modules and pull the names and objs out

## find_mod_objs#assign:fqnames {lead}
fully qualified names can be determined from the object's module

## isinstancemethod {lead}
Note: I would have preferred call this is_instancemethod, but this naming is
for consistency with other functions in the `inspect` module

## _isinstancemethod#assign:name {lead}
Unfortunately it seems the easiest way to get to the original
staticmethod object is to look in the class's __dict__, though we
also need to look up the MRO in case the method is not in the given
class's dict

## _isinstancemethod#for:basecls in cls.mro() {trail}
This includes cls

## _isinstancemethod#raise:AttributeError {lead}
This shouldn't happen, though this is the most sensible response if
it does.
