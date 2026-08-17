---
style: plain
---

## <module> {doc}

The main QuerySet implementation. This provides the public API for the ORM.


## REPR_OUTPUT_SIZE {lead}
The maximum number of items to display in a QuerySet.__repr__

## EmptyResultSet {lead}
Pull into this namespace for backwards compatibility.

## ModelIterable {doc}

    Iterable that yields a model instance for each row.
    

## ModelIterable.__iter__#assign:results {lead}
Execute the query. This will also fill compiler.select, klass_info,
and annotations.

## ModelIterable.__iter__#for:row in compiler.results_iter(results)/if:queryset._known_related_objects {lead}
Add the known related objects to the model, if there are any

## ModelIterable.__iter__#for:row in compiler.results_iter(results)/if:queryset._known_related_objects/for:field, rel_objs in queryset._known_related_objects.items()/if:hasattr(obj, field.get_cache_name()) {lead}
Avoid overwriting objects loaded e.g. by select_related

## ModelIterable.__iter__#for:row in compiler.results_iter(results)/if:queryset._known_related_objects/for:field, rel_objs in queryset._known_related_objects.items()/try/except:KeyError/pass {trail}
may happen in qs1 | qs2 scenarios

## ValuesIterable {doc}

    Iterable returned by QuerySet.values() that yields a dict
    for each row.
    

## ValuesIterable.__iter__#assign:names {lead}
extra(select=...) cols are always at the start of the row.

## ValuesListIterable {doc}

    Iterable returned by QuerySet.values_list(flat=False)
    that yields a tuple for each row.
    

## ValuesListIterable.__iter__#if:not query.extra_select and not query.annotation_select/else/assign:names {lead}
extra(select=...) cols are always at the start of the row.

## ValuesListIterable.__iter__#if:not query.extra_select and not query.annotation_select/else/if:queryset._fields/assign:fields {lead}
Reorder according to fields.

## FlatValuesListIterable {doc}

    Iterable returned by QuerySet.values_list(flat=True) that
    yields single values.
    

## QuerySet {doc}

    Represents a lazy database lookup for a set of objects.
    

## QuerySet._known_related_objects {trail}
{rel_field, {pk: rel_obj}}

## QuerySet.as_manager#import:django.db.models.manager {lead}
Address the circular dependency between `Queryset` and `Manager`.

## QuerySet.__deepcopy__ {lead}
\#######################
PYTHON MAGIC METHODS #
\#######################

## QuerySet.__deepcopy__ {doc}

        Deep copy of a QuerySet doesn't populate the cache
        

## QuerySet.__getstate__ {doc}

        Allows the QuerySet to be pickled.
        

## QuerySet.__getstate__#call:self._fetch_all {lead}
Force the cache to be fully populated.

## QuerySet.__iter__ {doc}

        The queryset iterator protocol uses three nested iterators in the
        default case:
            1. sql.compiler:execute_sql()
               - Returns 100 rows at time (constants.GET_ITERATOR_CHUNK_SIZE)
                 using cursor.fetchmany(). This part is responsible for
                 doing some column masking, and returning the rows in chunks.
            2. sql/compiler.results_iter()
               - Returns one row at time. At this point the rows are still just
                 tuples. In some cases the return values are converted to
                 Python values at this location.
            3. self.iterator()
               - Responsible for turning the rows into model objects.
        

## QuerySet.__nonzero__ {trail}
Python 2 compatibility

## QuerySet.__getitem__ {doc}

        Retrieves an item or slice from the set of results.
        

## QuerySet.iterator {lead}
\###################################
METHODS THAT DO DATABASE QUERIES #
\###################################

## QuerySet.iterator {doc}

        An iterator over the results from applying this QuerySet to the
        database.
        

## QuerySet.aggregate {doc}

        Returns a dictionary containing the calculations (aggregation)
        over the current queryset

        If args is present the expression is passed as a kwarg using
        the Aggregate object's default alias.
        

## QuerySet.aggregate#for:arg in args/try {lead}
The default_alias property may raise a TypeError, so we use
a try/except construct rather than hasattr in order to remain
consistent between PY2 and PY3 (hasattr would swallow
the TypeError on PY2).

## QuerySet.count {doc}

        Performs a SELECT COUNT() and returns the number of records as an
        integer.

        If the QuerySet is already fully cached this simply returns the length
        of the cached results set to avoid multiple SELECT COUNT(*) calls.
        

## QuerySet.get {doc}

        Performs the query and returns a single object matching the given
        keyword arguments.
        

## QuerySet.create {doc}

        Creates a new object with the given kwargs, saving it to the database
        and returning the created object.
        

## QuerySet.bulk_create {doc}

        Inserts each of the instances into the database. This does *not* call
        save() on each of the instances, does not send any pre/post save
        signals, and does not set the primary key attribute if it is an
        autoincrement field (except if features.can_return_ids_from_bulk_insert=True).
        Multi-table models are not supported.
        

## QuerySet.bulk_create#assert:batch_size is None or batch_size > 0 {lead}
When you bulk insert you don't get the primary keys back (if it's an
autoincrement, except if can_return_ids_from_bulk_insert=True), so
you can't insert into the child tables which references this. There
are two workarounds:
1) This could be implemented if you didn't have an autoincrement pk
2) You could do it by doing O(n) normal inserts into the parent
   tables to get the primary keys back and then doing a single bulk
   insert into the childmost table.
We currently set the primary keys on the objects when using
PostgreSQL via the RETURNING ID clause. It should be possible for
Oracle as well, but the semantics for  extracting the primary keys is
trickier so it's not done yet.

## QuerySet.bulk_create#for:parent in self.model._meta.get_parent_list() {lead}
Check that the parents share the same concrete model with the our
model to detect the inheritance pattern ConcreteGrandParent ->
MultiTableParent -> ProxyChild. Simply checking self.model._meta.proxy
would not identify that case as involving multiple tables.

## QuerySet.get_or_create {doc}

        Looks up an object with the given kwargs, creating one if necessary.
        Returns a tuple of (object, created), where created is a boolean
        specifying whether an object was created.
        

## QuerySet.get_or_create#assign:self._for_write {lead}
The get() needs to be targeted at the write database in order
to avoid potential transaction consistency problems.

## QuerySet.update_or_create {doc}

        Looks up an object with the given kwargs, updating one with defaults
        if it exists, otherwise creates a new one.
        Returns a tuple (object, created), where created is a boolean
        specifying whether an object was created.
        

## QuerySet._create_object_from_params {doc}

        Tries to create an object using passed params.
        Used by get_or_create and update_or_create
        

## QuerySet._extract_model_params {doc}

        Prepares `lookup` (kwargs that are valid model attributes), `params`
        (for creating a model instance) based on given kwargs; for use by
        get_or_create and update_or_create.
        

## QuerySet._extract_model_params#for:param in params/try/except:exceptions.FieldDoesNotExist/if:param != 'pk' {trail}
It's okay to use a model's pk property.

## QuerySet._earliest_or_latest {doc}

        Returns the latest object, according to the model's
        'get_latest_by' option or optional given field_name.
        

## QuerySet.first {doc}

        Returns the first object of a query, returns None if no match is found.
        

## QuerySet.last {doc}

        Returns the last object of a query, returns None if no match is found.
        

## QuerySet.in_bulk {doc}

        Returns a dictionary mapping each of the given IDs to the object with
        that ID. If `id_list` isn't provided, the entire QuerySet is evaluated.
        

## QuerySet.delete {doc}

        Deletes the records in the current QuerySet.
        

## QuerySet.delete#assign:del_query._for_write {lead}
The delete is actually 2 queries - one to find related objects,
and one to delete. Make sure that the discovery of related
objects is performed on the same database as the deletion.

## QuerySet.delete#assign:del_query.query.select_for_update {lead}
Disable non-supported fields.

## QuerySet.delete#assign:self._result_cache {lead}
Clear the result cache, in case this QuerySet gets reused.

## QuerySet._raw_delete {doc}

        Deletes objects found from the given queryset in single direct SQL
        query. No signals are sent, and there is no protection for cascades.
        

## QuerySet.update {doc}

        Updates all elements in the current QuerySet, setting all the given
        fields to the appropriate values.
        

## QuerySet.update#assign:query._annotations {lead}
Clear any annotations so that they won't be present in subqueries.

## QuerySet._update {doc}

        A version of update that accepts field objects instead of field names.
        Used primarily for model saving and not intended for use by general
        code (it requires too much poking around at model internals to be
        useful at that level).
        

## QuerySet._prefetch_related_objects#call:prefetch_related_objects {lead}
This method can only be called once the result cache has been filled.

## QuerySet.raw {lead}
\#################################################
PUBLIC METHODS THAT RETURN A QUERYSET SUBCLASS #
\#################################################

## QuerySet.dates {doc}

        Returns a list of date objects representing all available dates for
        the given field_name, scoped to 'kind'.
        

## QuerySet.datetimes {doc}

        Returns a list of datetime objects representing all available
        datetimes for the given field_name, scoped to 'kind'.
        

## QuerySet.none {doc}

        Returns an empty QuerySet.
        

## QuerySet.all {lead}
\#################################################################
PUBLIC METHODS THAT ALTER ATTRIBUTES AND RETURN A NEW QUERYSET #
\#################################################################

## QuerySet.all {doc}

        Returns a new QuerySet that is a copy of the current one. This allows a
        QuerySet to proxy for a model manager in some cases.
        

## QuerySet.filter {doc}

        Returns a new QuerySet instance with the args ANDed to the existing
        set.
        

## QuerySet.exclude {doc}

        Returns a new QuerySet instance with NOT (args) ANDed to the existing
        set.
        

## QuerySet.complex_filter {doc}

        Returns a new QuerySet instance with filter_obj added to the filters.

        filter_obj can be a Q object (or anything with an add_to_query()
        method) or a dictionary of keyword lookup arguments.

        This exists to support framework features such as 'limit_choices_to',
        and usually it will be more natural to use other methods.
        

## QuerySet.select_for_update {doc}

        Returns a new QuerySet instance that will select objects with a
        FOR UPDATE lock.
        

## QuerySet.select_related {doc}

        Returns a new QuerySet instance that will select related objects.

        If fields are specified, they must be ForeignKey fields and only those
        related objects are included in the selection.

        If select_related(None) is called, the list is cleared.
        

## QuerySet.prefetch_related {doc}

        Returns a new QuerySet instance that will prefetch the specified
        Many-To-One and Many-To-Many related objects when the QuerySet is
        evaluated.

        When prefetch_related() is called more than once, the list of lookups to
        prefetch is appended to. If prefetch_related(None) is called, the list
        is cleared.
        

## QuerySet.annotate {doc}

        Return a query set in which the returned objects have been annotated
        with extra data or aggregations.
        

## QuerySet.annotate#assign:annotations {trail}
To preserve ordering of args

## QuerySet.annotate#for:arg in args/try {lead}
The default_alias property may raise a TypeError, so we use
a try/except construct rather than hasattr in order to remain
consistent between PY2 and PY3 (hasattr would swallow
the TypeError on PY2).

## QuerySet.order_by {doc}

        Returns a new QuerySet instance with the ordering changed.
        

## QuerySet.distinct {doc}

        Returns a new QuerySet instance that will select only distinct results.
        

## QuerySet.extra {doc}

        Adds extra SQL fragments to the query.
        

## QuerySet.reverse {doc}

        Reverses the ordering of the QuerySet.
        

## QuerySet.defer {doc}

        Defers the loading of data for certain fields until they are accessed.
        The set of fields to defer is added to any existing set of deferred
        fields. The only exception to this is if None is passed in as the only
        parameter, in which case all deferrals are removed (None acts as a
        reset option).
        

## QuerySet.only {doc}

        Essentially, the opposite of defer. Only the fields passed into this
        method and that are not already specified as deferred are loaded
        immediately when the queryset is evaluated.
        

## QuerySet.only#if:fields == (None,)/raise:TypeError {lead}
Can only pass None to defer(), not only(), as the rest option.
That won't stop people trying to do this, so let's be explicit.

## QuerySet.using {doc}

        Selects which database this QuerySet should execute its query against.
        

## QuerySet.ordered#decorator:property {lead}
\##################################
PUBLIC INTROSPECTION ATTRIBUTES #
\##################################

## QuerySet.ordered {doc}

        Returns True if the QuerySet is ordered -- i.e. has an order_by()
        clause or a default ordering on the model.
        

## QuerySet.db {doc}
Return the database that will be used if this query is executed now

## QuerySet._insert {lead}
\##################
PRIVATE METHODS #
\##################

## QuerySet._insert {doc}

        Inserts a new record for the given model. This provides an interface to
        the InsertQuery class and is how Model.save() is implemented.
        

## QuerySet._batched_insert {doc}

        A little helper method for bulk_insert to insert the bulk one batch
        at a time. Inserts recursively a batch from the front of the bulk and
        then _batched_insert() the remaining objects again.
        

## QuerySet._next_is_sticky {doc}

        Indicates that the next filter call and the one following that should
        be treated as a single filter. This is only important when it comes to
        determining when to reuse tables for many-to-many filters. Required so
        that we can filter naturally on the results of related managers.

        This doesn't return a clone of the current QuerySet (it returns
        "self"). The method is only used internally and should be immediately
        followed by a filter() that does create a clone.
        

## QuerySet._merge_sanity_check {doc}

        Checks that we are merging two comparable QuerySet classes.
        

## QuerySet._merge_known_related_objects {doc}

        Keep track of all known related objects from either QuerySet instance.
        

## QuerySet._prepare_as_filter_value#if:self._fields is None/else/if:len(self._fields) > 1 {lead}
values() queryset can only be used as nested queries
if they are set up to select only a single field.

## QuerySet._add_hints {doc}

        Update hinting information for later use by Routers
        

## QuerySet._add_hints#call:self._hints.update {lead}
If there is any hinting information, add it to what we already know.
If we have a new hint for an existing key, overwrite with the new value.

## QuerySet._has_filters {doc}

        Checks if this QuerySet has any filtering going on. Note that this
        isn't equivalent for checking if all objects are present in results,
        for example qs[1:]._has_filters() -> False.
        

## EmptyQuerySet {doc}

    Marker class usable for checking if a queryset is empty by .none():
        isinstance(qs.none(), EmptyQuerySet) -> True
    

## RawQuerySet {doc}

    Provides an iterator which converts the results of raw SQL queries into
    annotated model instances.
    

## RawQuerySet.resolve_model_init_order {doc}

        Resolve the init field names and value positions
        

## RawQuerySet.__iter__#assign:db {lead}
Cache some things for performance reasons outside the loop.

## RawQuerySet.__iter__#try/assign:skip {lead}
Find out which model's fields are not present in the query.

## RawQuerySet.__iter__#try/for:values in query/assign:model_init_values {lead}
Associate fields to values

## RawQuerySet.__iter__#try/finally/if:hasattr(self.query, 'cursor') and self.query.cursor {lead}
Done iterating the Query. If it has its own cursor, close it.

## RawQuerySet.db {doc}
Return the database that will be used if this query is executed now

## RawQuerySet.using {doc}

        Selects which database this Raw QuerySet should execute its query against.
        

## RawQuerySet.columns {doc}

        A list of model field names in the order they'll appear in the
        query results.
        

## RawQuerySet.columns#if:not hasattr(self, '_columns')/for:(query_name, model_name) in self.translations.items() {lead}
Adjust any column names which don't match field names

## RawQuerySet.columns#if:not hasattr(self, '_columns')/for:(query_name, model_name) in self.translations.items()/try/except:ValueError/pass {lead}
Ignore translations for non-existent column names

## RawQuerySet.model_fields {doc}

        A dict mapping column names to model field names.
        

## Prefetch.prefetch_through {lead}
`prefetch_through` is the path we traverse to perform the prefetch.

## Prefetch.prefetch_to {lead}
`prefetch_to` is the path to the attribute that stores the result.

## normalize_prefetch_lookups {doc}

    Helper function that normalize lookups into Prefetch objects.
    

## prefetch_related_objects {doc}

    Populate prefetched object caches for a list of model instances based on
    the lookups/Prefetch instances given.
    

## prefetch_related_objects#if:len(model_instances) == 0/return {trail}
nothing to do

## prefetch_related_objects#assign:done_queries {lead}
We need to be able to dynamically add to the list of prefetch_related
lookups that we look up (see below).  So we need some book keeping to
ensure we don't do duplicate work.

## prefetch_related_objects#assign:done_queries {trail}
dictionary of things like 'foo__bar': [results]

## prefetch_related_objects#assign:auto_lookups {trail}
we add to this as we go through.

## prefetch_related_objects#assign:followed_descriptors {trail}
recursion protection

## prefetch_related_objects#while:all_lookups/assign:obj_list {lead}
Top level, the list of objects to decorate is the result cache
from the primary QuerySet. It won't be for deeper levels.

## prefetch_related_objects#while:all_lookups/for:level, through_attr in enumerate(through_attrs)/if:len(obj_list) == 0 {lead}
Prepare main instances

## prefetch_related_objects#while:all_lookups/for:level, through_attr in enumerate(through_attrs)/if:prefetch_to in done_queries/assign:obj_list {lead}
Skip any prefetching, and any object preparation

## prefetch_related_objects#while:all_lookups/for:level, through_attr in enumerate(through_attrs)/assign:good_objects {lead}
Prepare objects:

## prefetch_related_objects#while:all_lookups/for:level, through_attr in enumerate(through_attrs)/for:obj in obj_list/if:not hasattr(obj, '_prefetched_objects_cache') {lead}
Since prefetching can re-use instances, it is possible to have
the same instance multiple times in obj_list, so obj might
already be prepared.

## prefetch_related_objects#while:all_lookups/for:level, through_attr in enumerate(through_attrs)/for:obj in obj_list/if:not hasattr(obj, '_prefetched_objects_cache')/try/except:(AttributeError, TypeError)/assign:good_objects {lead}
Must be an immutable object from
values_list(flat=True), for example (TypeError) or
a QuerySet subclass that isn't returning Model
instances (AttributeError), either in Django or a 3rd
party. prefetch_related() doesn't make sense, so quit.

## prefetch_related_objects#while:all_lookups/for:level, through_attr in enumerate(through_attrs)/assign:first_obj {lead~1}
Descend down tree

## prefetch_related_objects#while:all_lookups/for:level, through_attr in enumerate(through_attrs)/assign:first_obj {lead~2}
We assume that objects retrieved are homogeneous (which is the premise
of prefetch_related), so what applies to first object applies to all.

## prefetch_related_objects#while:all_lookups/for:level, through_attr in enumerate(through_attrs)/if:level == len(through_attrs) - 1 and prefetcher is None/raise:ValueError {lead}
Last one, this *must* resolve to something that supports
prefetching, otherwise there is no point adding it and the
developer asking for it has made a mistake.

## prefetch_related_objects#while:all_lookups/for:level, through_attr in enumerate(through_attrs)/if:prefetcher is not None and not is_fetched/if:not (lookup in auto_lookups and descriptor in followed_descriptors) {lead}
We need to ensure we don't keep adding lookups from the
same relationships to stop infinite recursion. So, if we
are already on an automatically added lookup, don't add
the new lookups from relationships we've seen already.

## prefetch_related_objects#while:all_lookups/for:level, through_attr in enumerate(through_attrs)/if:prefetcher is not None and not is_fetched/call:followed_descriptors.add/arg:descriptor {post}
Either a singly related object that has already been fetched
(e.g. via select_related), or hopefully some other property
that doesn't support prefetching but needs to be traversed.

## prefetch_related_objects#while:all_lookups/for:level, through_attr in enumerate(through_attrs)/if:prefetcher is not None and not is_fetched/else/assign:new_obj_list {lead}
We replace the current list of parent objects with the list
of related objects, filtering out empty or missing values so
that we can continue with nullable or reverse relations.

## prefetch_related_objects#while:all_lookups/for:level, through_attr in enumerate(through_attrs)/if:prefetcher is not None and not is_fetched/else/for:obj in obj_list/if:isinstance(new_obj, list) {lead}
We special-case `list` rather than something more generic
like `Iterable` because we don't want to accidentally match
user models that define __iter__.

## get_prefetcher {doc}

    For the attribute 'through_attr' on the given instance, finds
    an object that has a get_prefetch_queryset().
    Returns a 4 tuple containing:
    (the object with get_prefetch_queryset (or None),
     the descriptor object representing this relationship (or None),
     a boolean that is False if the attribute was not found at all,
     a boolean that is True if the attribute has already been fetched)
    

## get_prefetcher#assign:rel_obj_descriptor {lead}
For singly related objects, we have to avoid getting the attribute
from the object, as this will trigger the query. So we first try
on the class, in order to get the descriptor object.

## get_prefetcher#if:rel_obj_descriptor is None/else/if:rel_obj_descriptor/if:hasattr(rel_obj_descriptor, 'get_prefetch_queryset') {lead}
singly related object, descriptor object has the
get_prefetch_queryset() method.

## get_prefetcher#if:rel_obj_descriptor is None/else/if:rel_obj_descriptor/if:hasattr(rel_obj_descriptor, 'get_prefetch_queryset')/else/assign:rel_obj {lead}
descriptor doesn't support prefetching, so we go ahead and get
the attribute on the instance rather than the class to
support many related managers

## get_prefetcher#if:rel_obj_descriptor is None/else/if:rel_obj_descriptor/if:hasattr(rel_obj_descriptor, 'get_prefetch_queryset')/else/if:through_attr != to_attr/if:isinstance(getattr(instance.__class__, to_attr, None), cached_property) {lead}
Special case cached_property instances because hasattr
triggers attribute computation and assignment.

## prefetch_one_level {doc}

    Helper function for prefetch_related_objects

    Runs prefetches on all instances using the prefetcher object,
    assigning results to relevant caches in instance.

    The prefetched objects are returned, along with any additional
    prefetches that must be done due to prefetch_related lookups
    found from default managers.
    

## prefetch_one_level#param:instances {post}
prefetcher must have a method get_prefetch_queryset() which takes a list
of instances, and returns a tuple:

## prefetch_one_level#assign:rel_qs, rel_obj_attr, instance_attr, single, cache_name {lead~1}
(queryset of instances of self.model that are related to passed in instances,
 callable that gets value to be matched for returned instances,
 callable that gets value to be matched for passed in instances,
 boolean that is True for singly related objects,
 cache name to assign to).

## prefetch_one_level#assign:rel_qs, rel_obj_attr, instance_attr, single, cache_name {lead~2}
The 'values to be matched' must be hashable as they will be used
in a dictionary.

## prefetch_one_level#assign:additional_lookups {lead}
We have to handle the possibility that the QuerySet we just got back
contains some prefetch_related lookups. We don't want to trigger the
prefetch_related functionality by evaluating the query. Rather, we need
to merge in the prefetch_related lookups.
Copy the lookups in case it is a Prefetch object which could be reused
later (happens in nested prefetch_related).

## prefetch_one_level#if:additional_lookups/assign:rel_qs._prefetch_related_lookups {lead}
Don't need to clone because the manager should have given us a fresh
instance, so we access an internal instead of using public interface
for performance reasons.

## prefetch_one_level#if:as_attr and instances {lead}
Make sure `to_attr` does not conflict with a field.

## prefetch_one_level#if:as_attr and instances/assign:model {lead}
We assume that objects retrieved are homogeneous (which is the premise
of prefetch_related), so what applies to first object applies to all.

## prefetch_one_level#assign:leaf {lead}
Whether or not we're prefetching the last part of the lookup.

## prefetch_one_level#for:obj in instances/if:single/else/if:as_attr/else/assign:qs._prefetch_done {lead}
We don't want the individual qs doing prefetch_related now,
since we have merged this into the current work.

## RelatedPopulator {doc}

    RelatedPopulator is used for select_related() object instantiation.

    The idea is that each select_related() model will be populated by a
    different RelatedPopulator instance. The RelatedPopulator instances get
    klass_info and select (computed in SQLCompiler) plus the used db as
    input for initialization. That data is used to compute which columns
    to use, how to instantiate the model, and how to populate the links
    between the objects.

    The actual creation of the objects is done in populate() method. This
    method gets row and from_obj as input and populates the select_related()
    model instance.
    

## RelatedPopulator.__init__#assign:select_fields {lead}
Pre-compute needed attributes. The attributes are:
 - model_cls: the possibly deferred model class to instantiate
 - either:
   - cols_start, cols_end: usually the columns in the row are
     in the same order model_cls.__init__ expects them, so we
     can instantiate by model_cls(*row[cols_start:cols_end])
   - reorder_for_init: When select_related descends to a child
     class, then we want to reuse the already selected parent
     data. However, in this case the parent data isn't necessarily
     in the same order that Model.__init__ expects it to be, so
     we have to reorder the parent data. The reorder_for_init
     attribute contains a function used to reorder the field data
     in the order __init__ expects it.
 - pk_idx: the index of the primary key field in the reordered
   model data. Used to check if a related object exists at all.
 - init_list: the field attnames fetched from the database. For
   deferred models this isn't the same as all attnames of the
   model's fields.
 - related_populators: a list of RelatedPopulator instances if
   select_related() descends to related models from this model.
 - cache_name, reverse_cache_name: the names to use for setattr
   when assigning the fetched object to the from_obj. If the
   reverse_cache_name is set, then we also set the reverse link.
