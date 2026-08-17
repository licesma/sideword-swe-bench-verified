---
style: plain
---

## OGRGeometry {lead}
For more information, see the OGR C API source code:
 https://gdal.org/api/vector_c_api.html

The OGR_G_* routines are relevant here.

## OGRGeometry {doc}
Encapsulate an OGR geometry.

## OGRGeometry.__init__ {doc}
Initialize Geometry on either WKT or an OGR pointer as input.

## OGRGeometry.__init__#if:str_instance and hex_regex.match(geom_input) {lead}
If HEX, unpack input to a binary buffer.

## OGRGeometry.__init__#if:str_instance {lead}
Constructing the geometry,

## OGRGeometry.__init__#if:str_instance/if:wkt_m/if:wkt_m['srid']/assign:srs {lead}
If there's EWKT, set the SRS w/value of the SRID.

## OGRGeometry.__init__#if:str_instance/if:wkt_m/if:wkt_m['type'].upper() == 'LINEARRING'/assign:g {lead}
OGR_G_CreateFromWkt doesn't work with LINEARRING WKT.
 See https://trac.osgeo.org/gdal/ticket/1992.

## OGRGeometry.__init__#if:str_instance/if:wkt_m/else/call:OGRGeomType {lead}
Seeing if the input is a valid short-hand string
(e.g., 'Point', 'POLYGON').

## OGRGeometry.__init__#if:str_instance/elif:isinstance(geom_input, memoryview)/assign:g {lead}
WKB was passed in

## OGRGeometry.__init__#if:str_instance/elif:isinstance(geom_input, OGRGeomType)/assign:g {lead}
OGRGeomType was passed in, an empty geometry will be created.

## OGRGeometry.__init__#if:str_instance/elif:isinstance(geom_input, self.ptr_type)/assign:g {lead}
OGR pointer (c_void_p) was the input.

## OGRGeometry.__init__#if:not g {lead}
Now checking the Geometry pointer before finishing initialization
by setting the pointer for the object.

## OGRGeometry.__init__#if:srs {lead}
Assigning the SpatialReference object to the geometry, if valid.

## OGRGeometry.__class__ {lead}
Setting the class depending upon the OGR Geometry Type

## OGRGeometry.__getstate__ {lead}
Pickle routines

## OGRGeometry.from_bbox {doc}
Construct a Polygon from a bounding box (4-tuple).

## OGRGeometry.__or__ {lead}
\### Geometry set-like operations ###
g = g1 | g2

## OGRGeometry.__or__ {doc}
Return the union of the two geometries.

## OGRGeometry.__and__ {lead}
g = g1 & g2

## OGRGeometry.__and__ {doc}
Return the intersection of this Geometry and the other.

## OGRGeometry.__sub__ {lead}
g = g1 - g2

## OGRGeometry.__sub__ {doc}
Return the difference this Geometry and the other.

## OGRGeometry.__xor__ {lead}
g = g1 ^ g2

## OGRGeometry.__xor__ {doc}
Return the symmetric difference of this Geometry and the other.

## OGRGeometry.__eq__ {doc}
Is this Geometry equal to the other?

## OGRGeometry.__str__ {doc}
WKT is used for the string representation.

## OGRGeometry.dimension#decorator:property {lead}
\#### Geometry Properties ####

## OGRGeometry.dimension {doc}
Return 0 for points, 1 for lines, and 2 for surfaces.

## OGRGeometry._get_coord_dim {doc}
Return the coordinate dimension of the Geometry.

## OGRGeometry._set_coord_dim {doc}
Set the coordinate dimension of this Geometry.

## OGRGeometry.geom_count {doc}
Return the number of elements in this Geometry.

## OGRGeometry.point_count {doc}
Return the number of Points in this Geometry.

## OGRGeometry.num_points {doc}
Alias for `point_count` (same name method in GEOS API.)

## OGRGeometry.num_coords {doc}
Alias for `point_count`.

## OGRGeometry.geom_type {doc}
Return the Type for this Geometry.

## OGRGeometry.geom_name {doc}
Return the Name of this Geometry.

## OGRGeometry.area {doc}
Return the area for a LinearRing, Polygon, or MultiPolygon; 0 otherwise.

## OGRGeometry.envelope {doc}
Return the envelope for this Geometry.

## OGRGeometry.envelope#return {lead}
TODO: Fix Envelope() for Point geometries.

## OGRGeometry.extent {doc}
Return the envelope as a 4-tuple, instead of as an Envelope object.

## OGRGeometry._get_srs {lead~1}
\#### SpatialReference-related Properties ####

## OGRGeometry._get_srs {lead~2}
The SRS property

## OGRGeometry._get_srs {doc}
Return the Spatial Reference for this Geometry.

## OGRGeometry._set_srs {doc}
Set the SpatialReference for this geometry.

## OGRGeometry._set_srs#if:isinstance(srs, SpatialReference) {lead}
Do not have to clone the `SpatialReference` object pointer because
when it is assigned to this `OGRGeometry` it's internal OGR
reference count is incremented, and will likewise be released
(decremented) when this geometry's destructor is called.

## OGRGeometry._get_srid {lead}
The SRID property

## OGRGeometry._geos_ptr {lead}
\#### Output Methods ####

## OGRGeometry.geos {doc}
Return a GEOSGeometry object from this OGRGeometry.

## OGRGeometry.gml {doc}
Return the GML representation of the Geometry.

## OGRGeometry.hex {doc}
Return the hexadecimal representation of the WKB (a string).

## OGRGeometry.json {doc}

        Return the GeoJSON representation of this Geometry.
        

## OGRGeometry.kml {doc}
Return the KML representation of the Geometry.

## OGRGeometry.wkb_size {doc}
Return the size of the WKB buffer.

## OGRGeometry.wkb {doc}
Return the WKB representation of the Geometry.

## OGRGeometry.wkb#if:sys.byteorder == 'little'/assign:byteorder {trail}
wkbNDR (from ogr_core.h)

## OGRGeometry.wkb#if:sys.byteorder == 'little'/else/assign:byteorder {trail}
wkbXDR

## OGRGeometry.wkb#assign:buf {lead}
Creating the unsigned character buffer, and passing it in by reference.

## OGRGeometry.wkb#return {lead}
Returning a buffer of the string at the pointer.

## OGRGeometry.wkt {doc}
Return the WKT representation of the Geometry.

## OGRGeometry.ewkt {doc}
Return the EWKT representation of the Geometry.

## OGRGeometry.clone {lead}
\#### Geometry Methods ####

## OGRGeometry.clone {doc}
Clone this OGR Geometry.

## OGRGeometry.close_rings {doc}

        If there are any rings within this geometry that have not been
        closed, this routine will do so by adding the starting point at the
        end.
        

## OGRGeometry.close_rings#call:capi.geom_close_rings {lead}
Closing the open rings.

## OGRGeometry.transform {doc}

        Transform this geometry to a different spatial reference system.
        May take a CoordTransform object, a SpatialReference object, string
        WKT or PROJ, and/or an integer SRID.  By default, return nothing
        and transform the geometry in-place. However, if the `clone` keyword is
        set, return a transformed clone of this geometry.
        

## OGRGeometry.transform#if:isinstance(coord_trans, CoordTransform) {lead}
Depending on the input type, use the appropriate OGR routine
to perform the transformation.

## OGRGeometry._topology {lead}
\#### Topology Methods ####

## OGRGeometry._topology {doc}
A generalized function for topology operations, takes a GDAL function and
        the other geometry to perform the operation on.

## OGRGeometry._topology#return {lead}
Returning the output of the given function with the other geometry's
pointer.

## OGRGeometry.intersects {doc}
Return True if this geometry intersects with the other.

## OGRGeometry.equals {doc}
Return True if this geometry is equivalent to the other.

## OGRGeometry.disjoint {doc}
Return True if this geometry and the other are spatially disjoint.

## OGRGeometry.touches {doc}
Return True if this geometry touches the other.

## OGRGeometry.crosses {doc}
Return True if this geometry crosses the other.

## OGRGeometry.within {doc}
Return True if this geometry is within the other.

## OGRGeometry.contains {doc}
Return True if this geometry contains the other.

## OGRGeometry.overlaps {doc}
Return True if this geometry overlaps the other.

## OGRGeometry._geomgen {lead}
\#### Geometry-generation Methods ####

## OGRGeometry._geomgen {doc}
A helper routine for the OGR routines that generate geometries.

## OGRGeometry.boundary {doc}
Return the boundary of this geometry.

## OGRGeometry.convex_hull {doc}

        Return the smallest convex Polygon that contains all the points in
        this Geometry.
        

## OGRGeometry.difference {doc}

        Return a new geometry consisting of the region which is the difference
        of this geometry and the other.
        

## OGRGeometry.intersection {doc}

        Return a new geometry consisting of the region of intersection of this
        geometry and the other.
        

## OGRGeometry.sym_difference {doc}

        Return a new geometry which is the symmetric difference of this
        geometry and the other.
        

## OGRGeometry.union {doc}

        Return a new geometry consisting of the region which is the union of
        this geometry and the other.
        

## Point {lead}
The subclasses for OGR Geometry.

## Point.x {doc}
Return the X coordinate for this Point.

## Point.y {doc}
Return the Y coordinate for this Point.

## Point.z {doc}
Return the Z coordinate for this Point.

## Point.tuple {doc}
Return the tuple of this point.

## LineString.__getitem__ {doc}
Return the Point at the given index.

## LineString.__len__ {doc}
Return the number of points in the LineString.

## LineString.tuple {doc}
Return the tuple representation of this LineString.

## LineString._listarr {doc}

        Internal routine that returns a sequence (list) corresponding with
        the given function.
        

## LineString.x {doc}
Return the X coordinates in a list.

## LineString.y {doc}
Return the Y coordinates in a list.

## LineString.z {doc}
Return the Z coordinates in a list.

## LinearRing {lead}
LinearRings are used in Polygons.

## Polygon.__len__ {doc}
Return the number of interior rings in this Polygon.

## Polygon.__getitem__ {doc}
Get the ring at the specified index.

## Polygon.shell#decorator:property {lead}
Polygon Properties

## Polygon.shell {doc}
Return the shell of this Polygon.

## Polygon.shell#return {trail}
First ring is the shell

## Polygon.tuple {doc}
Return a tuple of LinearRing coordinate tuples.

## Polygon.point_count {doc}
Return the number of Points in this Polygon.

## Polygon.point_count#return {lead}
Summing up the number of points in each ring of the Polygon.

## Polygon.centroid {doc}
Return the centroid (a Point) of this Polygon.

## Polygon.centroid#assign:p {lead}
The centroid is a Point, create a geometry for this.

## GeometryCollection {lead}
Geometry Collection base class.

## GeometryCollection {doc}
The Geometry Collection class.

## GeometryCollection.__getitem__ {doc}
Get the Geometry at the specified index.

## GeometryCollection.__len__ {doc}
Return the number of geometries in this Geometry Collection.

## GeometryCollection.add {doc}
Add the geometry to this Geometry Collection.

## GeometryCollection.point_count {doc}
Return the number of Points in this Geometry Collection.

## GeometryCollection.point_count#return {lead}
Summing up the number of points in each geometry in this collection

## GeometryCollection.tuple {doc}
Return a tuple representation of this Geometry Collection.

## MultiPoint {lead}
Multiple Geometry types.

## GEO_CLASSES {lead}
Class mapping dictionary (using the OGRwkbGeometryType as the key)
