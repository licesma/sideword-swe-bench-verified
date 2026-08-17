---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}
Functions related to Python runtime introspection.

## resolve_name#if:len(parts) == 1/assign:cursor {lead}
No dots in the name--just a straight up module import

## minversion#try/except:ImportError/assign:expr {lead}
LooseVersion raises a TypeError when strings like dev, rc1 are part
of the version number. Match the dotted numbers only. Regex taken
from PEP440, https://www.python.org/dev/peps/pep-0440/, Appendix B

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
