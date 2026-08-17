---
style: plain
---

## FieldFile.__eq__#if:hasattr(other, 'name') {lead}
Older code may be expecting FileField values to be simple strings.
By overriding the == operator, it can remain backwards compatibility.

## FieldFile._require_file {lead}
The standard File contains most of the necessary properties, but
FieldFiles can be instantiated without a name, so that needs to
be checked for here.

## FieldFile#assign:open.alters_data {lead}
open() doesn't alter the file's contents, but it does reset the pointer

## FieldFile.save {lead}
In addition to the standard File API, FieldFiles have extra methods
to further manipulate the underlying file, as well as update the
associated model instance.

## FieldFile.save#if:save {lead}
Save the object because it has changed, unless save is False

## FieldFile.delete#if:hasattr(self, '_file') {lead}
Only close the file if it's already open, which we know by the
presence of self._file

## FieldFile.__getstate__#return {lead}
FieldFile needs access to its associated model field and an instance
it's attached to in order to work properly, but the only necessary
data to be pickled is the file's name itself. Everything else will
be restored later, by FileDescriptor below.

## FileDescriptor.__get__#if:self.field.name in instance.__dict__ {lead~1}
This is slightly complicated, so worth an explanation.
instance.file`needs to ultimately return some instance of `File`,
probably a subclass. Additionally, this returned object needs to have
the FieldFile API so that users can easily do things like
instance.file.path and have that delegated to the file storage engine.
Easy enough if we're strict about assignment in __set__, but if you
peek below you can see that we're not. So depending on the current
value of the field we have to dynamically construct some sort of
"thing" to return.

## FileDescriptor.__get__#if:self.field.name in instance.__dict__ {lead~2}
The instance dict contains whatever was originally assigned
in __set__.

## FileDescriptor.__get__#if:isinstance(file, six.string_types) or file is None {lead}
If this value is a string (instance.file = "path/to/file") or None
then we simply wrap it with the appropriate attribute class according
to the file field. [This is FieldFile for FileFields and
ImageFieldFile for ImageFields; it's also conceivable that user
subclasses might also want to subclass the attribute class]. This
object understands how to convert a path to a file, and also how to
handle None.

## FileDescriptor.__get__#if:isinstance(file, six.string_types) or file is None/elif:isinstance(file, File) and not isinstance(file, FieldFile) {lead}
Other types of files may be assigned as well, but they need to have
the FieldFile interface added to them. Thus, we wrap any other type of
File inside a FieldFile (well, the field's attr_class, which is
usually FieldFile).

## FileDescriptor.__get__#if:isinstance(file, six.string_types) or file is None/elif:isinstance(file, FieldFile) and not hasattr(file, 'field') {lead}
Finally, because of the (some would say boneheaded) way pickle works,
the underlying FieldFile might not actually itself have an associated
file. So we need to reset the details of the FieldFile in those cases.

## FileDescriptor.__get__#if:isinstance(file, six.string_types) or file is None/elif:isinstance(file, FieldFile) and instance is not file.instance {lead}
Make sure that the instance is correct.

## FileDescriptor.__get__#return {lead}
That was fun, wasn't it?

## FileField.attr_class {lead}
The class to wrap instance attributes in. Accessing the file object off
the instance will always return an instance of attr_class.

## FileField.descriptor_class {lead}
The descriptor to use for accessing the attribute off of the class.

## FileField.get_prep_value {doc}
Returns field's value prepared for saving into a database.

## FileField.get_prep_value#if:value is None {lead}
Need to convert File objects provided via a form to unicode for database insertion

## FileField.pre_save {doc}
Returns field's value just before saving.

## FileField.pre_save#if:file and not file._committed/call:file.save {lead}
Commit the file to storage prior to saving the model

## FileField.generate_filename {doc}

        Apply (if callable) or prepend (if a string) upload_to to the filename,
        then delegate further processing of the name to the storage backend.
        Until the storage layer, all file paths are expected to be Unix style
        (with forward slashes).
        

## FileField.save_form_data#if:data is not None {lead}
Important: None means "no change", other false value means "clear"
This subtle distinction (rather than a more explicit marker) is
needed because we need to consume values that are also sane for a
regular (non Model-) Form to find in its cleaned_data dictionary.

## FileField.save_form_data#if:data is not None/if:not data {lead}
This value will be converted to unicode and stored in the
database, so leaving False as-is is not acceptable.

## FileField.formfield#if:'initial' in kwargs {lead}
If a file has been provided previously, then the form doesn't require
that a new file is provided this time.
The code to mark the form field as not required is used by
form_for_instance, but can probably be removed once form_for_instance
is gone. ModelForm uses a different method to check for an existing file.

## ImageFileDescriptor {doc}

    Just like the FileDescriptor, but for ImageFields. The only difference is
    assigning the width/height to the width_field/height_field, if appropriate.
    

## ImageFileDescriptor.__set__#if:previous_file is not None {lead}
To prevent recalculating image dimensions when we are instantiating
an object from the database (bug #11084), only update dimensions if
the field had a value before this assignment.  Since the default
value for FileField subclasses is an instance of field.attr_class,
previous_file will only be None when we are called from
Model.__init__().  The ImageField.update_dimension_fields method
hooked up to the post_init signal handles the Model.__init__() cases.
Assignment happening outside of Model.__init__() will trigger the
update right here.

## ImageFieldFile.delete#if:hasattr(self, '_dimensions_cache') {lead}
Clear the image dimensions cache

## ImageField.contribute_to_class#if:not cls._meta.abstract {lead}
Attach update_dimension_fields so that dimension fields declared
after their corresponding image field don't stay cleared by
Model.__init__, see bug #11196.
Only run post-initialization dimension update on non-abstract models

## ImageField.update_dimension_fields {doc}

        Updates field's width and height fields, if defined.

        This method is hooked up to model's post_init signal to update
        dimensions after instantiating a model instance.  However, dimensions
        won't be updated if the dimensions fields are already populated.  This
        avoids unnecessary recalculation when loading an object from the
        database.

        Dimensions can be forced to update with force=True, which is how
        ImageFileDescriptor.__set__ calls this method.
        

## ImageField.update_dimension_fields#assign:has_dimension_fields {lead}
Nothing to update if the field doesn't have dimension fields or if
the field is deferred.

## ImageField.update_dimension_fields#assign:file {lead}
getattr will call the ImageFileDescriptor's __get__ method, which
coerces the assigned value into an instance of self.attr_class
(ImageFieldFile in this case).

## ImageField.update_dimension_fields#if:not file and not force {lead}
Nothing to update if we have no file and not being forced to update.

## ImageField.update_dimension_fields#if:dimension_fields_filled and not force {lead}
When both dimension fields have values, we are most likely loading
data from the database or updating an image field that already had
an image stored.  In the first case, we don't want to update the
dimension fields because we are already getting their values from the
database.  In the second case, we do want to update the dimensions
fields and will skip this return because force will be True since we
were called from ImageFileDescriptor.__set__.

## ImageField.update_dimension_fields#if:file {lead}
file should be an instance of ImageFieldFile or should be None.

## ImageField.update_dimension_fields#if:file/else/assign:width {lead}
No file, so clear dimensions fields.

## ImageField.update_dimension_fields#if:self.width_field {lead}
Update the width and height fields.
