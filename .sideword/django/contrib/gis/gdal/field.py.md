---
style: plain
---

## Field {lead}
For more information, see the OGR C API source code:
 http://www.gdal.org/ogr__api_8h.html

The OGR_Fld_* routines are relevant here.

## Field {doc}

    This class wraps an OGR Field, and needs to be instantiated
    from a Feature object.
    

## Field.__init__ {doc}

        Initializes on the feature object and the integer index of
        the field within the feature.
        

## Field._feat {lead}
Setting the feature pointer and index.

## Field.__init__#assign:fld_ptr {lead}
Getting the pointer for this field.

## Field.__class__ {lead}
Setting the class depending upon the OGR Field Type (OFT)

## Field.__init__#if:isinstance(self, OFTReal) and self.precision == 0 {lead}
OFTReal with no precision should be an OFTInteger.

## Field.__str__ {doc}
Returns the string representation of the Field.

## Field.as_double {lead}
\#### Field Methods ####

## Field.as_double {doc}
Retrieves the Field's value as a double (float).

## Field.as_int {doc}
Retrieves the Field's value as an integer.

## Field.as_string {doc}
Retrieves the Field's value as a string.

## Field.as_datetime {doc}
Retrieves the Field's value as a tuple of date & time components.

## Field.name#decorator:property {lead}
\#### Field Properties ####

## Field.name {doc}
Returns the name of this Field.

## Field.precision {doc}
Returns the precision of this Field.

## Field.type {doc}
Returns the OGR type of this Field.

## Field.type_name {doc}
Return the OGR field type name for this Field.

## Field.value {doc}
Returns the value of this Field.

## Field.value#return {lead}
Default is to get the field as a string.

## Field.width {doc}
Returns the width of this Field.

## OFTInteger {lead}
\### The Field sub-classes for each OGR Field type. ###

## OFTInteger.value {doc}
Returns an integer contained in this field.

## OFTInteger.value#if:self._double/return {lead}
If this is really from an OFTReal field with no precision,
read as a double and cast as Python int (to prevent overflow).

## OFTInteger.type {doc}

        GDAL uses OFTReals to represent OFTIntegers in created
        shapefiles -- forcing the type here since the underlying field
        type may actually be OFTReal.
        

## OFTReal.value {doc}
Returns a float contained in this field.

## OFTString {lead}
String & Binary fields, just subclasses

## OFTDate {lead}
OFTDate, OFTTime, OFTDateTime fields.

## OFTDate.value {doc}
Returns a Python `date` object for the OFTDate field.

## OFTDateTime.value {doc}
Returns a Python `datetime` object for this OFTDateTime field.

## OFTDateTime.value#try {lead}
TODO: Adapt timezone information.
 See http://lists.osgeo.org/pipermail/gdal-dev/2006-February/007990.html
 The `tz` variable has values of: 0=unknown, 1=localtime (ambiguous),
 100=GMT, 104=GMT+1, 80=GMT-5, etc.

## OFTTime.value {doc}
Returns a Python `time` object for this OFTTime field.

## OFTIntegerList {lead}
List fields are also just subclasses

## OGRFieldTypes {lead}
Class mapping dictionary for OFT Types and reverse mapping.

## OGRFieldTypes#key:12 {lead}
New 64-bit integer types in GDAL 2
