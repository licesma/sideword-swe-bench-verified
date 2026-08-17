---
style: plain
---

## Layer {lead}
For more information, see the OGR C API source code:
 http://www.gdal.org/ogr__api_8h.html

The OGR_L_* routines are relevant here.

## Layer {doc}
A class that wraps an OGR Layer, needs to be instantiated from a DataSource object.

## Layer.__init__ {doc}

        Initializes on an OGR C pointer to the Layer and the `DataSource` object
        that owns this layer.  The `DataSource` object is required so that a
        reference to it is kept with this Layer.  This prevents garbage
        collection of the `DataSource` while this Layer is still active.
        

## Layer._random_read {lead}
Does the Layer support random reading?

## Layer.__getitem__ {doc}
Gets the Feature at the specified index.

## Layer.__getitem__#if:isinstance(index, six.integer_types)/if:index < 0 {lead}
An integer index was given -- we cannot do a check based on the
number of features because the beginning and ending feature IDs
are not guaranteed to be 0 and len(layer)-1, respectively.

## Layer.__getitem__#if:isinstance(index, six.integer_types)/elif:isinstance(index, slice)/assign:start, stop, stride {lead}
A slice was given

## Layer.__iter__ {doc}
Iterates over each Feature in the Layer.

## Layer.__iter__#call:capi.reset_reading {lead}
ResetReading() must be called before iteration is to begin.

## Layer.__len__ {doc}
The length is the number of features.

## Layer.__str__ {doc}
The string name of the layer.

## Layer._make_feature {doc}

        Helper routine for __getitem__ that constructs a Feature from the given
        Feature ID.  If the OGR Layer does not support random-access reading,
        then each feature of the layer will be incremented through until the
        a Feature is found matching the given feature ID.
        

## Layer._make_feature#if:self._random_read/try {lead}
If the Layer supports random reading, return.

## Layer._make_feature#if:self._random_read/else/for:feat in self {lead}
Random access isn't supported, have to increment through
each feature until the given feature ID is encountered.

## Layer._make_feature#raise:OGRIndexError {lead}
Should have returned a Feature, raise an OGRIndexError.

## Layer.extent#decorator:property {lead}
\#### Layer properties ####

## Layer.extent {doc}
Returns the extent (an Envelope) of this layer.

## Layer.name {doc}
Returns the name of this layer in the Data Source.

## Layer.num_feat {doc}
Returns the number of features in the Layer.

## Layer.num_fields {doc}
Returns the number of fields in the Layer.

## Layer.geom_type {doc}
Returns the geometry type (OGRGeomType) of the Layer.

## Layer.srs {doc}
Returns the Spatial Reference used in this Layer.

## Layer.fields {doc}

        Returns a list of string names corresponding to each of the Fields
        available in this Layer.
        

## Layer.field_types {doc}

        Returns a list of the types of fields in this Layer.  For example,
        the list [OFTInteger, OFTReal, OFTString] would be returned for
        an OGR layer that had an integer, a floating-point, and string
        fields.
        

## Layer.field_widths {doc}
Returns a list of the maximum field widths for the features.

## Layer.field_precisions {doc}
Returns the field precisions for the features.

## Layer._set_spatial_filter#if:isinstance(filter, OGRGeometry)/elif:isinstance(filter, (tuple, list))/assign:xmin, ymin, xmax, ymax {lead}
Map c_double onto params -- if a bad type is passed in it
will be caught here.

## Layer.get_fields {lead}
\#### Layer Methods ####

## Layer.get_fields {doc}

        Returns a list containing the given field name for every Feature
        in the Layer.
        

## Layer.get_geoms {doc}

        Returns a list containing the OGRGeometry for every Feature in
        the Layer.
        

## Layer.test_capability {doc}

        Returns a bool indicating whether the this Layer supports the given
        capability (a string).  Valid capability strings include:
          'RandomRead', 'SequentialWrite', 'RandomWrite', 'FastSpatialFilter',
          'FastFeatureCount', 'FastGetExtent', 'CreateField', 'Transactions',
          'DeleteFeature', and 'FastSetNextByIndex'.
        
