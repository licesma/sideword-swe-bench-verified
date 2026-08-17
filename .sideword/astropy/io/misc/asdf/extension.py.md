---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module>#import:.tags.coordinates.angle {lead}
Make sure that all tag implementations are imported by the time we create
the extension class so that _astropy_asdf_types is populated correctly. We
could do this using __init__ files, except it causes pytest import errors in
the case that asdf is not installed.

## AstropyExtension {lead}
This extension is used to register custom types that have both tags and
schemas defined by Astropy.

## AstropyAsdfExtension {lead}
This extension is used to register custom tag types that have schemas defined
by ASDF, but have tag implementations defined in astropy.
