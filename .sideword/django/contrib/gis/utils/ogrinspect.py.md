---
style: plain
---

## <module> {doc}

This module is for inspecting OGR data sources and generating either
models for GeoDjango and/or mapping dictionaries for use with the
`LayerMapping` utility.


## mapping {doc}

    Given a DataSource, generates a dictionary that may be used
    for invoking the LayerMapping utility.

    Keyword Arguments:
     `geom_name` => The name of the geometry field to use for the model.

     `layer_key` => The key for specifying which layer in the DataSource to use;
       defaults to 0 (the first layer).  May be an integer index or a string
       identifier for the layer.

     `multi_geom` => Boolean (default: False) - specify as multigeometry.
    

## mapping#if:isinstance(data_source, six.string_types)/assign:data_source {lead}
Instantiating the DataSource from the string.

## mapping#assign:_mapping {lead}
Creating the dictionary.

## mapping#for:field in data_source[layer_key].fields {lead}
Generating the field name for each field in the layer.

## _ogrinspect {doc}

    Helper routine for `ogrinspect` that generates GeoDjango models corresponding
    to the given data source.  See the `ogrinspect` docstring for more details.
    

## _ogrinspect#if:isinstance(data_source, six.string_types) {lead}
Getting the DataSource

## _ogrinspect#assign:layer {lead}
Getting the layer corresponding to the layer key and getting
a string listing of all OGR fields in the Layer.

## _ogrinspect.process_kwarg {lead}
Creating lists from the `null`, `blank`, and `decimal`
keyword arguments.

## _ogrinspect.get_kwargs_str {lead}
Gets the `null` and `blank` keywords for the given field name.

## _ogrinspect#if:imports {lead}
For those wishing to disable the imports.

## _ogrinspect#for:field_name, width, precision, field_type in zip( ogr_fields, layer.field_widths, layer.field_precisions, layer.field_types)/assign:mfield {lead}
The model field name.

## _ogrinspect#for:field_name, width, precision, field_type in zip( ogr_fields, layer.field_widths, layer.field_precisions, layer.field_types)/assign:kwargs_str {lead}
Getting the keyword args string.

## _ogrinspect#for:field_name, width, precision, field_type in zip( ogr_fields, layer.field_widths, layer.field_precisions, layer.field_types)/if:field_type is OFTReal/if:field_name.lower() in decimal_fields {lead}
By default OFTReals are mapped to `FloatField`, however, they
may also be mapped to `DecimalField` if specified in the
`decimal` keyword.

## _ogrinspect#assign:gtype {lead}
TODO: Autodetection of multigeometry types (see #7218).

## _ogrinspect#if:srid is None {lead}
Setting up the SRID keyword string.

## _ogrinspect#if:srid is None/if:layer.srs is None/else/if:srid is None/elif:srid == 4326/assign:srid_str {lead}
WGS84 is already the default.
