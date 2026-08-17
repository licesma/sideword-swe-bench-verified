---
style: plain
---

## <module> {doc}

 This module contains the 'base' GEOSGeometry object -- all GEOS Geometries
 inherit from this object.


## GEOSGeometry {doc}
A class that, generally, encapsulates a GEOS geometry.

## GEOSGeometry.has_cs {trail}
Only Point, LineString, LinearRing have coordinate sequences

## GEOSGeometry.__init__ {doc}

        The base constructor for GEOS geometry objects, and may take the
        following inputs:

         * strings:
            - WKT
            - HEXEWKB (a PostGIS-specific canonical form)
            - GeoJSON (requires GDAL)
         * buffer:
            - WKB

        The `srid` keyword is used to specify the Source Reference Identifier
        (SRID) number for this Geometry.  If not set, the SRID will be None.
        

## GEOSGeometry.__init__#if:isinstance(geo_input, six.string_types)/if:wkt_m/if:wkt_m.group('srid') {lead}
Handling WKT input.

## GEOSGeometry.__init__#if:isinstance(geo_input, six.string_types)/if:wkt_m/elif:hex_regex.match(geo_input)/assign:g {lead}
Handling HEXEWKB input.

## GEOSGeometry.__init__#if:isinstance(geo_input, six.string_types)/if:wkt_m/elif:json_regex.match(geo_input)/assign:g {lead}
Handling GeoJSON input.

## GEOSGeometry.__init__#if:isinstance(geo_input, six.string_types)/elif:isinstance(geo_input, GEOM_PTR)/assign:g {lead}
When the input is a pointer to a geometry (GEOM_PTR).

## GEOSGeometry.__init__#if:isinstance(geo_input, six.string_types)/elif:isinstance(geo_input, six.memoryview)/assign:g {lead}
When the input is a buffer (WKB).

## GEOSGeometry.__init__#if:isinstance(geo_input, six.string_types)/else/raise:TypeError {lead}
Invalid geometry type.

## GEOSGeometry.ptr {lead}
Setting the pointer object with a valid pointer.

## GEOSGeometry.__init__#call:self._post_init {lead}
Post-initialization setup.

## GEOSGeometry._post_init {doc}
Helper routine for performing post-initialization setup.

## GEOSGeometry._post_init#if:srid and isinstance(srid, int) {lead}
Setting the SRID, if given.

## GEOSGeometry._post_init#if:GEOSGeometry._GEOS_CLASSES is None {lead}
Setting the class type (e.g., Point, Polygon, etc.)

## GEOSGeometry._post_init#if:GEOSGeometry._GEOS_CLASSES is None/import:.linestring {lead}
Lazy-loaded variable to avoid import conflicts with GEOSGeometry.

## GEOSGeometry._post_init#call:self._set_cs {lead}
Setting the coordinate sequence for the geometry (will be None on
geometries that do not have coordinate sequences)

## GEOSGeometry.__del__ {doc}

        Destroys this Geometry; in other words, frees the memory used by the
        GEOS C++ object.
        

## GEOSGeometry.__del__#try/except:(AttributeError, TypeError)/pass {trail}
Some part might already have been garbage collected

## GEOSGeometry.__copy__ {doc}

        Returns a clone because the copy of a GEOSGeometry may contain an
        invalid pointer location if the original is garbage collected.
        

## GEOSGeometry.__deepcopy__ {doc}

        The `deepcopy` routine is used by the `Node` class of django.utils.tree;
        thus, the protocol routine needs to be implemented to return correct
        copies (clones) of these GEOS objects, which use C pointers.
        

## GEOSGeometry.__str__ {doc}
EWKT is used for the string representation.

## GEOSGeometry.__repr__ {doc}
Short-hand representation because WKT may be very large.

## GEOSGeometry.__getstate__ {lead}
Pickling support

## GEOSGeometry.__getstate__#return {lead}
The pickled state is simply a tuple of the WKB (in string form)
and the SRID.

## GEOSGeometry.__setstate__#assign:wkb, srid {lead}
Instantiating from the tuple state that was pickled.

## GEOSGeometry.__eq__ {lead}
Comparison operators

## GEOSGeometry.__eq__ {doc}

        Equivalence testing, a Geometry may be compared with another Geometry
        or a WKT representation.
        

## GEOSGeometry.__ne__ {doc}
The not equals operator.

## GEOSGeometry.__or__ {lead}
\### Geometry set-like operations ###
Thanks to Sean Gillies for inspiration:
 http://lists.gispython.org/pipermail/community/2007-July/001034.html
g = g1 | g2

## GEOSGeometry.__or__ {doc}
Returns the union of this Geometry and the other.

## GEOSGeometry.__and__ {lead}
g = g1 & g2

## GEOSGeometry.__and__ {doc}
Returns the intersection of this Geometry and the other.

## GEOSGeometry.__sub__ {lead}
g = g1 - g2

## GEOSGeometry.__sub__ {doc}
Return the difference this Geometry and the other.

## GEOSGeometry.__xor__ {lead}
g = g1 ^ g2

## GEOSGeometry.__xor__ {doc}
Return the symmetric difference of this Geometry and the other.

## GEOSGeometry._set_cs {lead}
\#### Coordinate Sequence Routines ####

## GEOSGeometry._set_cs {doc}
Sets the coordinate sequence for this Geometry.

## GEOSGeometry.coord_seq {doc}
Returns a clone of the coordinate sequence for this Geometry.

## GEOSGeometry.geom_type#decorator:property {lead}
\#### Geometry Info ####

## GEOSGeometry.geom_type {doc}
Returns a string representing the Geometry type, e.g. 'Polygon'

## GEOSGeometry.geom_typeid {doc}
Returns an integer representing the Geometry type.

## GEOSGeometry.num_geom {doc}
Returns the number of geometries in the Geometry.

## GEOSGeometry.num_coords {doc}
Returns the number of coordinates in the Geometry.

## GEOSGeometry.num_points {doc}
Returns the number points, or coordinates, in the Geometry.

## GEOSGeometry.dims {doc}
Returns the dimension of this Geometry (0=point, 1=line, 2=surface).

## GEOSGeometry.normalize {doc}
Converts this Geometry to normal form (or canonical form).

## GEOSGeometry.empty#decorator:property {lead}
\#### Unary predicates ####

## GEOSGeometry.empty {doc}

        Returns a boolean indicating whether the set of points in this Geometry
        are empty.
        

## GEOSGeometry.hasz {doc}
Returns whether the geometry has a 3D dimension.

## GEOSGeometry.ring {doc}
Returns whether or not the geometry is a ring.

## GEOSGeometry.simple {doc}
Returns false if the Geometry not simple.

## GEOSGeometry.valid {doc}
This property tests the validity of this Geometry.

## GEOSGeometry.valid_reason {doc}

        Returns a string containing the reason for any invalidity.
        

## GEOSGeometry.contains {lead}
\#### Binary predicates. ####

## GEOSGeometry.contains {doc}
Returns true if other.within(this) returns true.

## GEOSGeometry.covers {doc}

        Return True if the DE-9IM Intersection Matrix for the two geometries is
        T*****FF*, *T****FF*, ***T**FF*, or ****T*FF*. If either geometry is
        empty, return False.
        

## GEOSGeometry.crosses {doc}

        Returns true if the DE-9IM intersection matrix for the two Geometries
        is T*T****** (for a point and a curve,a point and an area or a line and
        an area) 0******** (for two curves).
        

## GEOSGeometry.disjoint {doc}

        Returns true if the DE-9IM intersection matrix for the two Geometries
        is FF*FF****.
        

## GEOSGeometry.equals {doc}

        Returns true if the DE-9IM intersection matrix for the two Geometries
        is T*F**FFF*.
        

## GEOSGeometry.equals_exact {doc}

        Returns true if the two Geometries are exactly equal, up to a
        specified tolerance.
        

## GEOSGeometry.intersects {doc}
Returns true if disjoint returns false.

## GEOSGeometry.overlaps {doc}

        Returns true if the DE-9IM intersection matrix for the two Geometries
        is T*T***T** (for two points or two surfaces) 1*T***T** (for two curves).
        

## GEOSGeometry.relate_pattern {doc}

        Returns true if the elements in the DE-9IM intersection matrix for the
        two Geometries match the elements in pattern.
        

## GEOSGeometry.touches {doc}

        Returns true if the DE-9IM intersection matrix for the two Geometries
        is FT*******, F**T***** or F***T****.
        

## GEOSGeometry.within {doc}

        Returns true if the DE-9IM intersection matrix for the two Geometries
        is T*F**F***.
        

## GEOSGeometry.srid~1#decorator:property {lead}
\#### SRID Routines ####

## GEOSGeometry.srid~1 {doc}
Gets the SRID for the geometry, returns None if no SRID is set.

## GEOSGeometry.srid~2 {doc}
Sets the SRID for the geometry.

## GEOSGeometry.ewkt#decorator:property {lead}
\#### Output Routines ####

## GEOSGeometry.ewkt {doc}

        Returns the EWKT (SRID + WKT) of the Geometry.
        

## GEOSGeometry.wkt {doc}
Returns the WKT (Well-Known Text) representation of this Geometry.

## GEOSGeometry.hex {doc}

        Returns the WKB of this Geometry in hexadecimal form.  Please note
        that the SRID is not included in this representation because it is not
        a part of the OGC specification (use the `hexewkb` property instead).
        

## GEOSGeometry.hex#return {lead}
A possible faster, all-python, implementation:
 str(self.wkb).encode('hex')

## GEOSGeometry.hexewkb {doc}

        Returns the EWKB of this Geometry in hexadecimal form.  This is an
        extension of the WKB specification that includes SRID value that are
        a part of this geometry.
        

## GEOSGeometry.json {doc}

        Returns GeoJSON representation of this Geometry.
        

## GEOSGeometry.wkb {doc}

        Returns the WKB (Well-Known Binary) representation of this Geometry
        as a Python buffer.  SRID and Z values are not included, use the
        `ewkb` property instead.
        

## GEOSGeometry.ewkb {doc}

        Return the EWKB representation of this Geometry as a Python buffer.
        This is an extension of the WKB specification that includes any SRID
        value that are a part of this geometry.
        

## GEOSGeometry.kml {doc}
Returns the KML representation of this Geometry.

## GEOSGeometry.prepared {doc}

        Returns a PreparedGeometry corresponding to this geometry -- it is
        optimized for the contains, intersects, and covers operations.
        

## GEOSGeometry.ogr#decorator:property {lead}
\#### GDAL-specific output routines ####

## GEOSGeometry.ogr {doc}
Returns the OGR Geometry for this Geometry.

## GEOSGeometry.srs {doc}
Returns the OSR SpatialReference for SRID of this Geometry.

## GEOSGeometry.crs {doc}
Alias for `srs` property.

## GEOSGeometry.transform {doc}

        Requires GDAL. Transforms the geometry according to the given
        transformation object, which may be an integer SRID, and WKT or
        PROJ.4 string. By default, the geometry is transformed in-place and
        nothing is returned. However if the `clone` keyword is set, then this
        geometry will not be modified and a transformed clone will be returned
        instead.
        

## GEOSGeometry.transform#if:ct == srid/if:clone {lead}
short-circuit where source & dest SRIDs match

## GEOSGeometry.transform#if:isinstance(ct, gdal.CoordTransform)/assign:srid {lead}
We don't care about SRID because CoordTransform presupposes
source SRS.

## GEOSGeometry.transform#assign:g {lead}
Creating an OGR Geometry, which is then transformed.

## GEOSGeometry.transform#assign:ptr {lead}
Getting a new GEOS pointer

## GEOSGeometry.transform#if:clone/return {lead}
User wants a cloned transformed geometry returned.

## GEOSGeometry.transform#if:ptr/call:capi.destroy_geom {lead}
Reassigning pointer, and performing post-initialization setup
again due to the reassignment.

## GEOSGeometry._topology {lead}
\#### Topology Routines ####

## GEOSGeometry._topology {doc}
Helper routine to return Geometry from the given pointer.

## GEOSGeometry.boundary {doc}
Returns the boundary as a newly allocated Geometry object.

## GEOSGeometry.buffer {doc}

        Returns a geometry that represents all points whose distance from this
        Geometry is less than or equal to distance. Calculations are in the
        Spatial Reference System of this Geometry. The optional third parameter sets
        the number of segment used to approximate a quarter circle (defaults to 8).
        (Text from PostGIS documentation at ch. 6.1.3)
        

## GEOSGeometry.centroid {doc}

        The centroid is equal to the centroid of the set of component Geometries
        of highest dimension (since the lower-dimension geometries contribute zero
        "weight" to the centroid).
        

## GEOSGeometry.convex_hull {doc}

        Returns the smallest convex Polygon that contains all the points
        in the Geometry.
        

## GEOSGeometry.difference {doc}

        Returns a Geometry representing the points making up this Geometry
        that do not make up other.
        

## GEOSGeometry.envelope {doc}
Return the envelope for this geometry (a polygon).

## GEOSGeometry.intersection {doc}
Returns a Geometry representing the points shared by this Geometry and other.

## GEOSGeometry.point_on_surface {doc}
Computes an interior point of this Geometry.

## GEOSGeometry.relate {doc}
Returns the DE-9IM intersection matrix for this Geometry and the other.

## GEOSGeometry.simplify {doc}

        Returns the Geometry, simplified using the Douglas-Peucker algorithm
        to the specified tolerance (higher tolerance => less points).  If no
        tolerance provided, defaults to 0.

        By default, this function does not preserve topology - e.g. polygons can
        be split, collapse to lines or disappear holes can be created or
        disappear, and lines can cross. By specifying preserve_topology=True,
        the result will have the same dimension and number of components as the
        input. This is significantly slower.
        

## GEOSGeometry.sym_difference {doc}

        Returns a set combining the points in this Geometry not in other,
        and the points in other not in this Geometry.
        

## GEOSGeometry.unary_union {doc}
Return the union of all the elements of this geometry.

## GEOSGeometry.union {doc}
Returns a Geometry representing all the points in this Geometry and other.

## GEOSGeometry.area#decorator:property {lead}
\#### Other Routines ####

## GEOSGeometry.area {doc}
Returns the area of the Geometry.

## GEOSGeometry.distance {doc}

        Returns the distance between the closest points on this Geometry
        and the other. Units will be in those of the coordinate system of
        the Geometry.
        

## GEOSGeometry.extent {doc}

        Returns the extent of this geometry as a 4-tuple, consisting of
        (xmin, ymin, xmax, ymax).
        

## GEOSGeometry.length {doc}

        Returns the length of this Geometry (e.g., 0 for point, or the
        circumference of a Polygon).
        

## GEOSGeometry.clone {doc}
Clones this Geometry.

## LinearGeometryMixin {doc}

    Used for LineString and MultiLineString.
    

## LinearGeometryMixin.merged {doc}

        Return the line merge of this Geometry.
        

## LinearGeometryMixin.closed {doc}

        Return whether or not this Geometry is closed.
        
