---
style: plain
---

## <module> {doc}

 This module houses the Geometry Collection objects:
 GeometryCollection, MultiPoint, MultiLineString, and MultiPolygon


## GeometryCollection.__init__ {doc}
Initialize a Geometry Collection from a sequence of Geometry objects.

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
Iterate over each Geometry in the Collection.

## GeometryCollection.__len__ {doc}
Return the number of geometries in this Collection.

## GeometryCollection._create_collection {lead}
\### Methods for compatibility with ListMixin ###

## GeometryCollection._create_collection#assign:geoms {lead~1}
Creating the geometry pointer array.

## GeometryCollection._create_collection#assign:geoms {lead~2}
this is a little sloppy, but makes life easier
allow GEOSGeometry types (python wrappers) or pointer types

## GeometryCollection._get_single_external {doc}
Return the Geometry from this Collection at the given index (0-based).

## GeometryCollection._get_single_external#return {lead}
Checking the index and returning the corresponding GEOS geometry.

## GeometryCollection._set_list {doc}
Create a new collection, and destroy the contents of the previous pointer.

## GeometryCollection.kml {doc}
Return the KML for this Geometry Collection.

## GeometryCollection.tuple {doc}
Return a tuple of all the coordinates in this Geometry Collection

## MultiPoint {lead}
MultiPoint, MultiLineString, and MultiPolygon class definitions.

## <module>#assign:GeometryCollection._allowed {lead}
Setting the allowed types here since GeometryCollection is defined before
its subclasses.
