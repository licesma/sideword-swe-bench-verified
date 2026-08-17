---
style: sphinx
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

This module contains helper functions and classes for handling metadata.


## common_dtype {doc}

    Use numpy to find the common dtype for a list of ndarrays.

    Only allow arrays within the following fundamental numpy data types:
    ``np.bool_``, ``np.object_``, ``np.number``, ``np.character``, ``np.void``

    Parameters
    ----------
    arrs : list of ndarray
        Arrays for which to find the common dtype

    Returns
    -------
    dtype_str : str
        String representation of dytpe (dtype ``str`` attribute)
    

## common_dtype#if:len(uniq_types) > 1/assign:incompat_types {lead}
Embed into the exception the actual list of incompatible types.

## common_dtype#for:i, arr in enumerate(arrs) {lead}
For string-type arrays need to explicitly fill in non-zero
values or the final arr_common = .. step is unpredictable.

## MergeStrategyMeta {doc}

    Metaclass that registers MergeStrategy subclasses into the
    MERGE_STRATEGIES registry.
    

## MergeStrategyMeta.__new__#if:'merge' in members and isinstance(members['merge'], classmethod) {lead}
Wrap ``merge`` classmethod to catch any exception and re-raise as
MergeConflictError.

## MergeStrategyMeta.__new__#if:'types' in members {lead}
Register merging class (except for base MergeStrategy class)

## MergeStrategy.enabled {lead}
Set ``enabled = True`` to globally enable applying this merge strategy.
This is not generally recommended.

## MergeStrategy.enabled {post}
types = [(left_types, right_types), ...]

## MergePlus {doc}

    Merge ``left`` and ``right`` objects using the plus operator.  This
    merge strategy is globally enabled by default.
    

## MergeNpConcatenate {doc}

    Merge ``left`` and ``right`` objects using np.concatenate.  This
    merge strategy is globally enabled by default.

    This will upcast a list or tuple to np.ndarray and the output is
    always ndarray.
    

## MergeNpConcatenate.merge#call:common_dtype/arg:[left, right]/item:left {trail}
Ensure left and right have compatible dtype

## merge {doc}

    Merge the ``left`` and ``right`` metadata objects.

    This is a simplistic and limited implementation at this point.
    

## merge#for:key, val in right.items()/if:key not in out {lead}
If no conflict then insert val into out dict and continue

## merge#for:key, val in right.items()/if:_both_isinstance(left[key], right[key], dict) {lead}
There is a conflict that must be resolved

## merge#for:key, val in right.items()/if:_both_isinstance(left[key], right[key], dict)/else/try/except:MergeConflictError/if:left[key] is None {lead}
Pick the metadata item that is not None, or they are both not
None, then if they are equal, there is no conflict, and if
they are different, there is a conflict and we pick the one
on the right (or raise an error).

## merge#for:key, val in right.items()/if:_both_isinstance(left[key], right[key], dict)/else/try/except:MergeConflictError/if:left[key] is None/assign:out[key] {lead}
This may not seem necessary since out[key] gets set to
right[key], but not all objects support != which is
needed for one of the if clauses.

## MetaData {doc}

    A descriptor for classes that have a ``meta`` property.

    This can be set to any valid `~collections.abc.Mapping`.

    Parameters
    ----------
    doc : `str`, optional
        Documentation for the attribute of the class.
        Default is ``""``.

        .. versionadded:: 1.2

    copy : `bool`, optional
        If ``True`` the the value is deepcopied before setting, otherwise it
        is saved as reference.
        Default is ``True``.

        .. versionadded:: 1.2
    

## MetaAttribute {doc}

    Descriptor to define custom attribute which gets stored in the object
    ``meta`` dict and can have a defined default.

    This descriptor is intended to provide a convenient way to add attributes
    to a subclass of a complex class such as ``Table`` or ``NDData``.

    This requires that the object has an attribute ``meta`` which is a
    dict-like object.  The value of the MetaAttribute will be stored in a
    new dict meta['__attributes__'] that is created when required.

    Classes that define MetaAttributes are encouraged to support initializing
    the attributes via the class ``__init__``.  For example::

        for attr in list(kwargs):
            descr = getattr(self.__class__, attr, None)
            if isinstance(descr, MetaAttribute):
                setattr(self, attr, kwargs.pop(attr))

    The name of a ``MetaAttribute`` cannot be the same as any of the following:

    - Keyword argument in the owner class ``__init__``
    - Method or attribute of the "parent class", where the parent class is
      taken to be ``owner.__mro__[1]``.

    :param default: default value

    

## MetaAttribute.__get__#if:instance is None {lead}
When called without an instance, return self to allow access
to descriptor attributes.

## MetaAttribute.__get__#if:self.default is None and self.name not in instance.meta.get('__attributes__', {}) {lead}
If default is None and value has not been set already then return None
without doing touching meta['__attributes__'] at all. This helps e.g.
with the Table._hidden_columns attribute so it doesn't auto-create
meta['__attributes__'] always.

## MetaAttribute.__get__#assign:attributes {lead}
Get the __attributes__ dict and create if not there already.

## MetaAttribute.__get__#try/except:KeyError/assign:value {lead}
Return either specified default or None

## MetaAttribute.__set__#assign:attributes {lead}
Get the __attributes__ dict and create if not there already.

## MetaAttribute.__delete__#if:'__attributes__' in instance.meta {lead}
Remove this attribute from meta['__attributes__'] if it exists.

## MetaAttribute.__delete__#if:'__attributes__' in instance.meta/if:not attrs {lead}
If this was the last attribute then remove the meta key as well

## MetaAttribute.__set_name__#if:name in params or hasattr(owner.__mro__[1], name) {lead}
Reject names from existing params or best guess at parent class
