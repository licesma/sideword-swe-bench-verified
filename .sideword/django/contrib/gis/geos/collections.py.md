---
style: plain
---

## <module> {doc}

 This module houses the Geometry Collection objects:
 GeometryCollection, MultiPoint, MultiLineString, and MultiPolygon


## GeometryCollection.__init__ {doc}
Initializes a Geometry Collection from a sequence of Geometry objects.

## GeometryCollection.__init__#if:len(args) == 1 {lead}
Checking the arguments

## GeometryCollection.__init__#if:len(args) == 1/if:isinstance(args[0], (tuple, list)) {lead}
If only one geometry provided or a list of geometries is provided
 in the first argument.

## GeometryCollection.__init__#call:self._check_allowed {lead}
Ensuring that only the permitted geometries are allowed in this collection
this is moved to list mixin super class

## GeometryCollection.__init__#assign:collection {lead}
Creating the geometry pointer array.

## GeometryCollection.__iter__ {doc}
Iterates over each Geometry in the Collection.

## GeometryCollection.__len__ {doc}
Returns the number of geometries in this Collection.

## GeometryCollection._create_collection {lead}
\### Methods for compatibility with ListMixin ###

## GeometryCollection._create_collection#assign:geoms {lead}
Creating the geometry pointer array.

## GeometryCollection._create_collection#for:i, g in enumerate(items)/assign:geoms[i] {lead}
this is a little sloppy, but makes life easier
allow GEOSGeometry types (python wrappers) or pointer types

## GeometryCollection._get_single_external {doc}
Returns the Geometry from this Collection at the given index (0-based).

## GeometryCollection._get_single_external#return {lead}
Checking the index and returning the corresponding GEOS geometry.

## GeometryCollection._set_list {doc}
Create a new collection, and destroy the contents of the previous pointer.

## GeometryCollection.kml {doc}
Returns the KML for this Geometry Collection.

## GeometryCollection.tuple {doc}
Returns a tuple of all the coordinates in this Geometry Collection

## MultiPoint {lead}
MultiPoint, MultiLineString, and MultiPolygon class definitions.

## MultiPolygon.cascaded_union {doc}
Returns a cascaded union of this MultiPolygon.

## <module>#assign:GeometryCollection._allowed {lead}
Setting the allowed types here since GeometryCollection is defined before
its subclasses.
