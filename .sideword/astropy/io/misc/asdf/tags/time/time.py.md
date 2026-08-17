---
style: plain
---

## <module>#import:numpy {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## TimeType.to_tree#if:node.location is not None/if:cls.version == '1.0.0' {lead}
Preserve backwards compatibility for writing the old schema
This allows WCS to test backwards compatibility with old frames
This code does get tested in CI, but we don't run a coverage test

## TimeType.to_tree#if:node.location is not None/if:cls.version == '1.0.0'/else/assign:d['location']/key:x {lead}
It seems like EarthLocations can be represented either in
terms of Cartesian coordinates or latitude and longitude, so
we rather arbitrarily choose the former for our representation

## TimeType.from_tree#if:location is not None/for:comp in ['x', 'y', 'z'] {lead}
This ensures that we can read the v.1.0.0 schema and convert it
to the new EarthLocation object, which expects Quantity components
