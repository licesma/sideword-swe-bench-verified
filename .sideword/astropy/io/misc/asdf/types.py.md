---
style: plain
---

## <module>#import:warnings {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## _TYPE_BASE_CLASS_NAMES {lead}
Names of AstropyType or AstropyAsdfType subclasses that are base classes
and aren't used directly for serialization.

## AstropyTypeMeta {doc}

    Keeps track of `AstropyType` subclasses that are created so that they can
    be stored automatically by astropy extensions for ASDF.
    

## AstropyTypeMeta.__new__#if:cls.__name__ not in _TYPE_BASE_CLASS_NAMES {lead}
Classes using this metaclass are automatically added to the list of
astropy extensions

## AstropyType {doc}

        This class represents types that have schemas and tags that are defined by
        Astropy.

        IMPORTANT: This parent class should **not** be used for types that have
        schemas that are defined by the ASDF standard.
        

## AstropyAsdfType {doc}

        This class represents types that have schemas that are defined in the ASDF
        standard, but have tags that are implemented within astropy.

        IMPORTANT: This parent class should **not** be used for types that also
        have schemas that are defined by astropy.
        
