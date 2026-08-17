---
style: plain
---

## <module> {doc}

 This module contains the 'base' GEOSGeometry object -- all GEOS Geometries
 inherit from this object.


## GEOSGeometryBase.has_cs {trail}
Only Point, LineString, LinearRing have coordinate sequences

## GEOSGeometryBase.__init__#if:type(self) in (GEOSGeometryBase, GEOSGeometry) {lead}
Setting the class type (e.g., Point, Polygon, etc.)

## GEOSGeometryBase.__init__#if:type(self) in (GEOSGeometryBase, GEOSGeometry)/if:cls is None/if:GEOSGeometryBase._GEOS_CLASSES is None/import:.collections {lead}
Inner imports avoid import conflicts with GEOSGeometry.

## GEOSGeometryBase._post_init {doc}
Perform post-initialization setup.

## GEOSGeometryBase._cs {lead}
Setting the coordinate sequence for the geometry (will be None on
geometries that do not have coordinate sequences)

## GEOSGeometryBase.__copy__ {doc}

        Return a clone because the copy of a GEOSGeometry may contain an
        invalid pointer location if the original is garbage collected.
        

## GEOSGeometryBase.__deepcopy__ {doc}

        The `deepcopy` routine is used by the `Node` class of django.utils.tree;
        thus, the protocol routine needs to be implemented to return correct
        copies (clones) of these GEOS objects, which use C pointers.
        

## GEOSGeometryBase.__str__ {doc}
EWKT is used for the string representation.

## GEOSGeometryBase.__repr__ {doc}
Short-hand representation because WKT may be very large.

## GEOSGeometryBase._to_pickle_wkb {lead}
Pickling support

## GEOSGeometryBase.__getstate__#return {lead}
The pickled state is simply a tuple of the WKB (in string form)
and the SRID.

## GEOSGeometryBase.__setstate__#assign:wkb, srid {lead}
Instantiating from the tuple state that was pickled.

## GEOSGeometryBase.__eq__ {lead}
Comparison operators

## GEOSGeometryBase.__eq__ {doc}

        Equivalence testing, a Geometry may be compared with another Geometry
        or an EWKT representation.
        

## GEOSGeometryBase.__or__ {lead}
\### Geometry set-like operations ###
Thanks to Sean Gillies for inspiration:
 http://lists.gispython.org/pipermail/community/2007-July/001034.html
g = g1 | g2

## GEOSGeometryBase.__or__ {doc}
Return the union of this Geometry and the other.

## GEOSGeometryBase.__and__ {lead}
g = g1 & g2

## GEOSGeometryBase.__and__ {doc}
Return the intersection of this Geometry and the other.

## GEOSGeometryBase.__sub__ {lead}
g = g1 - g2

## GEOSGeometryBase.__sub__ {doc}
Return the difference this Geometry and the other.

## GEOSGeometryBase.__xor__ {lead}
g = g1 ^ g2

## GEOSGeometryBase.__xor__ {doc}
Return the symmetric difference of this Geometry and the other.

## GEOSGeometryBase.coord_seq#decorator:property {lead}
\#### Coordinate Sequence Routines ####

## GEOSGeometryBase.coord_seq {doc}
Return a clone of the coordinate sequence for this Geometry.

## GEOSGeometryBase.geom_type#decorator:property {lead}
\#### Geometry Info ####

## GEOSGeometryBase.geom_type {doc}
Return a string representing the Geometry type, e.g. 'Polygon'

## GEOSGeometryBase.geom_typeid {doc}
Return an integer representing the Geometry type.

## GEOSGeometryBase.num_geom {doc}
Return the number of geometries in the Geometry.

## GEOSGeometryBase.num_coords {doc}
Return the number of coordinates in the Geometry.

## GEOSGeometryBase.num_points {doc}
Return the number points, or coordinates, in the Geometry.

## GEOSGeometryBase.dims {doc}
Return the dimension of this Geometry (0=point, 1=line, 2=surface).

## GEOSGeometryBase.normalize {doc}
Convert this Geometry to normal form (or canonical form).

## GEOSGeometryBase.make_valid {doc}

        Attempt to create a valid representation of a given invalid geometry
        without losing any of the input vertices.
        

## GEOSGeometryBase.empty#decorator:property {lead}
\#### Unary predicates ####

## GEOSGeometryBase.empty {doc}

        Return a boolean indicating whether the set of points in this Geometry
        are empty.
        

## GEOSGeometryBase.hasz {doc}
Return whether the geometry has a 3D dimension.

## GEOSGeometryBase.ring {doc}
Return whether or not the geometry is a ring.

## GEOSGeometryBase.simple {doc}
Return false if the Geometry isn't simple.

## GEOSGeometryBase.valid {doc}
Test the validity of this Geometry.

## GEOSGeometryBase.valid_reason {doc}

        Return a string containing the reason for any invalidity.
        

## GEOSGeometryBase.contains {lead}
\#### Binary predicates. ####

## GEOSGeometryBase.contains {doc}
Return true if other.within(this) returns true.

## GEOSGeometryBase.covers {doc}

        Return True if the DE-9IM Intersection Matrix for the two geometries is
        T*****FF*, *T****FF*, ***T**FF*, or ****T*FF*. If either geometry is
        empty, return False.
        

## GEOSGeometryBase.crosses {doc}

        Return true if the DE-9IM intersection matrix for the two Geometries
        is T*T****** (for a point and a curve,a point and an area or a line and
        an area) 0******** (for two curves).
        

## GEOSGeometryBase.disjoint {doc}

        Return true if the DE-9IM intersection matrix for the two Geometries
        is FF*FF****.
        

## GEOSGeometryBase.equals {doc}

        Return true if the DE-9IM intersection matrix for the two Geometries
        is T*F**FFF*.
        

## GEOSGeometryBase.equals_exact {doc}

        Return true if the two Geometries are exactly equal, up to a
        specified tolerance.
        

## GEOSGeometryBase.intersects {doc}
Return true if disjoint return false.

## GEOSGeometryBase.overlaps {doc}

        Return true if the DE-9IM intersection matrix for the two Geometries
        is T*T***T** (for two points or two surfaces) 1*T***T** (for two curves).
        

## GEOSGeometryBase.relate_pattern {doc}

        Return true if the elements in the DE-9IM intersection matrix for the
        two Geometries match the elements in pattern.
        

## GEOSGeometryBase.touches {doc}

        Return true if the DE-9IM intersection matrix for the two Geometries
        is FT*******, F**T***** or F***T****.
        

## GEOSGeometryBase.within {doc}

        Return true if the DE-9IM intersection matrix for the two Geometries
        is T*F**F***.
        

## GEOSGeometryBase.srid~1#decorator:property {lead}
\#### SRID Routines ####

## GEOSGeometryBase.srid~1 {doc}
Get the SRID for the geometry. Return None if no SRID is set.

## GEOSGeometryBase.srid~2 {doc}
Set the SRID for the geometry.

## GEOSGeometryBase.ewkt#decorator:property {lead}
\#### Output Routines ####

## GEOSGeometryBase.ewkt {doc}

        Return the EWKT (SRID + WKT) of the Geometry.
        

## GEOSGeometryBase.wkt {doc}
Return the WKT (Well-Known Text) representation of this Geometry.

## GEOSGeometryBase.hex {doc}

        Return the WKB of this Geometry in hexadecimal form. Please note
        that the SRID is not included in this representation because it is not
        a part of the OGC specification (use the `hexewkb` property instead).
        

## GEOSGeometryBase.hex#return {lead}
A possible faster, all-python, implementation:
 str(self.wkb).encode('hex')

## GEOSGeometryBase.hexewkb {doc}

        Return the EWKB of this Geometry in hexadecimal form. This is an
        extension of the WKB specification that includes SRID value that are
        a part of this geometry.
        

## GEOSGeometryBase.json {doc}

        Return GeoJSON representation of this Geometry.
        

## GEOSGeometryBase.wkb {doc}

        Return the WKB (Well-Known Binary) representation of this Geometry
        as a Python buffer.  SRID and Z values are not included, use the
        `ewkb` property instead.
        

## GEOSGeometryBase.ewkb {doc}

        Return the EWKB representation of this Geometry as a Python buffer.
        This is an extension of the WKB specification that includes any SRID
        value that are a part of this geometry.
        

## GEOSGeometryBase.kml {doc}
Return the KML representation of this Geometry.

## GEOSGeometryBase.prepared {doc}

        Return a PreparedGeometry corresponding to this geometry -- it is
        optimized for the contains, intersects, and covers operations.
        

## GEOSGeometryBase._ogr_ptr {lead}
\#### GDAL-specific output routines ####

## GEOSGeometryBase.ogr {doc}
Return the OGR Geometry for this Geometry.

## GEOSGeometryBase.srs {doc}
Return the OSR SpatialReference for SRID of this Geometry.

## GEOSGeometryBase.crs {doc}
Alias for `srs` property.

## GEOSGeometryBase.transform {doc}

        Requires GDAL. Transform the geometry according to the given
        transformation object, which may be an integer SRID, and WKT or
        PROJ string. By default, transform the geometry in-place and return
        nothing. However if the `clone` keyword is set, don't modify the
        geometry and return a transformed clone instead.
        

## GEOSGeometryBase.transform#if:ct == srid/if:clone {lead}
short-circuit where source & dest SRIDs match

## GEOSGeometryBase.transform#if:isinstance(ct, gdal.CoordTransform)/assign:srid {lead}
We don't care about SRID because CoordTransform presupposes
source SRS.

## GEOSGeometryBase.transform#assign:g {lead}
Creating an OGR Geometry, which is then transformed.

## GEOSGeometryBase.transform#assign:ptr {lead}
Getting a new GEOS pointer

## GEOSGeometryBase.transform#if:clone/return {lead}
User wants a cloned transformed geometry returned.

## GEOSGeometryBase.transform#if:ptr/call:capi.destroy_geom {lead}
Reassigning pointer, and performing post-initialization setup
again due to the reassignment.

## GEOSGeometryBase._topology {lead}
\#### Topology Routines ####

## GEOSGeometryBase._topology {doc}
Return Geometry from the given pointer.

## GEOSGeometryBase.boundary {doc}
Return the boundary as a newly allocated Geometry object.

## GEOSGeometryBase.buffer {doc}

        Return a geometry that represents all points whose distance from this
        Geometry is less than or equal to distance. Calculations are in the
        Spatial Reference System of this Geometry. The optional third parameter sets
        the number of segment used to approximate a quarter circle (defaults to 8).
        (Text from PostGIS documentation at ch. 6.1.3)
        

## GEOSGeometryBase.buffer_with_style {doc}

        Same as buffer() but allows customizing the style of the buffer.

        End cap style can be round (1), flat (2), or square (3).
        Join style can be round (1), mitre (2), or bevel (3).
        Mitre ratio limit only affects mitered join style.
        

## GEOSGeometryBase.centroid {doc}

        The centroid is equal to the centroid of the set of component Geometries
        of highest dimension (since the lower-dimension geometries contribute zero
        "weight" to the centroid).
        

## GEOSGeometryBase.convex_hull {doc}

        Return the smallest convex Polygon that contains all the points
        in the Geometry.
        

## GEOSGeometryBase.difference {doc}

        Return a Geometry representing the points making up this Geometry
        that do not make up other.
        

## GEOSGeometryBase.envelope {doc}
Return the envelope for this geometry (a polygon).

## GEOSGeometryBase.intersection {doc}
Return a Geometry representing the points shared by this Geometry and other.

## GEOSGeometryBase.point_on_surface {doc}
Compute an interior point of this Geometry.

## GEOSGeometryBase.relate {doc}
Return the DE-9IM intersection matrix for this Geometry and the other.

## GEOSGeometryBase.simplify {doc}

        Return the Geometry, simplified using the Douglas-Peucker algorithm
        to the specified tolerance (higher tolerance => less points).  If no
        tolerance provided, defaults to 0.

        By default, don't preserve topology - e.g. polygons can be split,
        collapse to lines or disappear holes can be created or disappear, and
        lines can cross. By specifying preserve_topology=True, the result will
        have the same dimension and number of components as the input. This is
        significantly slower.
        

## GEOSGeometryBase.sym_difference {doc}

        Return a set combining the points in this Geometry not in other,
        and the points in other not in this Geometry.
        

## GEOSGeometryBase.unary_union {doc}
Return the union of all the elements of this geometry.

## GEOSGeometryBase.union {doc}
Return a Geometry representing all the points in this Geometry and other.

## GEOSGeometryBase.area#decorator:property {lead}
\#### Other Routines ####

## GEOSGeometryBase.area {doc}
Return the area of the Geometry.

## GEOSGeometryBase.distance {doc}

        Return the distance between the closest points on this Geometry
        and the other. Units will be in those of the coordinate system of
        the Geometry.
        

## GEOSGeometryBase.extent {doc}

        Return the extent of this geometry as a 4-tuple, consisting of
        (xmin, ymin, xmax, ymax).
        

## GEOSGeometryBase.length {doc}

        Return the length of this Geometry (e.g., 0 for point, or the
        circumference of a Polygon).
        

## GEOSGeometryBase.clone {doc}
Clone this Geometry.

## LinearGeometryMixin {doc}

    Used for LineString and MultiLineString.
    

## LinearGeometryMixin.merged {doc}

        Return the line merge of this Geometry.
        

## LinearGeometryMixin.closed {doc}

        Return whether or not this Geometry is closed.
        

## GEOSGeometry {doc}
A class that, generally, encapsulates a GEOS geometry.

## GEOSGeometry.__init__ {doc}

        The base constructor for GEOS geometry objects. It may take the
        following inputs:

         * strings:
            - WKT
            - HEXEWKB (a PostGIS-specific canonical form)
            - GeoJSON (requires GDAL)
         * buffer:
            - WKB

        The `srid` keyword specifies the Source Reference Identifier (SRID)
        number for this Geometry. If not provided, it defaults to None.
        

## GEOSGeometry.__init__#if:isinstance(geo_input, str)/if:wkt_m/if:wkt_m['srid'] {lead}
Handle WKT input.

## GEOSGeometry.__init__#if:isinstance(geo_input, str)/if:wkt_m/elif:hex_regex.match(geo_input)/assign:g {lead}
Handle HEXEWKB input.

## GEOSGeometry.__init__#if:isinstance(geo_input, str)/if:wkt_m/elif:json_regex.match(geo_input)/assign:ogr {lead}
Handle GeoJSON input.

## GEOSGeometry.__init__#if:isinstance(geo_input, str)/elif:isinstance(geo_input, GEOM_PTR)/assign:g {lead}
When the input is a pointer to a geometry (GEOM_PTR).

## GEOSGeometry.__init__#if:isinstance(geo_input, str)/elif:isinstance(geo_input, memoryview)/assign:g {lead}
When the input is a buffer (WKB).

## GEOSGeometry.__init__#assign:srid {lead}
Set the SRID, if given.
