---
style: plain
---

## Feature {lead}
For more information, see the OGR C API source code:
 http://www.gdal.org/ogr__api_8h.html

The OGR_F_* routines are relevant here.

## Feature {doc}

    This class that wraps an OGR Feature, needs to be instantiated
    from a Layer object.
    

## Feature.__init__ {doc}

        Initializes Feature from a pointer and its Layer object.
        

## Feature.__del__ {doc}
Releases a reference to this object.

## Feature.__del__#try/except:(AttributeError, TypeError)/pass {trail}
Some part might already have been garbage collected

## Feature.__getitem__ {doc}

        Gets the Field object at the specified index, which may be either
        an integer or the Field's string label.  Note that the Field object
        is not the field's _value_ -- use the `get` method instead to
        retrieve the value (e.g. an integer) instead of a Field instance.
        

## Feature.__iter__ {doc}
Iterates over each field in the Feature.

## Feature.__len__ {doc}
Returns the count of fields in this feature.

## Feature.__str__ {doc}
The string name of the feature.

## Feature.__eq__ {doc}
Does equivalence testing on the features.

## Feature.encoding#decorator:property {lead}
\#### Feature Properties ####

## Feature.fid {doc}
Returns the feature identifier.

## Feature.layer_name {doc}
Returns the name of the layer for the feature.

## Feature.num_fields {doc}
Returns the number of fields in the Feature.

## Feature.fields {doc}
Returns a list of fields in the Feature.

## Feature.geom {doc}
Returns the OGR Geometry for this Feature.

## Feature.geom#assign:geom_ptr {lead}
Retrieving the geometry pointer for the feature.

## Feature.geom_type {doc}
Returns the OGR Geometry Type for this Feture.

## Feature.get {lead}
\#### Feature Methods ####

## Feature.get {doc}

        Returns the value of the field, instead of an instance of the Field
        object.  May take a string of the field name or a Field object as
        parameters.
        

## Feature.index {doc}
Returns the index of the given field name.
