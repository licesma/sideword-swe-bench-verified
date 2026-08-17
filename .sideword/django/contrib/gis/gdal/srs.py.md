---
style: plain
---

## SpatialReference {doc}

    A wrapper for the OGRSpatialReference object.  According to the GDAL Web site,
    the SpatialReference object "provide[s] services to represent coordinate
    systems (projections and datums) and to transform between them."
    

## SpatialReference.__init__ {doc}

        Create a GDAL OSR Spatial Reference object from the given input.
        The input may be string of OGC Well Known Text (WKT), an integer
        EPSG code, a PROJ string, and/or a projection "well known" shorthand
        string (one of 'WGS84', 'WGS72', 'NAD27', 'NAD83').
        

## SpatialReference.__init__#if:srs_type == 'wkt'/elif:isinstance(srs_input, str)/try/assign:srid {lead}
If SRID is a string, e.g., '4326', then make acceptable
as user input.

## SpatialReference.__init__#if:srs_type == 'wkt'/elif:isinstance(srs_input, int)/assign:srs_type {lead}
EPSG integer code was input.

## SpatialReference.__init__#if:srs_type == 'ogr'/assign:srs {lead}
Input is already an SRS pointer.

## SpatialReference.__init__#if:srs_type == 'ogr'/else/assign:buf {lead}
Creating a new SRS pointer, using the string buffer.

## SpatialReference.__init__#if:not srs {lead}
If the pointer is NULL, throw an exception.

## SpatialReference.__init__#if:srs_type == 'user' {lead}
Importing from either the user input string or an integer SRID.

## SpatialReference.__str__ {doc}
Use 'pretty' WKT.

## SpatialReference.attr_value {lead}
\#### SpatialReference Methods ####

## SpatialReference.attr_value {doc}

        The attribute value for the given target node (e.g. 'PROJCS'). The index
        keyword specifies an index of the child node to return.
        

## SpatialReference.auth_name {doc}
Return the authority name for the given string target node.

## SpatialReference.auth_code {doc}
Return the authority code for the given string target node.

## SpatialReference.clone {doc}
Return a clone of this SpatialReference object.

## SpatialReference.from_esri {doc}
Morph this SpatialReference from ESRI's format to EPSG.

## SpatialReference.identify_epsg {doc}

        This method inspects the WKT of this SpatialReference, and will
        add EPSG authority nodes where an EPSG identifier is applicable.
        

## SpatialReference.to_esri {doc}
Morph this SpatialReference to ESRI's format.

## SpatialReference.validate {doc}
Check to see if the given spatial reference is valid.

## SpatialReference.name#decorator:property {lead}
\#### Name & SRID properties ####

## SpatialReference.name {doc}
Return the name of this Spatial Reference.

## SpatialReference.srid {doc}
Return the SRID of top-level authority, or None if undefined.

## SpatialReference.linear_name#decorator:property {lead}
\#### Unit Properties ####

## SpatialReference.linear_name {doc}
Return the name of the linear units.

## SpatialReference.linear_units {doc}
Return the value of the linear units.

## SpatialReference.angular_name {doc}
Return the name of the angular units.

## SpatialReference.angular_units {doc}
Return the value of the angular units.

## SpatialReference.units {doc}

        Return a 2-tuple of the units value and the units name. Automatically
        determine whether to return the linear or angular units.
        

## SpatialReference.ellipsoid#decorator:property {lead}
\#### Spheroid/Ellipsoid Properties ####

## SpatialReference.ellipsoid {doc}

        Return a tuple of the ellipsoid parameters:
         (semimajor axis, semiminor axis, and inverse flattening)
        

## SpatialReference.semi_major {doc}
Return the Semi Major Axis for this Spatial Reference.

## SpatialReference.semi_minor {doc}
Return the Semi Minor Axis for this Spatial Reference.

## SpatialReference.inverse_flattening {doc}
Return the Inverse Flattening for this Spatial Reference.

## SpatialReference.geographic#decorator:property {lead}
\#### Boolean Properties ####

## SpatialReference.geographic {doc}

        Return True if this SpatialReference is geographic
         (root node is GEOGCS).
        

## SpatialReference.local {doc}
Return True if this SpatialReference is local (root node is LOCAL_CS).

## SpatialReference.projected {doc}

        Return True if this SpatialReference is a projected coordinate system
         (root node is PROJCS).
        

## SpatialReference.import_epsg {lead}
\#### Import Routines #####

## SpatialReference.import_epsg {doc}
Import the Spatial Reference from the EPSG code (an integer).

## SpatialReference.import_proj {doc}
Import the Spatial Reference from a PROJ string.

## SpatialReference.import_user_input {doc}
Import the Spatial Reference from the given user input string.

## SpatialReference.import_wkt {doc}
Import the Spatial Reference from OGC WKT (string)

## SpatialReference.import_xml {doc}
Import the Spatial Reference from an XML string.

## SpatialReference.wkt#decorator:property {lead}
\#### Export Properties ####

## SpatialReference.wkt {doc}
Return the WKT representation of this Spatial Reference.

## SpatialReference.pretty_wkt {doc}
Return the 'pretty' representation of the WKT.

## SpatialReference.proj {doc}
Return the PROJ representation for this Spatial Reference.

## SpatialReference.proj4 {doc}
Alias for proj().

## SpatialReference.xml {doc}
Return the XML representation of this Spatial Reference.

## CoordTransform {doc}
The coordinate system transformation object.

## CoordTransform.__init__ {doc}
Initialize on a source and target SpatialReference objects.
