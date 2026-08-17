---
style: plain
---

## <module>#import:sys {lead}
LayerMapping -- A Django Model/OGR Layer Mapping Utility

## <module> {doc}

 The LayerMapping class provides a way to map the contents of OGR
 vector files (e.g. SHP files) to Geographic-enabled Django models.

 For more information, please consult the GeoDjango documentation:
   https://docs.djangoproject.com/en/dev/ref/contrib/gis/layermapping/


## LayerMapError {lead}
LayerMapping exceptions.

## LayerMapping {doc}
A class that maps OGR Layers to GeoDjango Models.

## LayerMapping.MULTI_TYPES {lead}
Acceptable 'base' types for a multi-geometry type.

## LayerMapping.FIELD_TYPES {lead}
Acceptable Django field types and corresponding acceptable OGR
counterparts.

## LayerMapping.__init__ {doc}

        A LayerMapping object is initialized using the given Model (not an instance),
        a DataSource (or string path to an OGR-supported data file), and a mapping
        dictionary.  See the module level docstring for more details and keyword
        argument usage.
        

## LayerMapping.__init__#if:isinstance(data, six.string_types) {lead}
Getting the DataSource and the associated Layer.

## LayerMapping.mapping {lead}
Setting the mapping & model attributes.

## LayerMapping.__init__#call:self.check_layer {lead}
Checking the layer -- initialization of the object will fail if
things don't check out before hand.

## LayerMapping.__init__#if:connections[self.using].features.supports_transform {lead}
Getting the geometry column associated with the model (an
exception will be raised if there is no geometry column).

## LayerMapping.__init__#if:transform {lead}
Checking the source spatial reference system, and getting
the coordinate transformation object (unless the `transform`
keyword is set to False)

## LayerMapping.__init__#if:encoding {lead}
Setting the encoding for OFTString fields, if specified.

## LayerMapping.__init__#if:encoding/import:codecs {lead}
Making sure the encoding exists, if not a LookupError
exception will be thrown.

## LayerMapping.__init__#if:unique/assign:transaction_mode {trail}
Has to be set to autocommit.

## LayerMapping.transaction_mode {lead}
Setting the transaction decorator with the function in the
transaction modes dictionary.

## LayerMapping.check_fid_range {lead}
\#### Checking routines used during initialization ####

## LayerMapping.check_fid_range {doc}
This checks the `fid_range` keyword.

## LayerMapping.check_layer {doc}

        This checks the Layer metadata, and ensures that it is compatible
        with the mapping information and model.  Unlike previous revisions,
        there is no need to increment through each feature in the Layer.
        

## LayerMapping.geom_field {lead}
The geometry field of the model is set here.
TODO: Support more than one geometry field / model.  However, this
depends on the GDAL Driver in use.

## LayerMapping.check_layer#assign:ogr_fields {lead}
Getting lists of the field names and the field types available in
the OGR Layer.

## LayerMapping.check_layer.check_ogr_fld {lead}
Function for determining if the OGR mapping field is in the Layer.

## LayerMapping.check_layer#for:field_name, ogr_name in self.mapping.items() {lead}
No need to increment through each feature in the model, simply check
the Layer metadata against what was given in the mapping dictionary.

## LayerMapping.check_layer#for:field_name, ogr_name in self.mapping.items()/try {lead}
Ensuring that a corresponding field exists in the model
for the given field name in the mapping.

## LayerMapping.check_layer#for:field_name, ogr_name in self.mapping.items()/assign:fld_name {lead}
Getting the string name for the Django field class (e.g., 'PointField').

## LayerMapping.check_layer#for:field_name, ogr_name in self.mapping.items()/if:isinstance(model_field, GeometryField)/assign:coord_dim {lead}
Getting the coordinate dimension of the geometry field.

## LayerMapping.check_layer#for:field_name, ogr_name in self.mapping.items()/if:isinstance(model_field, GeometryField)/assign:ltype {lead}
Making sure that the OGR Layer's Geometry is compatible.

## LayerMapping.check_layer#for:field_name, ogr_name in self.mapping.items()/if:isinstance(model_field, GeometryField)/assign:self.geom_field {lead}
Setting the `geom_field` attribute w/the name of the model field
that is a Geometry.  Also setting the coordinate dimension
attribute.

## LayerMapping.check_layer#for:field_name, ogr_name in self.mapping.items()/if:isinstance(model_field, GeometryField)/elif:isinstance(model_field, models.ForeignKey)/if:isinstance(ogr_name, dict)/assign:rel_model {lead}
Is every given related model mapping field in the Layer?

## LayerMapping.check_layer#for:field_name, ogr_name in self.mapping.items()/if:isinstance(model_field, GeometryField)/else/if:model_field.__class__ not in self.FIELD_TYPES {lead}
Is the model field type supported by LayerMapping?

## LayerMapping.check_layer#for:field_name, ogr_name in self.mapping.items()/if:isinstance(model_field, GeometryField)/else/assign:idx {lead}
Is the OGR field in the Layer?

## LayerMapping.check_layer#for:field_name, ogr_name in self.mapping.items()/if:isinstance(model_field, GeometryField)/else/if:not issubclass(ogr_field, self.FIELD_TYPES[model_field.__class__]) {lead}
Can the OGR field type be mapped to the Django field type?

## LayerMapping.check_srs {doc}
Checks the compatibility of the given spatial reference object.

## LayerMapping.check_srs#if:isinstance(source_srs, SpatialReference)/else/assign:sr {lead}
Otherwise just pulling the SpatialReference from the layer

## LayerMapping.check_unique {doc}
Checks the `unique` keyword parameter -- may be a sequence or string.

## LayerMapping.check_unique#if:isinstance(unique, (list, tuple))/for:attr in unique {lead}
List of fields to determine uniqueness with

## LayerMapping.check_unique#if:isinstance(unique, (list, tuple))/elif:isinstance(unique, six.string_types)/if:unique not in self.mapping {lead}
Only a single field passed in.

## LayerMapping.feature_kwargs {lead}
Keyword argument retrieval routines ####

## LayerMapping.feature_kwargs {doc}

        Given an OGR Feature, this will return a dictionary of keyword arguments
        for constructing the mapped model.
        

## LayerMapping.feature_kwargs#assign:kwargs {lead}
The keyword arguments for model construction.

## LayerMapping.feature_kwargs#for:field_name, ogr_name in self.mapping.items() {lead}
Incrementing through each model field and OGR field in the
dictionary mapping.

## LayerMapping.feature_kwargs#for:field_name, ogr_name in self.mapping.items()/if:isinstance(model_field, GeometryField)/try {lead}
Verify OGR geometry.

## LayerMapping.feature_kwargs#for:field_name, ogr_name in self.mapping.items()/if:isinstance(model_field, GeometryField)/elif:isinstance(model_field, models.base.ModelBase)/assign:val {lead}
The related _model_, not a field was passed in -- indicating
another mapping for the related Model.

## LayerMapping.feature_kwargs#for:field_name, ogr_name in self.mapping.items()/if:isinstance(model_field, GeometryField)/else/assign:val {lead}
Otherwise, verify OGR Field type.

## LayerMapping.feature_kwargs#for:field_name, ogr_name in self.mapping.items()/assign:kwargs[field_name] {lead}
Setting the keyword arguments for the field name with the
value obtained above.

## LayerMapping.unique_kwargs {doc}

        Given the feature keyword arguments (from `feature_kwargs`) this routine
        will construct and return the uniqueness keyword arguments -- a subset
        of the feature kwargs.
        

## LayerMapping.verify_ogr_field {lead}
\#### Verification routines used in constructing model keyword arguments. ####

## LayerMapping.verify_ogr_field {doc}

        Verifies if the OGR Field contents are acceptable to the Django
        model field.  If they are, the verified value is returned,
        otherwise the proper exception is raised.
        

## LayerMapping.verify_ogr_field#if:isinstance(ogr_field, OFTString) and isinstance(model_field, (models.CharField, models.TextField))/if:self.encoding/assign:val {lead}
The encoding for OGR data sources may be specified here
(e.g., 'cp437' for Census Bureau boundary files).

## LayerMapping.verify_ogr_field#if:isinstance(ogr_field, OFTString) and isinstance(model_field, (models.CharField, models.TextField))/elif:isinstance(ogr_field, OFTReal) and isinstance(model_field, models.DecimalField)/try/assign:d {lead}
Creating an instance of the Decimal value to use.

## LayerMapping.verify_ogr_field#if:isinstance(ogr_field, OFTString) and isinstance(model_field, (models.CharField, models.TextField))/elif:isinstance(ogr_field, OFTReal) and isinstance(model_field, models.DecimalField)/assign:dtup {lead}
Getting the decimal value as a tuple.

## LayerMapping.verify_ogr_field#if:isinstance(ogr_field, OFTString) and isinstance(model_field, (models.CharField, models.TextField))/elif:isinstance(ogr_field, OFTReal) and isinstance(model_field, models.DecimalField)/assign:d_idx {trail}
index where the decimal is

## LayerMapping.verify_ogr_field#if:isinstance(ogr_field, OFTString) and isinstance(model_field, (models.CharField, models.TextField))/elif:isinstance(ogr_field, OFTReal) and isinstance(model_field, models.DecimalField)/assign:max_prec {lead}
Maximum amount of precision, or digits to the left of the decimal.

## LayerMapping.verify_ogr_field#if:isinstance(ogr_field, OFTString) and isinstance(model_field, (models.CharField, models.TextField))/elif:isinstance(ogr_field, OFTReal) and isinstance(model_field, models.DecimalField)/if:d_idx < 0 {lead}
Getting the digits to the left of the decimal place for the
given decimal.

## LayerMapping.verify_ogr_field#if:isinstance(ogr_field, OFTString) and isinstance(model_field, (models.CharField, models.TextField))/elif:isinstance(ogr_field, OFTReal) and isinstance(model_field, models.DecimalField)/if:n_prec > max_prec {lead}
If we have more than the maximum digits allowed, then throw an
InvalidDecimal exception.

## LayerMapping.verify_ogr_field#if:isinstance(ogr_field, OFTString) and isinstance(model_field, (models.CharField, models.TextField))/elif:isinstance(ogr_field, (OFTReal, OFTString)) and isinstance(model_field, models.IntegerField)/try {lead}
Attempt to convert any OFTReal and OFTString value to an OFTInteger.

## LayerMapping.verify_fk {doc}

        Given an OGR Feature, the related model and its dictionary mapping,
        this routine will retrieve the related model for the ForeignKey
        mapping.
        

## LayerMapping.verify_fk#param:self {post}
TODO: It is expensive to retrieve a model for every record --
 explore if an efficient mechanism exists for caching related
 ForeignKey models.

## LayerMapping.verify_fk#assign:fk_kwargs {lead}
Constructing and verifying the related model keyword arguments.

## LayerMapping.verify_fk#try {lead}
Attempting to retrieve and return the related model.

## LayerMapping.verify_geom {doc}

        Verifies the geometry -- will construct and return a GeometryCollection
        if necessary (for example if the model field is MultiPolygonField while
        the mapped shapefile only contains Polygons).
        

## LayerMapping.verify_geom#if:self.coord_dim != geom.coord_dim {lead}
Downgrade a 3D geom to a 2D one, if necessary.

## LayerMapping.verify_geom#if:self.make_multi(geom.geom_type, model_field)/assign:multi_type {lead}
Constructing a multi-geometry type to contain the single geometry

## LayerMapping.verify_geom#if:self.transform {lead}
Transforming the geometry with our Coordinate Transformation object,
but only if the class variable `transform` is set w/a CoordTransform
object.

## LayerMapping.verify_geom#return {lead}
Returning the WKT of the geometry.

## LayerMapping.coord_transform {lead}
\#### Other model methods ####

## LayerMapping.coord_transform {doc}
Returns the coordinate transformation object.

## LayerMapping.coord_transform#try/assign:target_srs {lead}
Getting the target spatial reference system

## LayerMapping.coord_transform#try/return {lead}
Creating the CoordTransform object

## LayerMapping.geometry_field {doc}
Returns the GeometryField instance associated with the geographic column.

## LayerMapping.geometry_field#assign:opts {lead}
Use `get_field()` on the model's options so that we
get the correct field instance if there's model inheritance.

## LayerMapping.make_multi {doc}

        Given the OGRGeomType for a geometry and its associated GeometryField,
        determine whether the geometry should be turned into a GeometryCollection.
        

## LayerMapping.save {doc}

        Saves the contents from the OGR DataSource Layer into the database
        according to the mapping dictionary given at initialization.

        Keyword Parameters:
         verbose:
           If set, information will be printed subsequent to each model save
           executed on the database.

         fid_range:
           May be set with a slice or tuple of (begin, end) feature ID's to map
           from the data source.  In other words, this keyword enables the user
           to selectively import a subset range of features in the geographic
           data source.

         step:
           If set with an integer, transactions will occur at every step
           interval. For example, if step=1000, a commit would occur after
           the 1,000th feature, the 2,000th feature etc.

         progress:
           When this keyword is set, status information will be printed giving
           the number of features processed and successfully saved.  By default,
           progress information will pe printed every 1000 features processed,
           however, this default may be overridden by setting this keyword with an
           integer for the desired interval.

         stream:
           Status information will be written to this file handle.  Defaults to
           using `sys.stdout`, but any object with a `write` method is supported.

         silent:
           By default, non-fatal error notifications are printed to stdout, but
           this keyword may be set to disable these notifications.

         strict:
           Execution of the model mapping will cease upon the first error
           encountered.  The default behavior is to attempt to continue.
        

## LayerMapping.save#assign:default_range {lead}
Getting the default Feature ID range.

## LayerMapping.save#if:progress {lead}
Setting the progress interval, if requested.

## LayerMapping.save._save#for:feat in layer_iter/try {lead}
Getting the keyword arguments

## LayerMapping.save._save#for:feat in layer_iter/try/except:LayerMapError/if:strict {lead}
Something borked the validation

## LayerMapping.save._save#for:feat in layer_iter/try/else/assign:is_update {lead}
Constructing the model using the keyword args

## LayerMapping.save._save#for:feat in layer_iter/try/else/if:self.unique/try {lead}
If we want unique models on a particular field, handle the
geometry appropriately.

## LayerMapping.save._save#for:feat in layer_iter/try/else/if:self.unique/try/assign:u_kwargs {lead}
Getting the keyword arguments and retrieving
the unique model.

## LayerMapping.save._save#for:feat in layer_iter/try/else/if:self.unique/try/assign:geom {lead}
Getting the geometry (in OGR form), creating
one from the kwargs WKT, adding in additional
geometries, and update the attribute with the
just-updated geometry WKT.

## LayerMapping.save._save#for:feat in layer_iter/try/else/if:self.unique/try/except:ObjectDoesNotExist/assign:m {lead}
No unique model exists yet, create.

## LayerMapping.save._save#for:feat in layer_iter/try/else/try/call:m.save {lead}
Attempting to save.

## LayerMapping.save._save#for:feat in layer_iter/try/else/try/except:Exception/if:strict/if:not silent {lead}
Bailing out if the `strict` keyword is set.

## LayerMapping.save._save#for:feat in layer_iter/if:progress and num_feat % progress_interval == 0 {lead}
Printing progress information, if requested.

## LayerMapping.save._save#return {lead}
Only used for status output purposes -- incremental saving uses the
values returned here.

## LayerMapping.save#if:step and isinstance(step, int) and step < nfeat/if:default_range {lead}
Incremental saving is requested at the given interval (step)

## LayerMapping.save#if:step and isinstance(step, int) and step < nfeat/for:i, end in enumerate(indices)/if:i + 1 == n_i {lead}
Constructing the slice to use for this step; the last slice is
special (e.g, [100:] instead of [90:100]).

## LayerMapping.save#if:step and isinstance(step, int) and step < nfeat/for:i, end in enumerate(indices)/try/except:Exception {trail}
Deliberately catch everything

## LayerMapping.save#if:step and isinstance(step, int) and step < nfeat/else/call:_save {lead}
Otherwise, just calling the previously defined _save() function.
