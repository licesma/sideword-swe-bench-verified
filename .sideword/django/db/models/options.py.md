---
style: plain
---

## normalize_together {doc}

    option_together can be either a tuple of tuples, or a single
    tuple of two strings. Normalize it to a tuple of tuples, so that
    calling code can uniformly expect that.
    

## normalize_together#try/return {lead}
Normalize everything to tuples

## normalize_together#try/except:TypeError/return {lead}
If the value of option_together isn't valid, return it
verbatim; this will be picked up by the check framework later.

## Options.proxy_for_model {lead}
For any class that is a proxy (including automatically created
classes for deferred object loading), proxy_for_model tells us
which class this model is proxying. Note that proxy_for_model
can create a chain of proxy models. For non-proxy models, the
variable is always None.

## Options.concrete_model {lead}
For any non-abstract class, the concrete class is the model
in the end of the proxy_for_model chain. In particular, for
concrete models, the concrete_model is always the class itself.

## Options.related_fkey_lookups {lead}
List of all lookups defined in ForeignKey 'limit_choices_to' options
from *other* models. Needed for some admin checks. Internal use only.

## Options.apps {lead}
A custom app registry to use, if you're making a separate model set.

## Options.app_config#return {lead}
Don't go through get_app_config to avoid triggering imports.

## Options.contribute_to_class#assign:self.object_name {lead}
First, construct the default values for these options.

## Options.original_attrs {lead}
Store the original user-defined values for each option,
for use when serializing the model definition

## Options.contribute_to_class#if:self.meta {lead}
Next, apply any overridden values from 'class Meta'.

## Options.contribute_to_class#if:self.meta/for:name in self.meta.__dict__/if:name.startswith('_') {lead}
Ignore any private attributes that Django doesn't care about.
NOTE: We can't modify a dictionary's contents while looping
over it, so we loop over the *original* dictionary instead.

## Options.contribute_to_class#if:self.meta/if:not getattr(cls._meta, 'abstract', False) {lead}
App label/class name interpolation for names of constraints and
indexes.

## Options.contribute_to_class#if:self.meta/if:self.verbose_name_plural is None {lead}
verbose_name_plural is a special case because it uses a 's'
by default.

## Options.contribute_to_class#if:self.meta/assign:self._ordering_clash {lead}
order_with_respect_and ordering are mutually exclusive.

## Options.contribute_to_class#if:self.meta/if:meta_attrs != {} {lead}
Any leftover attributes must be invalid.

## Options.contribute_to_class#if:not self.db_table {lead}
If the db_table wasn't provided, use the app_label + model_name.

## Options._format_names_with_class {doc}
App label/class name interpolation for object names.

## Options._prepare#if:self.order_with_respect_to/assign:query {lead}
The app registry will not be ready at this point, so we cannot
use get_field().

## Options._prepare#if:self.pk is None/if:self.parents/assign:field {lead}
Promote the first parent link in lieu of adding yet another
field.

## Options._prepare#if:self.pk is None/if:self.parents/assign:already_created {lead}
Look for a local field with the same name as the
first parent link. If a local field has already been
created, use it instead of promoting the parent

## Options.add_field#if:private {lead}
Insert the given field in the order in which it was created, using
the "creation_counter" attribute of the field.
Move many-to-many related fields from self.fields into
self.many_to_many.

## Options.add_field#if:field.is_relation and hasattr(field.remote_field, 'model') and field.remote_field.model {lead}
If the field being added is a relation to another known field,
expire the cache on this field and the forward cache on the field
being referenced, because there will be new relationships in the
cache. Otherwise, expire the cache of references *to* this field.
The mechanism for getting at the related model is slightly odd -
ideally, we'd just ask for field.related_model. However, related_model
is a cached property, and all the models haven't been loaded yet, so
we need to make sure we don't cache a string reference.

## Options.setup_proxy {doc}

        Do the internal setup so that the current model is a proxy for
        "target".
        

## Options.can_migrate {doc}

        Return True if the model can/should be migrated on the `connection`.
        `connection` can be either a real connection or a connection alias.
        

## Options.verbose_name_raw {doc}
Return the untranslated verbose name.

## Options.swapped {doc}

        Has this model been swapped out for another? If so, return the model
        name of the replacement; otherwise, return None.

        For historical reasons, model name lookups using get_model() are
        case insensitive, so we make sure we are case insensitive here.
        

## Options.swapped#if:self.swappable/if:swapped_for/try/except:ValueError/return {lead}
setting not in the format app_label.model_name
raising ImproperlyConfigured here causes problems with
test cleanup code - instead it is raised in get_user_model
or as part of validation.

## Options.base_manager#if:not base_manager_name/for:parent in self.model.mro()[1:] {lead}
Get the first parent's base_manager_name if there's one.

## Options.default_manager#if:not default_manager_name and not self.local_managers/for:parent in self.model.mro()[1:] {lead}
Get the first parent's default_manager_name if there's one.

## Options.fields {doc}

        Return a list of all forward fields on the model and its parents,
        excluding ManyToManyFields.

        Private API intended only to be used by Django itself; get_fields()
        combined with filtering of field properties is the public API for
        obtaining this field list.
        

## Options.fields.is_not_an_m2m_field {lead}
For legacy reasons, the fields property should only contain forward
fields that are not private or with a m2m cardinality. Therefore we
pass these three filters as filters to the generator.
The third lambda is a longwinded way of checking f.related_model - we don't
use that property directly because related_model is a cached property,
and all the models may not have been loaded yet; we don't want to cache
the string reference to the related_model.

## Options.concrete_fields {doc}

        Return a list of all concrete fields on the model and its parents.

        Private API intended only to be used by Django itself; get_fields()
        combined with filtering of field properties is the public API for
        obtaining this field list.
        

## Options.local_concrete_fields {doc}

        Return a list of all concrete fields on the model.

        Private API intended only to be used by Django itself; get_fields()
        combined with filtering of field properties is the public API for
        obtaining this field list.
        

## Options.many_to_many {doc}

        Return a list of all many to many fields on the model and its parents.

        Private API intended only to be used by Django itself; get_fields()
        combined with filtering of field properties is the public API for
        obtaining this list.
        

## Options.related_objects {doc}

        Return all related objects pointing to the current model. The related
        objects can come from a one-to-one, one-to-many, or many-to-many field
        relation type.

        Private API intended only to be used by Django itself; get_fields()
        combined with filtering of field properties is the public API for
        obtaining this field list.
        

## Options._forward_fields_map#for:field in fields/try {lead}
Due to the way Django's internals work, get_field() should also
be able to fetch a field by attname. In the case of a concrete
field with relation, includes the *_id name too

## Options.fields_map#for:field in fields/try {lead}
Due to the way Django's internals work, get_field() should also
be able to fetch a field by attname. In the case of a concrete
field with relation, includes the *_id name too

## Options.get_field {doc}

        Return a field instance given the name of a forward or reverse field.
        

## Options.get_field#try~1/return {lead}
In order to avoid premature loading of the relation tree
(expensive) we prefer checking if the field is a forward field.

## Options.get_field#try~1/except:KeyError/if:not self.apps.models_ready {lead}
If the app registry is not ready, reverse fields are
unavailable, therefore we throw a FieldDoesNotExist exception.

## Options.get_field#try~2/return {lead}
Retrieve field instance by name from cached or just-computed
field map.

## Options.get_base_chain {doc}

        Return a list of parent classes leading to `model` (ordered from
        closest to most distant ancestor). This has to handle the case where
        `model` is a grandparent or even more distant relation.
        

## Options.get_parent_list {doc}

        Return all the ancestors of this model as a list ordered by MRO.
        Useful for determining if something is an ancestor, regardless of lineage.
        

## Options.get_ancestor_link {doc}

        Return the field on the current model which points to the given
        "ancestor". This is possible an indirect link (a pointer to a parent
        model, which points, eventually, to the ancestor). Used when
        constructing table joins for model inheritance.

        Return None if the model isn't an ancestor of this one.
        

## Options.get_ancestor_link#for:parent in self.parents/assign:parent_link {lead}
Tries to get a link field from the immediate parent

## Options.get_ancestor_link#for:parent in self.parents/if:parent_link/return {lead}
In case of a proxied model, the first link
of the chain to the ancestor is that parent
links

## Options.get_path_to_parent {doc}

        Return a list of PathInfos containing the path from the current
        model to the parent model, or an empty list if parent is not a
        parent of the current model.
        

## Options.get_path_to_parent#assign:proxied_model {lead}
Skip the chain of proxy to the concrete proxied model.

## Options.get_path_from_parent {doc}

        Return a list of PathInfos containing the path from the parent
        model to the current model, or an empty list if parent is not a
        parent of the current model.
        

## Options.get_path_from_parent#assign:chain {lead}
Get a reversed base chain including both the current and parent
models.

## Options.get_path_from_parent#assign:path {lead}
Construct a list of the PathInfos between models in chain.

## Options._populate_directed_relation_graph {doc}

        This method is used by each model to find its reverse objects. As this
        method is very expensive and is accessed frequently (it looks up every
        field in a model, in every app), it is computed on first access and then
        is set as a property on every model.
        

## Options._populate_directed_relation_graph#for:model in all_models~1/if:opts.abstract {lead}
Abstract model's fields are copied to child models, hence we will
see the fields from the child models.

## Options._populate_directed_relation_graph#for:model in all_models~2/assign:related_objects {lead}
Set the relation_tree using the internal __dict__. In this way
we avoid calling the cached property. In attribute lookup,
__dict__ takes precedence over a data descriptor (such as
@cached_property). This means that the _meta._relation_tree is
only called if related_objects is not in __dict__.

## Options._populate_directed_relation_graph#return {lead}
It seems it is possible that self is not in all_models, so guard
against that with default for get().

## Options._expire_cache#if:forward {lead}
This method is usually called by apps.cache_clear(), when the
registry is finalized, or when a new field is added.

## Options.get_fields {doc}

        Return a list of fields associated to the model. By default, include
        forward and reverse fields, fields derived from inheritance, but not
        hidden fields. The returned fields can be changed using the parameters:

        - include_parents: include fields derived from inheritance
        - include_hidden:  include fields that have a related_name that
                           starts with a "+"
        

## Options._get_fields {doc}

        Internal helper function to return fields of the model.
        * If forward=True, then fields defined on this model are returned.
        * If reverse=True, then relations pointing to this model are returned.
        * If include_hidden=True, then fields with is_hidden=True are returned.
        * The include_parents argument toggles if fields from parent models
          should be included. It has three values: True, False, and
          PROXY_PARENTS. When set to PROXY_PARENTS, the call will return all
          fields defined for the current model or any of its parents in the
          parent chain to the model's concrete model.
        

## Options._get_fields#if:include_parents not in (True, False, PROXY_PARENTS) {post}
This helper function is used to allow recursion in ``get_fields()``
implementation and to provide a fast way for Django's internals to
access specific subsets of fields.

## Options._get_fields#assign:topmost_call {lead}
We must keep track of which models we have already seen. Otherwise we
could include the same field multiple times from different models.

## Options._get_fields#assign:cache_key {lead}
Creates a cache key composed of all arguments

## Options._get_fields#try/return {lead}
In order to avoid list manipulation. Always return a shallow copy
of the results.

## Options._get_fields#if:include_parents is not False {lead}
Recursively call _get_fields() on each parent, with the same
options provided in this call.

## Options._get_fields#if:include_parents is not False/for:parent in self.parents/if:parent in seen_models {lead}
In diamond inheritance it is possible that we see the same
model from two different routes. In that case, avoid adding
fields from the same parent again.

## Options._get_fields#if:reverse and not self.proxy/assign:all_fields {lead}
Tree is computed once and cached until the app cache is expired.
It is composed of a list of fields pointing to the current model
from other models.

## Options._get_fields#if:reverse and not self.proxy/for:field in all_fields/if:include_hidden or not field.remote_field.hidden {lead}
If hidden fields should be included or the relation is not
intentionally hidden, add to the fields dict.

## Options._get_fields#if:forward/if:topmost_call {lead}
Private fields are recopied to each child model, and they get a
different model as field.model in each child. Hence we have to
add the private fields separately from the topmost call. If we
did this recursively similar to local_fields, we would get field
instances with field.model != self.model.

## Options._get_fields#assign:fields~2 {lead}
In order to avoid list manipulation. Always
return a shallow copy of the results

## Options._get_fields#assign:self._get_fields_cache[cache_key] {lead}
Store result into cache for later access

## Options.total_unique_constraints {doc}

        Return a list of total unique constraints. Useful for determining set
        of fields guaranteed to be unique for all rows.
        

## Options._property_names {doc}
Return a set of the names of the properties defined on the model.

## Options.db_returning_fields {doc}

        Private API intended only to be used by Django itself.
        Fields to be returned after a database insert.
        
