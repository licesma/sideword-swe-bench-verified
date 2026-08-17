---
style: plain
---

## <module> {doc}

Helper functions for creating Form classes from Django models
and database field objects.


## construct_instance {doc}

    Constructs and returns a model instance from the bound ``form``'s
    ``cleaned_data``, but does not save the returned instance to the
    database.
    

## construct_instance#for:f in opts.fields/if:f.has_default() and form[f.name].field.widget.value_omitted_from_data(form.data, form.files, form.add_prefix(f.name)) {lead}
Leave defaults for fields that aren't in POST data, except for
checkbox inputs because they don't appear in POST data if not checked.

## construct_instance#for:f in opts.fields/if:isinstance(f, models.FileField) {lead}
Defer saving file-type fields until after the other fields, so a
callable upload_to can use the values from other fields.

## model_to_dict {lead}
ModelForms #################################################################

## model_to_dict {doc}

    Returns a dict containing the data in ``instance`` suitable for passing as
    a Form's ``initial`` keyword argument.

    ``fields`` is an optional list of field names. If provided, only the named
    fields will be included in the returned dict.

    ``exclude`` is an optional list of field names. If provided, the named
    fields will be excluded from the returned dict, even if they are listed in
    the ``fields`` argument.
    

## fields_for_model {doc}

    Returns a ``OrderedDict`` containing form fields for the given model.

    ``fields`` is an optional list of field names. If provided, only the named
    fields will be included in the returned fields.

    ``exclude`` is an optional list of field names. If provided, the named
    fields will be excluded from the returned fields, even if they are listed
    in the ``fields`` argument.

    ``widgets`` is a dictionary of model field names mapped to a widget.

    ``formfield_callback`` is a callable that takes a model field and returns
    a form field.

    ``localized_fields`` is a list of names of fields which should be localized.

    ``labels`` is a dictionary of model field names mapped to a label.

    ``help_texts`` is a dictionary of model field names mapped to a help text.

    ``error_messages`` is a dictionary of model field names mapped to a
    dictionary of error messages.

    ``field_classes`` is a dictionary of model field names mapped to a form
    field class.
    

## fields_for_model#import:django.db.models.fields {lead}
Avoid circular import

## ModelFormMetaclass.__new__#for:opt in ['fields', 'exclude', 'localized_fields'] {lead}
We check if a string was passed to `fields` or `exclude`,
which is likely to be a mistake where the user typed ('foo') instead
of ('foo',)

## ModelFormMetaclass.__new__#if:opts.model/if:opts.fields is None and opts.exclude is None {lead}
If a model is defined, extract form fields from it.

## ModelFormMetaclass.__new__#if:opts.model/if:opts.fields == ALL_FIELDS/assign:opts.fields {lead}
Sentinel for fields_for_model to indicate "get the list of
fields from the model"

## ModelFormMetaclass.__new__#if:opts.model/assign:none_model_fields {lead}
make sure opts.fields doesn't specify an invalid field

## ModelFormMetaclass.__new__#if:opts.model/call:fields.update {lead}
Override default model fields with any custom declared ones
(plus, include all the other declared fields).

## BaseModelForm.instance {lead}
if we didn't get an instance, instantiate a new one

## BaseModelForm.__init__#if:initial is not None {lead}
if initial was provided, it should override the values from instance

## BaseModelForm._validate_unique {lead}
self._validate_unique will be set to True by BaseModelForm.clean().
It is False by default so overriding self.clean() and failing to call
super will stop validate_unique from being called.

## BaseModelForm.__init__#for:field_name in self.fields {lead}
Apply ``limit_choices_to`` to each field.

## BaseModelForm._get_validation_exclusions {doc}

        For backwards-compatibility, several types of fields need to be
        excluded from model validation. See the following tickets for
        details: #12507, #12521, #12553
        

## BaseModelForm._get_validation_exclusions#for:f in self.instance._meta.fields {lead}
Build up a list of fields that should be excluded from model field
validation and unique checks.

## BaseModelForm._get_validation_exclusions#for:f in self.instance._meta.fields/if:field not in self.fields {lead}
Exclude fields that aren't on the form. The developer may be
adding these values to the model after form validation.

## BaseModelForm._get_validation_exclusions#for:f in self.instance._meta.fields/if:field not in self.fields/elif:self._meta.fields and field not in self._meta.fields {lead}
Don't perform model validation on fields that were defined
manually on the form and excluded via the ModelForm's Meta
class. See #12901.

## BaseModelForm._get_validation_exclusions#for:f in self.instance._meta.fields/if:field not in self.fields/elif:field in self._errors.keys() {lead}
Exclude fields that failed form validation. There's no need for
the model fields to validate them as well.

## BaseModelForm._get_validation_exclusions#for:f in self.instance._meta.fields/if:field not in self.fields/else {lead}
Exclude empty fields that are not required by the form, if the
underlying model field is required. This keeps the model field
from raising a required error. Note: don't exclude the field from
validation if the model field allows blanks. If it does, the blank
value may be included in a unique check, so cannot be excluded
from validation.

## BaseModelForm._update_errors#assign:opts {lead}
Override any validation error messages defined at the model level
with those defined at the form level.

## BaseModelForm._update_errors#if:hasattr(errors, 'error_dict') {lead}
Allow the model generated by construct_instance() to raise
ValidationError and have them handled in the same way as others.

## BaseModelForm._post_clean#for:name, field in self.fields.items() {lead}
Foreign Keys being used to represent inline relationships
are excluded from basic field value validation. This is for two
reasons: firstly, the value may not be supplied (#12507; the
case of providing new values to the admin); secondly the
object being referred to may not yet fully exist (#12749).
However, these fields *must* be included in uniqueness checks,
so this can't be part of _get_validation_exclusions().

## BaseModelForm._post_clean#if:self._validate_unique {lead}
Validate uniqueness if needed.

## BaseModelForm.validate_unique {doc}

        Calls the instance's validate_unique() method and updates the form's
        validation errors if any were raised.
        

## BaseModelForm._save_m2m {doc}

        Save the many-to-many fields and generic relations for this form.
        

## BaseModelForm._save_m2m#for:f in chain(opts.many_to_many, opts.private_fields) {lead}
Note that for historical reasons we want to include also
private_fields here. (GenericRelation was previously a fake
m2m field).

## BaseModelForm.save {doc}

        Save this form's self.instance object if commit=True. Otherwise, add
        a save_m2m() method to the form which can be called after the instance
        is saved manually at a later time. Return the model instance.
        

## BaseModelForm.save#if:commit/call:self.instance.save {lead}
If committing, save the instance and the m2m data immediately.

## BaseModelForm.save_m2m {lead}
If not committing, add a method to the form to allow deferred
saving of m2m data.

## modelform_factory {doc}

    Returns a ModelForm containing form fields for the given model.

    ``fields`` is an optional list of field names. If provided, only the named
    fields will be included in the returned fields. If omitted or '__all__',
    all fields will be used.

    ``exclude`` is an optional list of field names. If provided, the named
    fields will be excluded from the returned fields, even if they are listed
    in the ``fields`` argument.

    ``widgets`` is a dictionary of model field names mapped to a widget.

    ``localized_fields`` is a list of names of fields which should be localized.

    ``formfield_callback`` is a callable that takes a model field and returns
    a form field.

    ``labels`` is a dictionary of model field names mapped to a label.

    ``help_texts`` is a dictionary of model field names mapped to a help text.

    ``error_messages`` is a dictionary of model field names mapped to a
    dictionary of error messages.

    ``field_classes`` is a dictionary of model field names mapped to a form
    field class.
    

## modelform_factory#param:field_classes {post}
Create the inner Meta class. FIXME: ideally, we should be able to
construct a ModelForm without creating and passing in a temporary
inner class.

## modelform_factory#assign:attrs {lead}
Build up a list of attributes that the Meta object will have.

## modelform_factory#assign:parent {lead}
If parent form class already has an inner Meta, the Meta we're
creating needs to inherit from the parent's inner meta.

## modelform_factory#assign:class_name {lead}
Give this new form class a reasonable name.

## modelform_factory#assign:form_class_attrs {lead}
Class attributes for the new form class.

## modelform_factory#return {lead}
Instantiate type(form) in order to use the same metaclass as form.

## BaseModelFormSet {lead}
ModelFormSets ##############################################################

## BaseModelFormSet {doc}

    A ``FormSet`` for editing a queryset and/or adding new objects to it.
    

## BaseModelFormSet.unique_fields {lead}
Set of fields that must be unique among forms of this set.

## BaseModelFormSet.initial_form_count {doc}
Returns the number of forms that are required in this FormSet.

## BaseModelFormSet._get_to_python {doc}

        If the field is a related field, fetch the concrete field's (that
        is, the ultimate pointed-to field's) to_python.
        

## BaseModelFormSet._construct_form#if:i >= self.initial_form_count() and self.initial_extra/try {lead}
Set initial values for extra forms

## BaseModelFormSet.get_queryset#if:not hasattr(self, '_queryset')/if:not qs.ordered {lead}
If the queryset isn't already ordered we need to add an
artificial ordering here to make sure that all formsets
constructed from this queryset have the same form order.

## BaseModelFormSet._queryset {lead}
Removed queryset limiting here. As per discussion re: #13023
on django-dev, max_num should not prevent existing
related objects/inlines from being displayed.

## BaseModelFormSet.save_new {doc}
Saves and returns a new model instance for the given form.

## BaseModelFormSet.save_existing {doc}
Saves and returns an existing model instance for the given form.

## BaseModelFormSet.delete_existing {doc}
Deletes an existing model instance.

## BaseModelFormSet.save {doc}
Saves model instances for every form, adding and changing instances
        as necessary, and returns the list of instances.
        

## BaseModelFormSet.validate_unique#assign:all_unique_checks {lead}
Collect unique_checks and date_checks to run from all the forms.

## BaseModelFormSet.validate_unique#for:uclass, unique_check in all_unique_checks {lead}
Do each of the unique checks (unique and unique_together)

## BaseModelFormSet.validate_unique#for:uclass, unique_check in all_unique_checks/for:form in valid_forms/assign:row_data~1 {lead}
Get the data for the set of fields that must be unique among the forms.

## BaseModelFormSet.validate_unique#for:uclass, unique_check in all_unique_checks/for:form in valid_forms/assign:row_data~2 {lead}
Reduce Model instances to their primary key values

## BaseModelFormSet.validate_unique#for:uclass, unique_check in all_unique_checks/for:form in valid_forms/if:row_data and None not in row_data/if:row_data in seen_data {lead}
if we've already seen it then we have a uniqueness failure

## BaseModelFormSet.validate_unique#for:uclass, unique_check in all_unique_checks/for:form in valid_forms/if:row_data and None not in row_data/if:row_data in seen_data/call:errors.append {lead}
poke error messages into the right places and mark
the form as invalid

## BaseModelFormSet.validate_unique#for:uclass, unique_check in all_unique_checks/for:form in valid_forms/if:row_data and None not in row_data/if:row_data in seen_data/for:field in unique_check {lead}
remove the data from the cleaned_data dict since it was invalid

## BaseModelFormSet.validate_unique#for:uclass, unique_check in all_unique_checks/for:form in valid_forms/if:row_data and None not in row_data/call:seen_data.add {lead}
mark the data as seen

## BaseModelFormSet.validate_unique#for:date_check in all_date_checks {lead}
iterate over each of the date checks now

## BaseModelFormSet.validate_unique#for:date_check in all_date_checks/for:form in valid_forms/if:form.cleaned_data and form.cleaned_data[field] is not None and form.cleaned_data[unique_for] is not None {lead}
see if we have data for both fields

## BaseModelFormSet.validate_unique#for:date_check in all_date_checks/for:form in valid_forms/if:form.cleaned_data and form.cleaned_data[field] is not None and form.cleaned_data[unique_for] is not None/if:lookup == 'date' {lead}
if it's a date lookup we need to get the data for all the fields

## BaseModelFormSet.validate_unique#for:date_check in all_date_checks/for:form in valid_forms/if:form.cleaned_data and form.cleaned_data[field] is not None and form.cleaned_data[unique_for] is not None/if:lookup == 'date'/else {lead}
otherwise it's just the attribute on the date/datetime
object

## BaseModelFormSet.validate_unique#for:date_check in all_date_checks/for:form in valid_forms/if:form.cleaned_data and form.cleaned_data[field] is not None and form.cleaned_data[unique_for] is not None/if:data in seen_data {lead}
if we've already seen it then we have a uniqueness failure

## BaseModelFormSet.validate_unique#for:date_check in all_date_checks/for:form in valid_forms/if:form.cleaned_data and form.cleaned_data[field] is not None and form.cleaned_data[unique_for] is not None/if:data in seen_data/call:errors.append {lead}
poke error messages into the right places and mark
the form as invalid

## BaseModelFormSet.validate_unique#for:date_check in all_date_checks/for:form in valid_forms/if:form.cleaned_data and form.cleaned_data[field] is not None and form.cleaned_data[unique_for] is not None/if:data in seen_data/del:form.cleaned_data[field] {lead}
remove the data from the cleaned_data dict since it was invalid

## BaseModelFormSet.validate_unique#for:date_check in all_date_checks/for:form in valid_forms/if:form.cleaned_data and form.cleaned_data[field] is not None and form.cleaned_data[unique_for] is not None/call:seen_data.add {lead}
mark the data as seen

## BaseModelFormSet.save_existing_objects#for:form in self.initial_forms/if:form in forms_to_delete/if:obj.pk is None {lead}
If the pk is None, it means that the object can't be
deleted again. Possible reason for this is that the
object was already deleted from the DB. Refs #14877.

## BaseModelFormSet.save_new_objects#for:form in self.extra_forms/if:self.can_delete and self._should_delete_form(form) {lead}
If someone has marked an add form for deletion, don't save the
object.

## BaseModelFormSet.add_fields {doc}
Add a hidden field for the object's primary key.

## BaseModelFormSet.add_fields#assign:self._pk_field {post}
If a pk isn't editable, then it won't be on the form, so we need to
add it here so we can tell which object is which when we get the
data back. Generally, pk.editable should be false, but for some
reason, auto_created pk fields and AutoField's editable attribute is
True, so check for that as well.

## BaseModelFormSet.add_fields#if:pk_is_not_editable(pk) or pk.name not in form.fields/if:form.is_bound/assign:pk_value {lead}
If we're adding the related instance, ignore its primary key
as it could be an auto-generated default which isn't actually
in the database.

## modelformset_factory {doc}

    Returns a FormSet class for the given Django model class.
    

## BaseInlineFormSet {lead}
InlineFormSets #############################################################

## BaseInlineFormSet {doc}
A formset for child objects related to a parent.

## BaseInlineFormSet.__init__#if:self.form._meta.fields and self.fk.name not in self.form._meta.fields {lead}
Add the generated field to form._meta.fields if it's defined to make
sure validation isn't skipped on that field.

## BaseInlineFormSet._construct_form#if:self.save_as_new/assign:form.data[form.add_prefix(self._pk_field.name)] {lead}
Remove the primary key from the form's data, we are only
creating new instances

## BaseInlineFormSet._construct_form#if:self.save_as_new/assign:form.data[form.add_prefix(self.fk.name)] {lead}
Remove the foreign key from the form's data

## BaseInlineFormSet._construct_form#assign:fk_value {lead}
Set the fk value here so that the form can do its validation.

## BaseInlineFormSet.save_new#call:setattr~1 {lead}
Ensure the latest copy of the related instance is present on each
form (it may have been saved after the formset was originally
instantiated).

## BaseInlineFormSet.save_new#assign:obj {lead}
Use commit=False so we can assign the parent key afterwards, then
save the object.

## BaseInlineFormSet.save_new#if:commit and hasattr(form, 'save_m2m') {lead}
form.save_m2m() can be called via the formset later on if commit=False

## BaseInlineFormSet.add_fields#if:self._pk_field == self.fk/else/assign:name {lead}
The foreign key field might not be on the form, so we poke at the
Model field to get the label, since we need that for error messages.

## BaseInlineFormSet.add_fields#if:self.instance._state.adding {lead}
If we're adding a new object, ignore a parent's auto-generated key
as it will be regenerated on the save request.

## _get_foreign_key {doc}

    Finds and returns the ForeignKey from model to parent if there is one
    (returns None if can_fail is True and no such field exists). If fk_name is
    provided, assume it is the name of the ForeignKey field. Unless can_fail is
    True, an exception is raised if there is no ForeignKey from model to
    parent_model.
    

## _get_foreign_key#import:django.db.models {lead}
avoid circular import

## _get_foreign_key#if:fk_name/else/assign:fks_to_parent {lead}
Try to discover what the ForeignKey from model to parent_model is

## inlineformset_factory {doc}

    Returns an ``InlineFormSet`` for the given kwargs.

    You must provide ``fk_name`` if ``model`` has more than one ``ForeignKey``
    to ``parent_model``.
    

## inlineformset_factory#if:fk.unique {lead}
enforce a max_num=1 when the foreign key to the parent model is unique.

## InlineForeignKeyField {lead}
Fields #####################################################################

## InlineForeignKeyField {doc}

    A basic integer field that deals with validating the given value to a
    given parent instance in an inline.
    

## InlineForeignKeyField.clean#if:value in self.empty_values/return {lead}
if there is no value act as we did before.

## InlineForeignKeyField.clean#if:self.to_field {lead}
ensure the we compare the values as equal types.

## ModelChoiceIterator.__iter__#if:not queryset._prefetch_related_lookups {lead}
Can't use iterator() when queryset uses prefetch_related()

## ModelChoiceField {doc}
A ChoiceField whose choices are a model QuerySet.

## ModelChoiceField.default_error_messages {lead}
This class is a subclass of ChoiceField for purity, but it doesn't
actually use any of ChoiceField's implementation.

## ModelChoiceField.__init__#call:Field.__init__ {lead}
Call Field instead of ChoiceField __init__() because we don't need
ChoiceField.__init__().

## ModelChoiceField.limit_choices_to {trail}
limit the queryset later.

## ModelChoiceField.get_limit_choices_to {doc}

        Returns ``limit_choices_to`` for this form field.

        If it is a callable, it will be invoked and the result will be
        returned.
        

## ModelChoiceField.__deepcopy__#assign:result.queryset {lead}
Need to force a new ModelChoiceIterator to be created, bug #11183

## ModelChoiceField.label_from_instance {lead}
this method will be used to create object labels by the QuerySetIterator.
Override it to customize the label.

## ModelChoiceField.label_from_instance {doc}

        This method is used to convert objects into strings; it's used to
        generate the labels for the choices presented by this object. Subclasses
        can override this method to customize the display of the choices.
        

## ModelChoiceField._get_choices#if:hasattr(self, '_choices') {lead}
If self._choices is set, then somebody must have manually set
the property self.choices. In this case, just return self._choices.

## ModelChoiceField._get_choices#return {lead}
Otherwise, execute the QuerySet in self.queryset to determine the
choices dynamically. Return a fresh ModelChoiceIterator that has not been
consumed. Note that we're instantiating a new ModelChoiceIterator *each*
time _get_choices() is called (and, thus, each time self.choices is
accessed) so that we can ensure the QuerySet has not been consumed. This
construct might look complicated but it allows for lazy evaluation of
the queryset.

## ModelMultipleChoiceField {doc}
A MultipleChoiceField whose choices are a model QuerySet.

## ModelMultipleChoiceField.clean#call:self.run_validators {lead}
Since this overrides the inherited ModelChoiceField.clean
we run custom validators here

## ModelMultipleChoiceField._check_values {doc}

        Given a list of possible PK values, returns a QuerySet of the
        corresponding objects. Raises a ValidationError if a given value is
        invalid (not a valid PK, not in the queryset, etc.)
        

## ModelMultipleChoiceField._check_values#try {lead}
deduplicate given values to avoid creating many querysets or
requiring the database backend deduplicate efficiently.

## ModelMultipleChoiceField._check_values#try/except:TypeError/raise:ValidationError {lead}
list of lists isn't hashable, for example
