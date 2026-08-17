---
style: plain
---

## subclass_exception {doc}

    Create exception subclass. Used by ModelBase below.

    The exception is created in a way that allows it to be pickled, assuming
    that the returned exception class will be added as an attribute to the
    'attached_to' class.
    

## _has_contribute_to_class#return {lead}
Only call contribute_to_class() if it's bound.

## ModelBase {doc}
Metaclass for all models.

## ModelBase.__new__#assign:parents {lead}
Also ensure initialization is only performed for subclasses of Model
(excluding Model class itself).

## ModelBase.__new__#assign:module {lead}
Create the class.

## ModelBase.__new__#assign:contributable_attrs {lead}
Pass all attrs without a (Django-specific) contribute_to_class()
method to type.__new__() so that they're properly initialized
(i.e. __set_name__()).

## ModelBase.__new__#assign:app_config {lead}
Look for an application configuration to attach the model to.

## ModelBase.__new__#if:not abstract/if:base_meta and not base_meta.abstract/if:not hasattr(meta, 'ordering') {lead}
Non-abstract child classes inherit some attributes from their
non-abstract parent (unless an ABC comes before it in the
method resolution order).

## ModelBase.__new__#if:is_proxy and base_meta and base_meta.swapped {lead}
If the model is a proxy, ensure that the base class
hasn't been swapped out.

## ModelBase.__new__#for:obj_name, obj in contributable_attrs.items() {lead}
Add remaining attributes (those with a contribute_to_class() method)
to the class.

## ModelBase.__new__#assign:new_fields {lead}
All the fields of any type declared on this model

## ModelBase.__new__#if:is_proxy {lead}
Basic setup for proxy models.

## ModelBase.__new__#assign:parent_links {lead}
Collect the parent links for multi-table inheritance.

## ModelBase.__new__#for:base in reversed([new_class] + parents)/if:not hasattr(base, '_meta') {lead}
Conceptually equivalent to `if base is Model`.

## ModelBase.__new__#for:base in reversed([new_class] + parents)/if:base != new_class and not base._meta.abstract {lead}
Skip concrete parent classes.

## ModelBase.__new__#for:base in reversed([new_class] + parents)/for:field in base._meta.local_fields {lead}
Locate OneToOneField instances.

## ModelBase.__new__#assign:inherited_attributes {lead}
Track fields inherited from base models.

## ModelBase.__new__#for:base in new_class.mro() {lead}
Do the appropriate setup for any model parents.

## ModelBase.__new__#for:base in new_class.mro()/if:base not in parents or not hasattr(base, '_meta')/call:inherited_attributes.update {lead}
Things without _meta aren't functional models, so they're
uninteresting parents.

## ModelBase.__new__#for:base in new_class.mro()/if:not base._meta.abstract/for:field in parent_fields {lead}
Check for clashes between locally declared fields and those
on the base classes.

## ModelBase.__new__#for:base in new_class.mro()/if:not base._meta.abstract/assign:base {lead}
Concrete classes...

## ModelBase.__new__#for:base in new_class.mro()/if:not base._meta.abstract/if:base_key in parent_links/elif:not is_proxy/if:not hasattr(new_class, attr_name) {lead}
Only add the ptr field if it's not already present;
e.g. migrations will already have it specified

## ModelBase.__new__#for:base in new_class.mro()/if:not base._meta.abstract/else/for:field in parent_fields {lead}
Add fields from abstract base class if it wasn't overridden.

## ModelBase.__new__#for:base in new_class.mro()/if:not base._meta.abstract/else/for:field in parent_fields/if:field.name not in field_names and field.name not in new_class.__dict__ and field.name not in inherited_attributes/if:field.one_to_one {lead}
Replace parent links defined on this base by the new
field. It will be appropriately resolved if required.

## ModelBase.__new__#for:base in new_class.mro()/if:not base._meta.abstract/else/call:new_class._meta.parents.update {lead}
Pass any non-abstract parent classes onto child.

## ModelBase.__new__#for:base in new_class.mro()/for:field in base._meta.private_fields {lead}
Inherit private fields (like GenericForeignKey) from the parent
class

## ModelBase.__new__#assign:new_class._meta.indexes {lead}
Copy indexes so that index names are unique when models extend an
abstract model.

## ModelBase.__new__#if:abstract/assign:attr_meta.abstract {lead}
Abstract base models can't be instantiated and don't appear in
the list of models for an app. We do the final setup for them a
little differently from normal models.

## ModelBase._prepare {doc}
Create some methods once self._meta has been populated.

## ModelBase._prepare#if:opts.order_with_respect_to/if:opts.order_with_respect_to.remote_field {lead}
Defer creating accessors on the foreign class until it has been
created and registered. If remote_field is None, we're ordering
with respect to a GenericForeignKey and don't know what the
foreign class is - we'll add those accessors later in
contribute_to_class().

## ModelBase._prepare#if:cls.__doc__ is None {lead}
Give the class a docstring -- its definition.

## ModelBase._prepare#for:index in cls._meta.indexes {lead}
Set the name of _meta.indexes. This can't be done in
Options.contribute_to_class() because fields haven't been added to
the model at that point.

## ModelState {doc}
Store model instance state.

## ModelState.adding {lead}
If true, uniqueness validation checks will consider this a new, unsaved
object. Necessary for correct validation of new instances of objects with
explicit (non-auto) PKs. This impacts validation only; it has no effect
on the actual save.

## Model.__init__#assign:cls {lead}
Alias some things as locals to avoid repeat global lookups

## Model._state {lead}
Set up the storage for instance state

## Model.__init__#if:len(args) > len(opts.concrete_fields) {lead}
There is a rather weird disparity here; if kwargs, it's set, then args
overrides it. It should be one or the other; don't duplicate the work
The reason for the kwargs check is that standard iterator passes in by
args, and instantiation for iteration is 33% faster.

## Model.__init__#if:len(args) > len(opts.concrete_fields)/raise:IndexError {lead}
Daft, but matches old exception sans the err msg.

## Model.__init__#if:not kwargs/for:val, field in zip(args, fields_iter) {lead}
The ordering of the zip calls matter - zip throws StopIteration
when an iter throws it. So if the first iter throws it, the second
is *not* consumed. We rely on this, so don't change the order
without changing the logic.

## Model.__init__#if:not kwargs/else/assign:fields_iter {lead}
Slower, kwargs-ready version.

## Model.__init__#for:field in fields_iter {lead}
Now we're left with the unprocessed fields that *must* come from
keywords, or default.

## Model.__init__#for:field in fields_iter/if:field.attname not in kwargs and field.column is None {lead}
Virtual field

## Model.__init__#for:field in fields_iter/if:kwargs/if:isinstance(field.remote_field, ForeignObjectRel)/try/assign:rel_obj {lead}
Assume object instance was passed in.

## Model.__init__#for:field in fields_iter/if:kwargs/if:isinstance(field.remote_field, ForeignObjectRel)/try/except:KeyError/try/assign:val {lead}
Object instance wasn't passed in -- must be an ID.

## Model.__init__#for:field in fields_iter/if:kwargs/if:isinstance(field.remote_field, ForeignObjectRel)/else/try/except:KeyError/assign:val {lead}
This is done with an exception rather than the
default argument on pop because we don't want
get_default() to be evaluated, and then not used.
Refs #12057.

## Model.__init__#for:field in fields_iter/if:is_related_object/if:rel_obj is not _DEFERRED {lead}
If we are passed a related instance, set it using the
field.name instead of field.attname (e.g. "user" instead of
"user_id") so that the object gets properly cached (and type
checked) by the RelatedObjectDescriptor.

## Model.__init__#if:kwargs/for:prop in tuple(kwargs)/try/if:prop in property_names or opts.get_field(prop) {lead}
Any remaining kwargs must correspond to properties or
virtual fields.

## Model.__getstate__ {doc}
Hook to allow choosing the attributes to pickle.

## Model.get_deferred_fields {doc}

        Return a set containing names of deferred fields for this instance.
        

## Model.refresh_from_db {doc}

        Reload field values from the database.

        By default, the reloading happens from the database this instance was
        loaded from, or by the read router if this instance wasn't loaded from
        any database. The using parameter will override the default.

        Fields can be used to specify which fields to reload. The fields
        should be an iterable of field attnames. If fields is None, then
        all non-deferred fields are reloaded.

        When accessing deferred fields of an instance, the deferred loading
        of the field will call this method.
        

## Model.refresh_from_db#assign:deferred_fields {lead}
Use provided fields, if not set then reload all non-deferred fields.

## Model.refresh_from_db#for:field in self._meta.concrete_fields/if:field.attname in non_loaded_fields/continue {lead}
This field wasn't refreshed - skip ahead.

## Model.refresh_from_db#for:field in self._meta.concrete_fields/if:field.is_relation and field.is_cached(self) {lead}
Clear cached foreign keys.

## Model.refresh_from_db#for:field in self._meta.related_objects {lead}
Clear cached relations.

## Model.serializable_value {doc}

        Return the value of the field name for this instance. If the field is
        a foreign key, return the id value instead of the object. If there's
        no Field object with this name on the model, return the model
        attribute's value.

        Used to serialize a field's value (in the serializer, or form output,
        for example). Normally, you would just access the attribute directly
        and not use this method.
        

## Model.save {doc}

        Save the current instance. Override this in a subclass if you want to
        control the saving process.

        The 'force_insert' and 'force_update' parameters can be used to insist
        that the "save" must be an SQL insert or update (or equivalent for
        non-SQL backends), respectively. Normally, they should not be set.
        

## Model.save#if:update_fields is not None/if:not update_fields {lead}
If update_fields is empty, skip the save. We do also check for
no-op saves later on for inheritance cases. This bailout is
still needed for skipping signal sending.

## Model.save#if:update_fields is not None/elif:not force_insert and deferred_fields and using == self._state.db {lead}
If saving to the same database, and this model is deferred, then
automatically do an "update_fields" save on the loaded fields.

## Model.save_base {doc}

        Handle the parts of saving which should be done only once per save,
        yet need to be done in raw saves, too. This includes some sanity
        checks and signal sending.

        The 'raw' argument is telling save_base not to save any parent
        models and not to do any changes to the values before save. This
        is used by fixture loading.
        

## Model.save_base#if:cls._meta.proxy {lead}
Skip proxies, but keep the origin as the proxy model.

## Model.save_base#if:meta.parents {lead}
A transaction isn't needed if one query is issued.

## Model.save_base#assign:self._state.db {lead}
Store the database on which the object was saved

## Model.save_base#assign:self._state.adding {lead}
Once saved, this is no longer a to-be-added instance.

## Model.save_base#if:not meta.auto_created~2 {lead}
Signal that the save is complete

## Model._save_parents {doc}
Save all the parents of cls using values from self.

## Model._save_parents#for:parent, field in meta.parents.items()/if:field and getattr(self, parent._meta.pk.attname) is None and getattr(self, field.attname) is not None {lead}
Make sure the link fields are synced between parent and self.

## Model._save_parents#for:parent, field in meta.parents.items()/if:field {lead}
Set the parent's PK value to self.

## Model._save_parents#for:parent, field in meta.parents.items()/if:field/if:field.is_cached(self) {lead}
Since we didn't have an instance of the parent handy set
attname directly, bypassing the descriptor. Invalidate
the related object cache, in case it's been accidentally
populated. A fresh instance will be re-built from the
database if necessary.

## Model._save_table {doc}

        Do the heavy-lifting involved in saving. Update or insert the data
        for a single table.
        

## Model._save_table#if:not raw and not force_insert and self._state.adding and meta.pk.default and meta.pk.default is not NOT_PROVIDED {lead}
Skip an UPDATE when adding an instance and primary key has a default.

## Model._save_table#if:pk_set and not force_insert {lead}
If possible, try an UPDATE. If that doesn't update anything, do an INSERT.

## Model._save_table#if:not updated/if:meta.order_with_respect_to/assign:field {lead}
If this is a model with an order_with_respect_to
autopopulate the _order field

## Model._do_update {doc}

        Try to update the model. Return True if the model was updated (if an
        update query was done and a matching row was found in the DB).
        

## Model._do_update#if:not values/return {lead}
We can end up here when saving a model in inheritance chain where
update_fields doesn't target any field in current model. In that
case we just say the update succeeded. Another case ending up here
is a model with just PK - in that case check that the PK still
exists.

## Model._do_update#if:self._meta.select_on_save and not forced_update/return {lead}
It may happen that the object is deleted from the DB right after
this check, causing the subsequent UPDATE to return zero matching
rows. The same result can occur in some rare cases when the
database returns zero despite the UPDATE being executed
successfully (a row is matched and updated). In order to
distinguish these two cases, the object's existence in the
database is again checked for if the UPDATE query returns 0.

## Model._do_insert {doc}

        Do an INSERT. If returning_fields is defined then this method should
        return the newly created data for the model.
        

## Model._prepare_related_fields_for_save#for:field in self._meta.concrete_fields {lead}
Ensure that a model instance without a PK hasn't been assigned to
a ForeignKey or OneToOneField on this model. If the field is
nullable, allowing the save would result in silent data loss.

## Model._prepare_related_fields_for_save#for:field in self._meta.concrete_fields/if:field.is_relation and field.is_cached(self) {lead}
If the related field isn't cached, then an instance hasn't been
assigned and there's no need to worry about this check.

## Model._prepare_related_fields_for_save#for:field in self._meta.concrete_fields/if:field.is_relation and field.is_cached(self)/if:obj.pk is None {lead}
A pk may have been assigned manually to a model instance not
saved to the database (or auto-generated in a case like
UUIDField), but we allow the save to proceed and rely on the
database to raise an IntegrityError if applicable. If
constraints aren't supported by the database, there's the
unavoidable risk of data corruption.

## Model._prepare_related_fields_for_save#for:field in self._meta.concrete_fields/if:field.is_relation and field.is_cached(self)/if:obj.pk is None/if:not field.remote_field.multiple {lead}
Remove the object from a related instance cache.

## Model._prepare_related_fields_for_save#for:field in self._meta.concrete_fields/if:field.is_relation and field.is_cached(self)/if:obj.pk is None/elif:getattr(self, field.attname) in field.empty_values/call:setattr {lead}
Use pk from related object if it has been saved after
an assignment.

## Model._prepare_related_fields_for_save#for:field in self._meta.concrete_fields/if:field.is_relation and field.is_cached(self)/if:getattr(obj, field.target_field.attname) != getattr(self, field.attname) {lead}
If the relationship's pk/to_field was changed, clear the
cached relationship.

## Model._get_FIELD_display#return {lead}
force_str() to coerce lazy strings.

## Model.clean {doc}

        Hook for doing any extra model-wide validation after clean() has been
        called on every field by self.clean_fields. Any ValidationError raised
        by this method will not be associated with a particular field; it will
        have a special-case association with the field defined by NON_FIELD_ERRORS.
        

## Model.validate_unique {doc}

        Check unique constraints on the model and raise ValidationError if any
        failed.
        

## Model._get_unique_checks {doc}

        Return a list of checks to perform. Since validate_unique() could be
        called from a ModelForm, some fields may have been excluded; we can't
        perform a unique check on a model that is missing fields involved
        in that check. Fields that did not validate should also be excluded,
        but they need to be passed in via the exclude argument.
        

## Model._get_unique_checks#for:model_class, unique_together in unique_togethers/for:check in unique_together/if:not any(name in exclude for name in check)/call:unique_checks.append {lead}
Add the check if the field isn't excluded.

## Model._get_unique_checks#assign:date_checks {lead}
These are checks for the unique_for_<date/year/month>.

## Model._get_unique_checks#assign:fields_with_class {lead}
Gather a list of checks for fields declared as unique and add them to
the list of checks.

## Model._perform_unique_checks#for:model_class, unique_check in unique_checks/assign:lookup_kwargs {lead}
Try to look up an existing object with the same values as this
object's values for all the unique field.

## Model._perform_unique_checks#for:model_class, unique_check in unique_checks/for:field_name in unique_check/if:lookup_value is None or (lookup_value == '' and connection.features.interprets_empty_strings_as_nulls) {lead}
TODO: Handle multiple backends with different feature flags.

## Model._perform_unique_checks#for:model_class, unique_check in unique_checks/for:field_name in unique_check/if:lookup_value is None or (lookup_value == '' and connection.features.interprets_empty_strings_as_nulls)/continue {lead}
no value, skip the lookup

## Model._perform_unique_checks#for:model_class, unique_check in unique_checks/for:field_name in unique_check/if:f.primary_key and not self._state.adding/continue {lead}
no need to check for unique primary key when editing

## Model._perform_unique_checks#for:model_class, unique_check in unique_checks/if:len(unique_check) != len(lookup_kwargs) {lead}
some fields were skipped, no reason to do the check

## Model._perform_unique_checks#for:model_class, unique_check in unique_checks/assign:model_class_pk {lead}
Exclude the current object from the query if we are editing an
instance (as opposed to creating a new one)
Note that we need to use the pk as defined by model_class, not
self.pk. These can be different fields because model inheritance
allows single model to have effectively multiple primary keys.
Refs #17615.

## Model._perform_date_checks#for:model_class, lookup_type, field, unique_for in date_checks/assign:date {lead}
there's a ticket to add a date lookup, we can remove this special
case if that makes it's way in

## Model._perform_date_checks#for:model_class, lookup_type, field, unique_for in date_checks/if:not self._state.adding and self.pk is not None {lead}
Exclude the current object from the query if we are editing an
instance (as opposed to creating a new one)

## Model.unique_error_message#if:len(unique_check) == 1 {lead}
A unique field

## Model.unique_error_message#if:len(unique_check) == 1/else {lead}
unique_together

## Model.full_clean {doc}

        Call clean_fields(), clean(), and validate_unique() on the model.
        Raise a ValidationError for any errors that occur.
        

## Model.full_clean#try~2 {lead}
Form.clean() is run even if other validation fails, so do the
same with Model.clean() for consistency.

## Model.full_clean#if:validate_unique {lead}
Run unique checks, but only for fields that passed validation.

## Model.clean_fields {doc}

        Clean all fields and raise a ValidationError containing a dict
        of all validation errors if any occur.
        

## Model.clean_fields#for:f in self._meta.fields/assign:raw_value {lead}
Skip validation for empty fields with blank=True. The developer
is responsible for making sure they have a valid value.

## Model.check#if:not cls._meta.swapped/if:not clash_errors {lead}
If there are field name clashes, hide consequent column name
clashes.

## Model._check_default_pk#if:not cls._meta.abstract and cls._meta.pk.auto_created and not ( isinstance(cls._meta.pk, OneToOneField) and cls._meta.pk.remote_field.parent_link ) and not settings.is_overridden('DEFAULT_AUTO_FIELD') and cls._meta.app_config and not cls._meta.app_config._is_default_auto_field_overridden/return {lead}
Inherited PKs are checked in parents models.

## Model._check_swappable {doc}
Check if the swapped model exists.

## Model._check_managers {doc}
Perform all manager checks.

## Model._check_fields {doc}
Perform all field checks.

## Model._check_m2m_through_same_relationship {doc}
 Check if no relationship model is used by more than one m2m field.
        

## Model._check_m2m_through_same_relationship#assign:fields~2 {lead}
Skip when the target model wasn't found.

## Model._check_m2m_through_same_relationship#assign:fields~3 {lead}
Skip when the relationship model wasn't found.

## Model._check_id_field {doc}
Check if `id` field is a primary key.

## Model._check_id_field#if:fields and not fields[0].primary_key and cls._meta.pk.name == 'id' {lead}
fields is empty or consists of the invalid "id" field

## Model._check_field_name_clashes {doc}
Forbid field shadowing in multi-table inheritance.

## Model._check_field_name_clashes#assign:used_fields {trail}
name or attname -> field

## Model._check_field_name_clashes#for:parent in cls._meta.get_parent_list()~1 {lead}
Check that multi-inheritance doesn't cause field name shadowing.

## Model._check_field_name_clashes#for:parent in cls._meta.get_parent_list()~2 {lead}
Check that fields defined in the model don't clash with fields from
parents, including auto-generated fields like multi-table inheritance
child accessors.

## Model._check_field_name_clashes#for:f in cls._meta.local_fields/assign:id_conflict {lead}
Note that we may detect clash between user-defined non-unique
field "id" and automatically added unique field "id", both
defined at the same model. This special case is considered in
_check_id_field and here we ignore it.

## Model._check_column_name_clashes#assign:used_column_names {lead}
Store a list of column names which have already been used by other fields.

## Model._check_column_name_clashes#for:f in cls._meta.local_fields/if:column_name and column_name in used_column_names {lead}
Ensure the column name is not already in use.

## Model._check_index_together {doc}
Check the value of "index_together" option.

## Model._check_unique_together {doc}
Check the value of "unique_together" option.

## Model._check_indexes {doc}
Check fields, names, and conditions of indexes.

## Model._check_indexes#for:index in cls._meta.indexes/if:index.name[0] == '_' or index.name[0].isdigit() {lead}
Index name can't start with an underscore or a number, restricted
for cross-database compatibility with Oracle.

## Model._check_local_fields#assign:forward_fields_map {lead}
In order to avoid hitting the relation tree prematurely, we use our
own fields_map instead of using get_field()

## Model._check_ordering {doc}

        Check "ordering" option -- is it a list of strings and do all fields
        exist?
        

## Model._check_ordering#assign:fields~2 {lead}
Skip expressions and '?' fields.

## Model._check_ordering#assign:fields~3 {lead}
Convert "-field" to "field".

## Model._check_ordering#assign:_fields {lead}
Separate related fields and non-related fields.

## Model._check_ordering#for:field in related_fields {lead}
Check related fields.

## Model._check_ordering#for:field in related_fields/for:part in field.split(LOOKUP_SEP)/try/if:part == 'pk' {lead}
pk is an alias that won't be found by opts.get_field.

## Model._check_ordering#assign:fields~5 {lead}
Skip ordering on pk. This is always a valid order_by field
but is an alias and therefore won't be found by opts.get_field.

## Model._check_ordering#assign:invalid_fields {lead}
Check for invalid or nonexistent fields in ordering.

## Model._check_ordering#assign:opts {lead}
Any field name that is not present in field_names does not exist.
Also, ordering by m2m fields is not allowed.

## Model._check_long_column_names {doc}

        Check that any auto-generated column names are shorter than the limits
        for each database in which the model will be created.
        

## Model._check_long_column_names#for:db in databases {lead}
Find the minimum max allowed length among all specified db_aliases.

## Model._check_long_column_names#for:db in databases/if:not router.allow_migrate_model(db, cls) {lead}
skip databases where the model won't be created

## Model._check_long_column_names#for:f in cls._meta.local_fields/if:f.db_column is None and column_name is not None and len(column_name) > allowed_len {lead}
Check if auto-generated name for the field is too long
for the database.

## Model._check_long_column_names#for:f in cls._meta.local_many_to_many/if:isinstance(f.remote_field.through, str) {lead}
Skip nonexistent models.

## Model._check_long_column_names#for:f in cls._meta.local_many_to_many/for:m2m in f.remote_field.through._meta.local_fields {lead}
Check if auto-generated name for the M2M field is too long
for the database.

## Model._check_constraints#for:db in databases/for:field_name, *lookups in references/if:field_name != 'pk' {lead}
pk is an alias that won't be found by opts.get_field.

## Model._check_constraints#for:db in databases/for:field_name, *lookups in references/if:not lookups/continue {lead}
If it has no lookups it cannot result in a JOIN.

## Model._check_constraints#for:db in databases/for:field_name, *lookups in references/assign:first_lookup {lead}
JOIN must happen at the first lookup.

## method_set_order {lead~1}
\###########################################
HELPER FUNCTIONS (CURRIED MODEL METHODS) #
\###########################################

## method_set_order {lead~2}
ORDERING METHODS #########################

## model_unpickle {lead}
\#######
MISC #
\#######

## model_unpickle {doc}
Used to unpickle Model subclasses with deferred fields.

## model_unpickle#if:isinstance(model_id, tuple)/else/assign:model {lead}
Backwards compat - the model was cached directly in earlier versions.
