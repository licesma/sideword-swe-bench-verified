---
style: plain
---

## <module>#import:numpy {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## TableType {doc}

    This class defines to_tree and from_tree methods that are used by both the
    AstropyTableType and the AsdfTableType defined below. The behavior is
    differentiated by the ``_compat`` class attribute. When ``_compat==True``,
    the behavior will conform to the table schema defined by the ASDF Standard.
    Otherwise, the behavior will conform to the custom table schema defined by
    Astropy.
    

## TableType.from_tree#assign:meta {lead}
This is getting meta, guys

## TableType.from_tree#if:cls._compat {lead}
This enables us to support files that use the table definition from
the ASDF Standard, rather than the custom one that Astropy defines.

## TableType.to_tree#if:not cls._compat {lead}
Files that use the table definition from the ASDF Standard (instead
of the one defined by Astropy) will not contain these fields

## AstropyTableType {doc}

    This tag class reads and writes tables that conform to the custom schema
    that is defined by Astropy (in contrast to the one that is defined by the
    ASDF Standard). The primary reason for differentiating is to enable the
    support of Astropy mixin columns, which are not supported by the ASDF
    Standard.
    

## AsdfTableType {doc}

    This tag class allows Astropy to read (and write) ASDF files that use the
    table definition that is provided by the ASDF Standard (instead of the
    custom one defined by Astropy). This is important to maintain for
    cross-compatibility.
    
