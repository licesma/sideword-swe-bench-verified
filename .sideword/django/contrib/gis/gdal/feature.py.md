---
style: plain
---

## Feature {lead}
For more information, see the OGR C API source code:
 https://gdal.org/api/vector_c_api.html

The OGR_F_* routines are relevant here.

## Feature {doc}

    This class that wraps an OGR Feature, needs to be instantiated
    from a Layer object.
    

## Feature.__init__ {doc}

        Initialize Feature from a pointer and its Layer object.
        

## Feature.__getitem__ {doc}

        Get the Field object at the specified index, which may be either
        an integer or the Field's string label.  Note that the Field object
        is not the field's _value_ -- use the `get` method instead to
        retrieve the value (e.g. an integer) instead of a Field instance.
        

## Feature.__len__ {doc}
Return the count of fields in this feature.

## Feature.__str__ {doc}
The string name of the feature.

## Feature.__eq__ {doc}
Do equivalence testing on the features.

## Feature.encoding#decorator:property {lead}
\#### Feature Properties ####

## Feature.fid {doc}
Return the feature identifier.

## Feature.layer_name {doc}
Return the name of the layer for the feature.

## Feature.num_fields {doc}
Return the number of fields in the Feature.

## Feature.fields {doc}
Return a list of fields in the Feature.

## Feature.geom {doc}
Return the OGR Geometry for this Feature.

## Feature.geom#assign:geom_ptr {lead}
Retrieving the geometry pointer for the feature.

## Feature.geom_type {doc}
Return the OGR Geometry Type for this Feature.

## Feature.get {lead}
\#### Feature Methods ####

## Feature.get {doc}

        Return the value of the field, instead of an instance of the Field
        object.  May take a string of the field name or a Field object as
        parameters.
        

## Feature.index {doc}
Return the index of the given field name.
