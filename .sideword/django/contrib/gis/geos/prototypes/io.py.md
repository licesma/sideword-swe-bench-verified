---
style: plain
---

## WKTReader_st {lead}
\### The WKB/WKT Reader/Writer structures and pointers ###

## wkt_reader_create {lead}
WKTReader routines

## wkt_writer_create {lead}
WKTWriter routines

## wkb_reader_create {lead}
WKBReader routines

## WKBReadFunc.argtypes {lead}
Although the function definitions take `const unsigned char *`
as their parameter, we use c_char_p here so the function may
take Python strings directly as parameters.  Inside Python there
is not a difference between signed and unsigned characters, so
it is not a problem.

## wkb_writer_create {lead}
WKBWriter routines

## WKBWriteFunc {lead}
WKB Writing prototypes.

## WKBWriterGet {lead}
WKBWriter property getter/setter prototypes.

## IOBase {lead}
\### Base I/O Class ###

## IOBase {doc}
Base class for GEOS I/O objects.

## IOBase.ptr {lead}
Getting the pointer with the constructor.

## IOBase.__init__#expr:self.destructor.func {lead}
Loading the real destructor function at this point as doing it in
__del__ is too late (import error).

## _WKTReader {lead~1}
\### Base WKB/WKT Reading and Writing objects ###

## _WKTReader {lead~2}
Non-public WKB/WKT reader classes for internal use because
their `read` methods return _pointers_ instead of GEOSGeometry
objects.

## _WKBReader.read {doc}
Return a _pointer_ to C GEOS Geometry object from the given WKB.

## WKTWriter {lead}
\### WKB/WKT Writer Classes ###

## WKTWriter.write {doc}
Return the WKT representation of the given geometry.

## WKBWriter._handle_empty_point#if:isinstance(geom, Point) and geom.empty/if:self.srid/assign:geom {lead}
PostGIS uses POINT(NaN NaN) for WKB representation of empty
points. Use it for EWKB as it's a PostGIS specific format.
https://trac.osgeo.org/postgis/ticket/3181

## WKBWriter.write {doc}
Return the WKB representation of the given geometry.

## WKBWriter.write#if:self.geos_version < (3, 6, 1) and isinstance(geom, Polygon) and geom.empty/assign:wkb {lead}
Fix GEOS output for empty polygon.
See https://trac.osgeo.org/geos/ticket/680.

## WKBWriter.write_hex {doc}
Return the HEXEWKB representation of the given geometry.

## WKBWriter._get_byteorder {lead~1}
\### WKBWriter Properties ###

## WKBWriter._get_byteorder {lead~2}
Property for getting/setting the byteorder.

## WKBWriter.outdim~1#decorator:property {lead}
Property for getting/setting the output dimension.

## WKBWriter.srid~1#decorator:property {lead}
Property for getting/setting the include srid flag.

## ThreadLocalIO {lead}
`ThreadLocalIO` object holds instances of the WKT and WKB reader/writer
objects that are local to the thread.  The `GEOSGeometry` internals
access these instances by calling the module-level functions, defined
below.

## wkt_r {lead}
These module-level routines return the I/O object that is local to the
thread. If the I/O object does not exist yet it will be initialized.
