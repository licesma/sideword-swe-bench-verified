---
style: plain
---

## BLANK_CHOICE_DASH {lead}
The values to use for "blank" in SelectFields. Will be appended to the start
of most "choices" lists.

## _empty {lead}
A guide to Field parameters:

  * name:      The name of the field specified in the model.
  * attname:   The attribute to use on the model object. This is the same as
               "name", except in the case of ForeignKeys, where "_id" is
               appended.
  * db_column: The db_column specified in the model (or None).
  * column:    The database column for this field. This is the same as
               "attname", except if db_column is specified.

Code that introspects values, or does other dynamic things, should use
attname. For example, this gets the primary key value of object "obj":

    getattr(obj, opts.pk.attname)

## Field {doc}
Base class for all field types

## Field.empty_strings_allowed {lead}
Designates whether empty strings fundamentally are allowed at the
database level.

## Field.creation_counter {lead}
These track each time a Field instance is created. Used to retain order.
The auto_creation_counter is used for fields that Django implicitly
creates, creation_counter is used for all user-specified fields.

## Field.default_validators {trail}
Default set of validators

## Field.default_error_messages#key:unique_for_date {lead}
Eg: "Title must be unique for pub_date year"

## Field.hidden {lead}
Field flags

## Field._description {lead}
Generic field type description, usually overridden by subclasses

## Field.verbose_name {trail}
May be set by set_attributes_from_name

## Field._verbose_name {trail}
Store original for deconstruction

## Field.__init__#if:auto_created {lead}
Adjust the appropriate creation counter, and save our local copy.

## Field._validators#arg:validators {trail}
Store for deconstruction later

## Field._error_messages {trail}
Store for deconstruction later

## Field.__str__ {doc}

        Return "app_label.model_label.field_name" for fields attached to
        models.
        

## Field.__repr__ {doc}
Display the module, class, and name of the field.

## Field._check_field_name {doc}

        Check if field name is valid, i.e. 1) does not end with an
        underscore, 2) does not contain "__" and 3) is not "pk".
        

## Field._check_choices#for:choices_group in self.choices {lead}
Expect [group_name, [value, display]]

## Field._check_choices#for:choices_group in self.choices/try~1/except:(TypeError, ValueError)/break {lead}
Containing non-pairs

## Field._check_choices#for:choices_group in self.choices/try~2/except:(TypeError, ValueError)/assign:value, human_name {lead}
No groups, choices in the form [value, display]

## Field._check_choices#for:choices_group in self.choices/if:isinstance(choices_group, str) {lead}
Special case: choices=['ab']

## Field._check_null_allowed_for_primary_keys#if:self.primary_key and self.null and not connection.features.interprets_empty_strings_as_nulls/return {lead}
We cannot reliably check this for backends like Oracle which
consider NULL and '' to be equal (and thus set up
character-based fields a little differently).

## Field.select_format {doc}

        Custom format for select clauses. For example, GIS columns need to be
        selected as AsText(table.col) on MySQL as the table.col data can't be
        used by Django.
        

## Field.deconstruct {doc}

        Return enough information to recreate the field as a 4-tuple:

         * The name of the field on the model, if contribute_to_class() has
           been run.
         * The import path of the field, including the class, e.g.
           django.db.models.IntegerField. This should be the most portable
           version, so less specific may be better.
         * A list of positional arguments.
         * A dict of keyword arguments.

        Note that the positional or keyword arguments must contain values of
        the following types (including inner values of collection types):

         * None, bool, str, int, float, complex, set, frozenset, list, tuple,
           dict
         * UUID
         * datetime.datetime (naive), datetime.date
         * top-level classes, top-level functions - will be referenced by their
           full import path
         * Storage instances - these have their own deconstruct() method

        This is because the values here must be serialized into a text format
        (possibly new Python code, possibly JSON) and these are the only types
        with encoding handlers defined.

        There's no need to return the exact way the field was instantiated this
        time, just ensure that the resulting field is the same - prefer keyword
        arguments over positional ones, and omit parameters with their default
        values.
        

## Field.deconstruct#assign:keywords {lead}
Short-form way of fetching all the default parameters

## Field.deconstruct#for:name, default in possibles.items()/if:name == "choices" and isinstance(value, collections.abc.Iterable) {lead}
Unroll anything iterable for choices into a concrete list

## Field.deconstruct#for:name, default in possibles.items()/if:name in equals_comparison {lead}
Do correct kind of comparison

## Field.deconstruct#assign:path {lead}
Work out path - we shorten it for known Django core fields

## Field.deconstruct#return {lead}
Return basic info - other fields should override this.

## Field.clone {doc}

        Uses deconstruct() to clone a new copy of this Field.
        Will not preserve any class attachments/attribute names.
        

## Field.__eq__#if:isinstance(other, Field) {lead}
Needed for @total_ordering

## Field.__lt__#if:isinstance(other, Field) {lead}
This is needed because bisect does not take a comparison function.
Order by creation_counter first for backward compatibility.

## Field.__lt__#if:isinstance(other, Field)/if:self.creation_counter != other.creation_counter or not hasattr(self, 'model') and not hasattr(other, 'model')/elif:hasattr(self, 'model') != hasattr(other, 'model')/return {trail}
Order no-model fields first

## Field.__lt__#if:isinstance(other, Field)/if:self.creation_counter != other.creation_counter or not hasattr(self, 'model') and not hasattr(other, 'model')/else/return {lead}
creation_counter's are equal, compare only models.

## Field.__deepcopy__#assign:obj {lead}
We don't have to deepcopy very much here, since most things are not
intended to be altered after initial creation.

## Field.__copy__#assign:obj {lead}
We need to avoid hitting __reduce__, so define this
slightly weird copy construct.

## Field.__reduce__ {doc}

        Pickling should return the model._meta.fields instance of the field,
        not a new copy of that field. So, use the app registry to load the
        model and then the field back.
        

## Field.__reduce__#if:not hasattr(self, 'model')/assign:state {lead}
Fields are sometimes used without attaching them to models (for
example in aggregation). In this case give back a plain field
instance. The code below will create a new empty instance of
class self.__class__, then update its dict with self.__dict__
values - so, this is very close to normal pickle.

## Field.__reduce__#if:not hasattr(self, 'model')/call:state.pop {lead}
The _get_default cached_property can't be pickled due to lambda
usage.

## Field.get_pk_value_on_save {doc}

        Hook to generate new PK values on save. This method is called when
        saving instances with no primary key value set. If this method returns
        something else than None, then the returned value is used when saving
        the new instance.
        

## Field.to_python {doc}

        Convert the input value into the expected Python data type, raising
        django.core.exceptions.ValidationError if the data can't be converted.
        Return the converted value. Subclasses should override this.
        

## Field.validators {doc}

        Some validators can't be created at field initialization time.
        This method provides a way to delay their creation until required.
        

## Field.validate {doc}

        Validate value and raise ValidationError if necessary. Subclasses
        should override this to provide validation logic.
        

## Field.validate#if:not self.editable/return {lead}
Skip validation for non-editable fields.

## Field.validate#if:self.choices is not None and value not in self.empty_values/for:option_key, option_value in self.choices/if:isinstance(option_value, (list, tuple))/for:optgroup_key, optgroup_value in option_value {lead}
This is an optgroup, so look inside the group for
options.

## Field.clean {doc}

        Convert the value's type and run validation. Validation errors
        from to_python() and validate() are propagated. Return the correct
        value if no error is raised.
        

## Field.db_check {doc}

        Return the database column check constraint for this field, for the
        provided connection. Works the same way as db_type() for the case that
        get_internal_type() does not map to a preexisting model field.
        

## Field.db_type {doc}

        Return the database column data type for this field, for the provided
        connection.
        

## Field.db_type#assign:data {lead}
The default implementation of this method looks at the
backend-specific data_types dictionary, looking up the field by its
"internal type".

A Field class can implement the get_internal_type() method to specify
which *preexisting* Django Field class it's most similar to -- i.e.,
a custom field might be represented by a TEXT column type, which is
the same as the TextField Django field type, which means the custom
field's get_internal_type() returns 'TextField'.

But the limitation of the get_internal_type() / data_types approach
is that it cannot handle database column types that aren't already
mapped to one of the built-in Django field types. In this case, you
can implement db_type() instead of get_internal_type() to specify
exactly which wacky database column type you want to use.

## Field.rel_db_type {doc}

        Return the data type that a related field pointing to this field should
        use. For example, this method is called by ForeignKey and OneToOneField
        to determine its data type.
        

## Field.cast_db_type {doc}
Return the data type to use in the Cast() function.

## Field.db_parameters {doc}

        Extension of db_type(), providing a range of different return values
        (type, checks). This will look at db_type(), allowing custom model
        fields to override it.
        

## Field.db_returning {doc}

        Private API intended only to be used by Django itself. Currently only
        the PostgreSQL backend supports returning multiple fields on a model.
        

## Field.contribute_to_class {doc}

        Register the field with the model class it belongs to.

        If private_only is True, create a separate instance of this field
        for every subclass of cls, even if cls is not an abstract model.
        

## Field.contribute_to_class#if:self.choices is not None/if:'get_%s_display' % self.name not in cls.__dict__ {lead}
Don't override a get_FOO_display() method defined explicitly on
this class, but don't check methods derived from inheritance, to
allow overriding inherited choices. For more complex inheritance
structures users should override contribute_to_class().

## Field.get_filter_kwargs_for_object {doc}

        Return a dict that when passed as kwargs to self.model.filter(), would
        yield all instances having the same value for this field as obj has.
        

## Field.pre_save {doc}
Return field's value just before saving.

## Field.get_prep_value {doc}
Perform preliminary non-db specific value checks and conversions.

## Field.get_db_prep_value {doc}

        Return field's value prepared for interacting with the database backend.

        Used by the default implementations of get_db_prep_save().
        

## Field.get_db_prep_save {doc}
Return field's value prepared for saving into a database.

## Field.has_default {doc}
Return a boolean of whether this field has a default value.

## Field.get_default {doc}
Return the default value for this field.

## Field._get_default#return {trail}
return empty string

## Field.get_choices {doc}

        Return choices with a default blank choices included, for use
        as <select> choices for this field.
        

## Field.value_to_string {doc}

        Return a string value of this field from the passed obj.
        This is used by the serialization framework.
        

## Field._get_flatchoices {doc}
Flattened version of choices tuple.

## Field.formfield {doc}
Return a django.forms.Field instance for this field.

## Field.formfield#if:self.choices is not None/assign:include_blank {lead}
Fields with choices get special treatment.

## Field.formfield#if:self.choices is not None/for:k in list(kwargs) {lead}
Many of the subclass-specific formfield arguments (min_value,
max_value) don't apply for choice fields, so be sure to only pass
the values that TypedChoiceField will understand.

## Field.value_from_object {doc}
Return the value of this field in the given model instance.

## BooleanField.to_python#if:value in (True, False)/return {lead}
1/0 are equal to True/False. bool() converts former to latter.

## BooleanField.formfield#if:self.choices is not None/else/assign:defaults {lead}
In HTML checkboxes, 'required' means "must be checked" which is
different from the choices case ("must select some value").
required=False allows unchecked checkboxes.

## CharField.formfield#assign:defaults {lead}
Passing max_length to forms.CharField means that the value's length
will be validated twice. This is considered acceptable since we want
the value in the form field (to pass into widget for example).

## CharField.formfield#if:self.null and not connection.features.interprets_empty_strings_as_nulls {lead}
TODO: Handle multiple backends with different feature flags.

## DateTimeCheckMixin._check_mutually_exclusive_options#assign:mutually_exclusive_options {lead}
auto_now, auto_now_add, and default are mutually exclusive
options. The use of more than one of these options together
will trigger an Error

## DateTimeCheckMixin._check_if_value_fixed {lead}
Concrete subclasses use this in their implementations of
_check_fix_default_value().

## DateTimeCheckMixin._check_if_value_fixed {doc}

        Check if the given value appears to have been provided as a "fixed"
        time value, and include a warning in the returned list if it does. The
        value argument must be a date object or aware/naive datetime object. If
        now is provided, it must be a naive datetime object.
        

## DateField._check_fix_default_value {doc}

        Warn that using an actual date or datetime value is probably wrong;
        it's only evaluated on server startup.
        

## DateField._check_fix_default_value#if:isinstance(value, datetime.datetime)/else/return {lead}
No explicit date / datetime value -- no checks necessary

## DateField._check_fix_default_value#return {lead}
At this point, value is a date object.

## DateField.to_python#if:isinstance(value, datetime.datetime)/if:settings.USE_TZ and timezone.is_aware(value)/assign:default_timezone {lead}
Convert aware datetimes to the default time zone
before casting them to dates (#17742).

## DateField.get_db_prep_value#if:not prepared {lead}
Casts dates into the format expected by the backend

## DateTimeField._check_fix_default_value {lead}
__init__ is inherited from DateField

## DateTimeField._check_fix_default_value {doc}

        Warn that using an actual date or datetime value is probably wrong;
        it's only evaluated on server startup.
        

## DateTimeField._check_fix_default_value#return {lead}
No explicit date / datetime value -- no checks necessary.

## DateTimeField.to_python#if:isinstance(value, datetime.date)/if:settings.USE_TZ/call:warnings.warn {lead}
For backwards compatibility, interpret naive datetimes in
local time. This won't work during DST change, but we can't
do much about it, so we let the exceptions percolate up the
call stack.

## DateTimeField.get_prep_value {lead}
contribute_to_class is inherited from DateField, it registers
get_next_by_FOO and get_prev_by_FOO

## DateTimeField.get_prep_value#if:value is not None and settings.USE_TZ and timezone.is_naive(value)/try {lead}
For backwards compatibility, interpret naive datetimes in local
time. This won't work during DST change, but we can't do much
about it, so we let the exceptions percolate up the call stack.

## DateTimeField.get_db_prep_value#if:not prepared {lead}
Casts datetimes into the format expected by the backend

## DurationField {doc}

    Store timedelta objects.

    Use interval on PostgreSQL, INTERVAL DAY TO SECOND on Oracle, and bigint
    of microseconds on other databases.
    

## EmailField.__init__#call:kwargs.setdefault {lead}
max_length=254 to be compliant with RFCs 3696 and 5321

## EmailField.deconstruct#return {lead}
We do not exclude max_length if it matches default as we want to change
the default in future.

## EmailField.formfield#return {lead}
As with CharField, this will cause email validation to be performed
twice.

## IntegerField.validators#assign:validators_ {lead}
These validators can't be added at field initialization time since
they're based on values retrieved from `connection`.

## PositiveIntegerRelDbTypeMixin.rel_db_type {doc}

        Return the data type that a related field pointing to this field should
        use. In most cases, a foreign key pointing to a positive integer
        primary key will have an integer column data type but some databases
        (e.g. MySQL) have an unsigned integer type. In that case
        (related_fields_match_type=True), the primary key should return its
        db_type.
        

## TextField.formfield#return {lead}
Passing max_length to forms.CharField means that the value's length
will be validated twice. This is considered acceptable since we want
the value in the form field (to pass into widget for example).

## TimeField._check_fix_default_value {doc}

        Warn that using an actual date or datetime value is probably wrong;
        it's only evaluated on server startup.
        

## TimeField._check_fix_default_value#if:isinstance(value, datetime.datetime)/elif:isinstance(value, datetime.time)/assign:value {lead}
This will not use the right date in the race condition where now
is just before the date change and value is just past 0:00.

## TimeField._check_fix_default_value#if:isinstance(value, datetime.datetime)/else/return {lead}
No explicit time / datetime value -- no checks necessary

## TimeField._check_fix_default_value#return {lead}
At this point, value is a datetime object.

## TimeField.to_python#if:isinstance(value, datetime.datetime)/return {lead}
Not usually a good idea to pass in a datetime here (it loses
information), but this can be a side-effect of interacting with a
database backend (e.g. Oracle), so we'll be accommodating.

## TimeField.get_db_prep_value#if:not prepared {lead}
Casts times into the format expected by the backend

## URLField.formfield#return {lead}
As with CharField, this will cause URL validation to be performed
twice.

## BinaryField.value_to_string {doc}
Binary data is serialized as base64

## BinaryField.to_python#if:isinstance(value, str) {lead}
If it's a string, it should be base64-encoded data

## AutoFieldMeta {doc}

    Metaclass to maintain backward inheritance compatibility for AutoField.

    It is intended that AutoFieldMixin become public API when it is possible to
    create a non-integer automatically-generated field using column defaults
    stored in the database.

    In many areas Django also relies on using isinstance() to check for an
    automatically-generated field as a subclass of AutoField. A new flag needs
    to be implemented on Field to be used instead.

    When these issues have been addressed, this metaclass could be used to
    deprecate inheritance from AutoField and use of isinstance() with AutoField
    for detecting automatically-generated fields.
    
