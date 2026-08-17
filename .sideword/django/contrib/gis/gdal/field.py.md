---
style: plain
---

## Field {lead}
For more information, see the OGR C API source code:
 https://gdal.org/api/vector_c_api.html

The OGR_Fld_* routines are relevant here.

## Field {doc}

    Wrap an OGR Field. Needs to be instantiated from a Feature object.
    

## Field.__init__ {doc}

        Initialize on the feature object and the integer index of
        the field within the feature.
        

## Field._feat {lead}
Setting the feature pointer and index.

## Field.__init__#assign:fld_ptr {lead}
Getting the pointer for this field.

## Field.__class__ {lead}
Setting the class depending upon the OGR Field Type (OFT)

## Field.__str__ {doc}
Return the string representation of the Field.

## Field.as_double {lead}
\#### Field Methods ####

## Field.as_double {doc}
Retrieve the Field's value as a double (float).

## Field.as_int {doc}
Retrieve the Field's value as an integer.

## Field.as_string {doc}
Retrieve the Field's value as a string.

## Field.as_datetime {doc}
Retrieve the Field's value as a tuple of date & time components.

## Field.is_set#decorator:property {lead}
\#### Field Properties ####

## Field.is_set {doc}
Return True if the value of this field isn't null, False otherwise.

## Field.name {doc}
Return the name of this Field.

## Field.precision {doc}
Return the precision of this Field.

## Field.type {doc}
Return the OGR type of this Field.

## Field.type_name {doc}
Return the OGR field type name for this Field.

## Field.value {doc}
Return the value of this Field.

## Field.value#return {lead}
Default is to get the field as a string.

## Field.width {doc}
Return the width of this Field.

## OFTInteger {lead}
\### The Field sub-classes for each OGR Field type. ###

## OFTInteger.value {doc}
Return an integer contained in this field.

## OFTInteger.type {doc}

        GDAL uses OFTReals to represent OFTIntegers in created
        shapefiles -- forcing the type here since the underlying field
        type may actually be OFTReal.
        

## OFTReal.value {doc}
Return a float contained in this field.

## OFTString {lead}
String & Binary fields, just subclasses

## OFTDate {lead}
OFTDate, OFTTime, OFTDateTime fields.

## OFTDate.value {doc}
Return a Python `date` object for the OFTDate field.

## OFTDateTime.value {doc}
Return a Python `datetime` object for this OFTDateTime field.

## OFTDateTime.value#try {lead}
TODO: Adapt timezone information.
 See https://lists.osgeo.org/pipermail/gdal-dev/2006-February/007990.html
 The `tz` variable has values of: 0=unknown, 1=localtime (ambiguous),
 100=GMT, 104=GMT+1, 80=GMT-5, etc.

## OFTTime.value {doc}
Return a Python `time` object for this OFTTime field.

## OFTIntegerList {lead}
List fields are also just subclasses

## OGRFieldTypes {lead}
Class mapping dictionary for OFT Types and reverse mapping.

## OGRFieldTypes#key:12 {lead}
New 64-bit integer types in GDAL 2
