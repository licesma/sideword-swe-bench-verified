---
style: plain
---

## SpatialReference {doc}

    A wrapper for the OGRSpatialReference object.  According to the GDAL Web site,
    the SpatialReference object "provide[s] services to represent coordinate
    systems (projections and datums) and to transform between them."
    

## SpatialReference.__init__ {doc}

        Creates a GDAL OSR Spatial Reference object from the given input.
        The input may be string of OGC Well Known Text (WKT), an integer
        EPSG code, a PROJ.4 string, and/or a projection "well known" shorthand
        string (one of 'WGS84', 'WGS72', 'NAD27', 'NAD83').
        

## SpatialReference.__init__#if:srs_type == 'wkt'/elif:isinstance(srs_input, six.string_types)/try/assign:srid {lead}
If SRID is a string, e.g., '4326', then make acceptable
as user input.

## SpatialReference.__init__#if:srs_type == 'wkt'/elif:isinstance(srs_input, six.integer_types)/assign:srs_type {lead}
EPSG integer code was input.

## SpatialReference.__init__#if:srs_type == 'ogr'/assign:srs {lead}
Input is already an SRS pointer.

## SpatialReference.__init__#if:srs_type == 'ogr'/else/assign:buf {lead}
Creating a new SRS pointer, using the string buffer.

## SpatialReference.__init__#if:not srs {lead}
If the pointer is NULL, throw an exception.

## SpatialReference.__init__#if:srs_type == 'user' {lead}
Importing from either the user input string or an integer SRID.

## SpatialReference.__del__ {doc}
Destroys this spatial reference.

## SpatialReference.__del__#try/except:(AttributeError, TypeError)/pass {trail}
Some part might already have been garbage collected

## SpatialReference.__str__ {doc}
The string representation uses 'pretty' WKT.

## SpatialReference.attr_value {lead}
\#### SpatialReference Methods ####

## SpatialReference.attr_value {doc}

        The attribute value for the given target node (e.g. 'PROJCS'). The index
        keyword specifies an index of the child node to return.
        

## SpatialReference.auth_name {doc}
Returns the authority name for the given string target node.

## SpatialReference.auth_code {doc}
Returns the authority code for the given string target node.

## SpatialReference.clone {doc}
Returns a clone of this SpatialReference object.

## SpatialReference.from_esri {doc}
Morphs this SpatialReference from ESRI's format to EPSG.

## SpatialReference.identify_epsg {doc}

        This method inspects the WKT of this SpatialReference, and will
        add EPSG authority nodes where an EPSG identifier is applicable.
        

## SpatialReference.to_esri {doc}
Morphs this SpatialReference to ESRI's format.

## SpatialReference.validate {doc}
Checks to see if the given spatial reference is valid.

## SpatialReference.name#decorator:property {lead}
\#### Name & SRID properties ####

## SpatialReference.name {doc}
Returns the name of this Spatial Reference.

## SpatialReference.srid {doc}
Returns the SRID of top-level authority, or None if undefined.

## SpatialReference.linear_name#decorator:property {lead}
\#### Unit Properties ####

## SpatialReference.linear_name {doc}
Returns the name of the linear units.

## SpatialReference.linear_units {doc}
Returns the value of the linear units.

## SpatialReference.angular_name {doc}
Returns the name of the angular units.

## SpatialReference.angular_units {doc}
Returns the value of the angular units.

## SpatialReference.units {doc}

        Returns a 2-tuple of the units value and the units name,
        and will automatically determines whether to return the linear
        or angular units.
        

## SpatialReference.ellipsoid#decorator:property {lead}
\#### Spheroid/Ellipsoid Properties ####

## SpatialReference.ellipsoid {doc}

        Returns a tuple of the ellipsoid parameters:
         (semimajor axis, semiminor axis, and inverse flattening)
        

## SpatialReference.semi_major {doc}
Returns the Semi Major Axis for this Spatial Reference.

## SpatialReference.semi_minor {doc}
Returns the Semi Minor Axis for this Spatial Reference.

## SpatialReference.inverse_flattening {doc}
Returns the Inverse Flattening for this Spatial Reference.

## SpatialReference.geographic#decorator:property {lead}
\#### Boolean Properties ####

## SpatialReference.geographic {doc}

        Returns True if this SpatialReference is geographic
         (root node is GEOGCS).
        

## SpatialReference.local {doc}
Returns True if this SpatialReference is local (root node is LOCAL_CS).

## SpatialReference.projected {doc}

        Returns True if this SpatialReference is a projected coordinate system
         (root node is PROJCS).
        

## SpatialReference.import_epsg {lead}
\#### Import Routines #####

## SpatialReference.import_epsg {doc}
Imports the Spatial Reference from the EPSG code (an integer).

## SpatialReference.import_proj {doc}
Imports the Spatial Reference from a PROJ.4 string.

## SpatialReference.import_user_input {doc}
Imports the Spatial Reference from the given user input string.

## SpatialReference.import_wkt {doc}
Imports the Spatial Reference from OGC WKT (string)

## SpatialReference.import_xml {doc}
Imports the Spatial Reference from an XML string.

## SpatialReference.wkt#decorator:property {lead}
\#### Export Properties ####

## SpatialReference.wkt {doc}
Returns the WKT representation of this Spatial Reference.

## SpatialReference.pretty_wkt {doc}
Returns the 'pretty' representation of the WKT.

## SpatialReference.proj {doc}
Returns the PROJ.4 representation for this Spatial Reference.

## SpatialReference.proj4 {doc}
Alias for proj().

## SpatialReference.xml {doc}
Returns the XML representation of this Spatial Reference.

## CoordTransform {doc}
The coordinate system transformation object.

## CoordTransform.__init__ {doc}
Initializes on a source and target SpatialReference objects.

## CoordTransform.__del__ {doc}
Deletes this Coordinate Transformation object.
