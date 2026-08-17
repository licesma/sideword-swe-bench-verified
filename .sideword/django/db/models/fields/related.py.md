---
style: plain
---

## resolve_relation {doc}

    Transform relation into a model or fully-qualified model string of the form
    "app_label.ModelName", relative to scope_model.

    The relation argument can be:
      * RECURSIVE_RELATIONSHIP_CONSTANT, i.e. the string "self", in which case
        the model argument will be returned.
      * A bare model name without an app_label, in which case scope_model's
        app_label will be prepended.
      * An "app_label.ModelName" string.
      * A model class, which will be returned unchanged.
    

## resolve_relation#if:relation == RECURSIVE_RELATIONSHIP_CONSTANT {lead}
Check for recursive relations

## resolve_relation#if:isinstance(relation, six.string_types) {lead}
Look for an "app.Model" relation

## lazy_related_operation {doc}

    Schedule `function` to be called once `model` and all `related_models`
    have been imported and registered with the app registry. `function` will
    be called with the newly-loaded model classes as its positional arguments,
    plus any optional keyword arguments.

    The `model` argument must be a model class. Each subsequent positional
    argument is another model, or a reference to another model - see
    `resolve_relation()` for the various forms these may take. Any relative
    references will be resolved relative to `model`.

    This is a convenience wrapper for `Apps.lazy_model_operation` - the app
    registry model used is the one found in `model._meta.apps`.
    

## add_lazy_relation#call:warnings.warn {post}
Rearrange args for new Apps.lazy_model_operation

## RelatedField {doc}

    Base class that all relational fields inherit from.
    

## RelatedField.one_to_many {lead}
Field flags

## RelatedField.related_model#call:apps.check_models_ready {lead}
Can't cache this property until all the models are loaded.

## RelatedField._check_clashes {doc}

        Check accessor and reverse query name clashes.
        

## RelatedField._check_clashes#if:not isinstance(self.remote_field.model, ModelBase) {lead}
`f.remote_field.model` may be a string instead of a model. Skip if model name is
not resolved.

## RelatedField._check_clashes#assign:rel_opts {lead~1}
Consider that we are checking field `Model.foreign` and the models
are:

    class Target(models.Model):
        model = models.IntegerField()
        model_set = models.IntegerField()

    class Model(models.Model):
        foreign = models.ForeignKey(Target)
        m2m = models.ManyToManyField(Target)

## RelatedField._check_clashes#assign:rel_opts {lead~2}
rel_opts.object_name == "Target"

## RelatedField._check_clashes#assign:rel_is_hidden {lead}
If the field doesn't install a backward relation on the target model
(so `is_hidden` returns True), then there are no clashes to check
and we can skip these fields.

## RelatedField._check_clashes#assign:rel_name {trail}
i. e. "model_set"

## RelatedField._check_clashes#assign:rel_query_name {trail}
i. e. "model"

## RelatedField._check_clashes#assign:field_name {trail}
i. e. "Model.field"

## RelatedField._check_clashes#assign:potential_clashes~1 {lead}
Check clashes between accessor or reverse query name of `field`
and any other field name -- i.e. accessor for Model.foreign is
model_set and it clashes with Target.model_set.

## RelatedField._check_clashes#for:clash_field in potential_clashes~1/assign:clash_name {trail}
i.e. "Target.model_set"

## RelatedField._check_clashes#assign:potential_clashes~2 {lead}
Check clashes between accessors/reverse query names of `field` and
any other field accessor -- i. e. Model.foreign accessor clashes with
Model.m2m accessor.

## RelatedField._check_clashes#for:clash_field in potential_clashes~2/assign:clash_name {lead}
i. e. "Model.m2m"

## RelatedField.db_type#return {lead}
By default related field will not have a column as it relates to
columns from another table.

## RelatedField.get_forward_related_filter {doc}

        Return the keyword arguments that when supplied to
        self.model.object.filter(), would select all instances related through
        this field to the remote obj. This is used to build the querysets
        returned by related descriptors. obj is an instance of
        self.related_field.model.
        

## RelatedField.get_reverse_related_filter {doc}

        Complement to get_forward_related_filter(). Return the keyword
        arguments that when passed to self.related_field.model.object.filter()
        select all instances of self.related_field.model related through
        this field to obj. obj is an instance of self.model.
        

## RelatedField.swappable_setting {doc}

        Get the setting that this is powered from for swapping, or None
        if it's not swapped in / marked with swappable=False.
        

## RelatedField.swappable_setting#if:self.swappable/if:isinstance(self.remote_field.model, six.string_types) {lead}
Work out string form of "to"

## RelatedField.get_limit_choices_to {doc}

        Return ``limit_choices_to`` for this model field.

        If it is a callable, it will be invoked and the result will be
        returned.
        

## RelatedField.formfield {doc}

        Pass ``limit_choices_to`` to the field being constructed.

        Only passes it if there is a type that supports related fields.
        This is a similar strategy used to pass the ``queryset`` to the field
        being constructed.
        

## RelatedField.formfield#if:hasattr(self.remote_field, 'get_related_field')/assign:limit_choices_to {lead}
If this is a callable, do not invoke it here. Just pass
it in the defaults for when the form class will later be
instantiated.

## RelatedField.related_query_name {doc}

        Define the name that can be used to identify this related object in a
        table-spanning query.
        

## RelatedField.target_field {doc}

        When filtering against this relation, returns the field on the remote
        model against which the filtering should happen.
        

## ForeignObject {doc}

    Abstraction of the ForeignKey relation, supports multi-column relations.
    

## ForeignObject.many_to_many {lead}
Field flags

## ForeignObject._check_to_fields_exist#if:isinstance(self.remote_field.model, six.string_types) {lead}
Skip nonexistent models.

## ForeignObject.deconstruct#if:isinstance(self.remote_field.model, six.string_types) {lead}
Work out string form of "to"

## ForeignObject.deconstruct#assign:swappable_setting {lead}
If swappable is True, then see if we're actually pointing to the target
of a swap.

## ForeignObject.deconstruct#if:swappable_setting is not None/if:hasattr(kwargs['to'], "setting_name") {lead}
If it's already a settings reference, error

## ForeignObject.deconstruct#if:swappable_setting is not None/import:django.db.migrations.writer {lead}
Set it

## ForeignObject.get_instance_value_for_fields#for:field in fields/if:field.primary_key {lead}
Gotcha: in some cases (like fixture loading) a model can have
different values in parent_ptr_id and parent's id. So, use
instance.pk (that is, parent_ptr_id) when asked for instance.id.

## ForeignObject.get_extra_descriptor_filter {doc}

        Return an extra filter condition for related object fetching when
        user does 'instance.fieldname', that is the extra filter is used in
        the descriptor of the field.

        The filter should be either a dict usable in .filter(**kwargs) call or
        a Q-object. The condition will be ANDed together with the relation's
        joining columns.

        A parallel method is get_extra_restriction() which is used in
        JOIN and subquery conditions.
        

## ForeignObject.get_extra_restriction {doc}

        Return a pair condition used for joining and subquery pushdown. The
        condition is something that responds to as_sql(compiler, connection)
        method.

        Note that currently referring both the 'alias' and 'related_alias'
        will not work in some conditions, like subquery pushdown.

        A parallel method is get_extra_descriptor_filter() which is used in
        instance.fieldname related object fetching.
        

## ForeignObject.get_path_info {doc}

        Get path from this field to the related model.
        

## ForeignObject.get_reverse_path_info {doc}

        Get path from the related model to this field's model.
        

## ForeignObject.contribute_to_related_class#if:not self.remote_field.is_hidden() and not related.related_model._meta.swapped {lead}
Internal FK's - i.e., those with a related name ending with '+' -
and swapped models don't get a related descriptor.

## ForeignObject.contribute_to_related_class#if:not self.remote_field.is_hidden() and not related.related_model._meta.swapped/if:self.remote_field.limit_choices_to {lead}
While 'limit_choices_to' might be a callable, simply pass
it along for later - this is too early because it's still
model load time.

## ForeignKey {doc}

    Provide a many-to-one relation by adding a column to the local model
    to hold the remote value.

    By default ForeignKey will target the pk of the remote model but this
    behavior can be changed by using the ``to_field`` argument.
    

## ForeignKey.many_to_many {lead}
Field flags

## ForeignKey.__init__#try/else/assign:to_field {lead}
For backwards compatibility purposes, we need to *try* and set
the to_field during FK construction. It won't be guaranteed to
be correct until contribute_to_class is called. Refs #12190.

## ForeignKey.deconstruct#if:self.db_index {lead}
Handle the simpler arguments

## ForeignKey.deconstruct#assign:to_meta {lead}
Rel needs more work.

## ForeignKey.get_reverse_path_info {doc}

        Get path from the related model to this field's model.
        

## ForeignKey.validate#if:not qs.exists()/raise:exceptions.ValidationError {lead}
'pk' is included for backwards compatibility

## ForeignKey.get_default {doc}
Here we check if the default value is an object and return the to_field if so.

## OneToOneField {doc}

    A OneToOneField is essentially the same as a ForeignKey, with the exception
    that it always carries a "unique" constraint with it and the reverse
    relation always returns the object pointed to (since there will only ever
    be one), rather than returning a list.
    

## OneToOneField.many_to_many {lead}
Field flags

## OneToOneField.__init__#if:on_delete is None/elif:not callable(on_delete)/assign:on_delete {trail}
Avoid warning in superclass

## OneToOneField._check_unique#return {lead}
Override ForeignKey since check isn't applicable here.

## create_many_to_many_intermediary_model#return {lead}
Construct and return the new class.

## ManyToManyField {doc}

    Provide a many-to-many relation by using an intermediary model that
    holds two ForeignKey fields pointed at the two sides of the relation.

    Unless a ``through`` model was provided, ManyToManyField will use the
    create_many_to_many_intermediary_model factory to automatically generate
    the intermediary model.
    

## ManyToManyField.many_to_many {lead}
Field flags

## ManyToManyField.__init__#try/except:AttributeError/assign:to {lead}
Class names must be ASCII in Python 2.x, so we forcibly coerce it
here to break early if there's a problem.

## ManyToManyField._check_relationship_model#if:self.remote_field.through not in self.opts.apps.get_models(include_auto_created=True)/call:errors.append {lead}
The relationship model is not installed.

## ManyToManyField._check_relationship_model#if:self.remote_field.through not in self.opts.apps.get_models(include_auto_created=True)/else/assign:to_model {lead}
Set some useful local variables

## ManyToManyField._check_relationship_model#if:self.remote_field.through not in self.opts.apps.get_models(include_auto_created=True)/else/if:self_referential and self.remote_field.symmetrical and not self.remote_field.through._meta.auto_created {lead}
Check symmetrical attribute.

## ManyToManyField._check_relationship_model#if:self.remote_field.through not in self.opts.apps.get_models(include_auto_created=True)/else/if:self_referential {lead}
Count foreign keys in intermediate model

## ManyToManyField._check_relationship_model#if:self.remote_field.through not in self.opts.apps.get_models(include_auto_created=True)/else/if:self_referential/else/assign:seen_from {lead}
Count foreign keys in relationship model

## ManyToManyField._check_relationship_model#if:self.remote_field.through_fields is not None {lead}
Validate `through_fields`.

## ManyToManyField._check_relationship_model#if:self.remote_field.through_fields is not None/if:not (len(self.remote_field.through_fields) >= 2 and self.remote_field.through_fields[0] and self.remote_field.through_fields[1]) {lead}
Validate that we're given an iterable of at least two items
and that none of them is "falsy".

## ManyToManyField._check_relationship_model#if:self.remote_field.through_fields is not None/if:not (len(self.remote_field.through_fields) >= 2 and self.remote_field.through_fields[0] and self.remote_field.through_fields[1])/else {lead}
Validate the given through fields -- they should be actual
fields on the through model, and also be foreign keys to the
expected models.

## ManyToManyField.deconstruct#if:self.db_table is not None {lead}
Handle the simpler arguments.

## ManyToManyField.deconstruct#if:isinstance(self.remote_field.model, six.string_types) {lead}
Rel needs more work.

## ManyToManyField.deconstruct#assign:swappable_setting {lead}
If swappable is True, then see if we're actually pointing to the target
of a swap.

## ManyToManyField.deconstruct#if:swappable_setting is not None/if:hasattr(kwargs['to'], "setting_name") {lead}
If it's already a settings reference, error.

## ManyToManyField._get_path_info {doc}

        Called by both direct and indirect m2m traversal.
        

## ManyToManyField._get_m2m_db_table {doc}

        Function that can be curried to provide the m2m table name for this
        relation.
        

## ManyToManyField._get_m2m_attr {doc}

        Function that can be curried to provide the source accessor or DB
        column name for the m2m table.
        

## ManyToManyField._get_m2m_reverse_attr {doc}

        Function that can be curried to provide the related accessor or DB
        column name for the m2m table.
        

## ManyToManyField._get_m2m_reverse_attr#for:f in self.remote_field.through._meta.fields/if:f.is_relation and f.remote_field.model == related.model/if:link_field_name is None and related.related_model == related.model/if:found {lead}
If this is an m2m-intermediate to self,
the first foreign key you find will be
the source column. Keep searching for
the second foreign key.

## ManyToManyField.contribute_to_class#if:self.remote_field.symmetrical and ( self.remote_field.model == "self" or self.remote_field.model == cls._meta.object_name) {lead}
To support multiple relations to self, it's useful to have a non-None
related name on symmetrical relations for internal reasons. The
concept doesn't make a lot of sense externally ("you want me to
specify *what* on my non-reversible relation?!"), so we set it up
automatically. The funky name reduces the chance of an accidental
clash.

## ManyToManyField.contribute_to_class#if:self.remote_field.symmetrical and ( self.remote_field.model == "self" or self.remote_field.model == cls._meta.object_name)/elif:self.remote_field.is_hidden()/assign:self.remote_field.related_name {lead}
If the backwards relation is disabled, replace the original
related_name with one generated from the m2m field name. Django
still uses backwards relations internally and we need to avoid
clashes between multiple m2m fields with related_name == '+'.

## ManyToManyField.contribute_to_class#if:not cls._meta.abstract {lead}
The intermediate m2m model is not auto created if:
 1) There is a manually specified intermediate, or
 2) The class owning the m2m field is abstract.
 3) The class owning the m2m field has been swapped out.

## ManyToManyField.contribute_to_class#call:setattr {lead}
Add the descriptor for the m2m relation.

## ManyToManyField.m2m_db_table {lead}
Set up the accessor for the m2m table name for the relation.

## ManyToManyField.contribute_to_related_class#if:not self.remote_field.is_hidden() and not related.related_model._meta.swapped {lead}
Internal M2Ms (i.e., those with a related name ending with '+')
and swapped models don't get a related descriptor.

## ManyToManyField.m2m_column_name {lead}
Set up the accessors for the column names on the m2m table.

## ManyToManyField.value_from_object {doc}

        Return the value of this field in the given model instance.
        

## ManyToManyField.formfield#if:defaults.get('initial') is not None {lead}
If initial is passed in, it's a list of related objects, but the
MultipleChoiceField takes a list of IDs.

## ManyToManyField.db_type#return {lead}
A ManyToManyField is not represented by a single column,
so return None.
