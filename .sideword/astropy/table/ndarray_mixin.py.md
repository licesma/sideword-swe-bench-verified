---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## NdarrayMixinInfo._represent_as_dict {doc}
Represent Column as a dict that can be serialized.

## NdarrayMixinInfo._construct_from_dict {doc}
Construct Column from ``map``.

## NdarrayMixin {doc}

    Mixin column class to allow storage of arbitrary numpy
    ndarrays within a Table.  This is a subclass of numpy.ndarray
    and has the same initialization options as ``np.array()``.
    

## NdarrayMixin.__array_finalize__#if:'info' in getattr(obj, '__dict__', ()) {lead}
Self was created from template (e.g. obj[slice] or (obj * 2))
or viewcast e.g. obj.view(Column).  In either case we want to
init Column attributes for self from obj if possible.

## NdarrayMixin.__reduce__#param:self {post}
patch to pickle NdArrayMixin objects (ndarray subclasses), see
http://www.mail-archive.com/numpy-discussion@scipy.org/msg02446.html

## NdarrayMixin.__setstate__#param:self {post}
patch to unpickle NdarrayMixin objects (ndarray subclasses), see
http://www.mail-archive.com/numpy-discussion@scipy.org/msg02446.html
