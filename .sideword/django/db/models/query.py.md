---
style: plain
---

## <module> {doc}

The main QuerySet implementation. This provides the public API for the ORM.


## MAX_GET_RESULTS {lead}
The maximum number of results to fetch in a get() query.

## REPR_OUTPUT_SIZE {lead}
The maximum number of items to display in a QuerySet.__repr__

## ModelIterable {doc}
Iterable that yields a model instance for each row.

## ModelIterable.__iter__#assign:results {lead}
Execute the query. This will also fill compiler.select, klass_info,
and annotations.

## ModelIterable.__iter__#for:row in compiler.results_iter(results)/for:field, rel_objs, rel_getter in known_related_objects {lead}
Add the known related objects to the model.

## ModelIterable.__iter__#for:row in compiler.results_iter(results)/for:field, rel_objs, rel_getter in known_related_objects/if:field.is_cached(obj) {lead}
Avoid overwriting objects loaded by, e.g., select_related().

## ModelIterable.__iter__#for:row in compiler.results_iter(results)/for:field, rel_objs, rel_getter in known_related_objects/try/except:KeyError/pass {trail}
May happen in qs1 | qs2 scenarios.

## ValuesIterable {doc}

    Iterable returned by QuerySet.values() that yields a dict for each row.
    

## ValuesIterable.__iter__#assign:names {lead}
extra(select=...) cols are always at the start of the row.

## ValuesListIterable {doc}

    Iterable returned by QuerySet.values_list(flat=False) that yields a tuple
    for each row.
    

## ValuesListIterable.__iter__#if:queryset._fields/assign:names {lead}
extra(select=...) cols are always at the start of the row.

## ValuesListIterable.__iter__#if:queryset._fields/if:fields != names/assign:index_map {lead}
Reorder according to fields.

## NamedValuesListIterable {doc}

    Iterable returned by QuerySet.values_list(named=True) that yields a
    namedtuple for each row.
    

## FlatValuesListIterable {doc}

    Iterable returned by QuerySet.values_list(flat=True) that yields single
    values.
    

## QuerySet {doc}
Represent a lazy database lookup for a set of objects.

## QuerySet._known_related_objects {trail}
{rel_field: {pk: rel_obj}}

## QuerySet.as_manager#import:django.db.models.manager {lead}
Address the circular dependency between `Queryset` and `Manager`.

## QuerySet.__deepcopy__ {lead}
\#######################
PYTHON MAGIC METHODS #
\#######################

## QuerySet.__deepcopy__ {doc}
Don't populate the QuerySet's cache.

## QuerySet.__getstate__#call:self._fetch_all {lead}
Force the cache to be fully populated.

## QuerySet.__iter__ {doc}

        The queryset iterator protocol uses three nested iterators in the
        default case:
            1. sql.compiler.execute_sql()
               - Returns 100 rows at time (constants.GET_ITERATOR_CHUNK_SIZE)
                 using cursor.fetchmany(). This part is responsible for
                 doing some column masking, and returning the rows in chunks.
            2. sql.compiler.results_iter()
               - Returns one row at time. At this point the rows are still just
                 tuples. In some cases the return values are converted to
                 Python values at this location.
            3. self.iterator()
               - Responsible for turning the rows into model objects.
        

## QuerySet.__getitem__ {doc}
Retrieve an item or slice from the set of results.

## QuerySet._iterator {lead}
\###################################
METHODS THAT DO DATABASE QUERIES #
\###################################

## QuerySet.iterator {doc}

        An iterator over the results from applying this QuerySet to the
        database.
        

## QuerySet.aggregate {doc}

        Return a dictionary containing the calculations (aggregation)
        over the current queryset.

        If args is present the expression is passed as a kwarg using
        the Aggregate object's default alias.
        

## QuerySet.aggregate#for:arg in args/try {lead}
The default_alias property raises TypeError if default_alias
can't be set automatically or AttributeError if it isn't an
attribute.

## QuerySet.count {doc}

        Perform a SELECT COUNT() and return the number of records as an
        integer.

        If the QuerySet is already fully cached, return the length of the
        cached results set to avoid multiple SELECT COUNT(*) calls.
        

## QuerySet.get {doc}

        Perform the query and return a single object matching the given
        keyword arguments.
        

## QuerySet.create {doc}

        Create a new object with the given kwargs, saving it to the database
        and returning the created object.
        

## QuerySet._prepare_for_bulk_create#for:obj in objs/if:obj.pk is None/assign:obj.pk {lead}
Populate new PK values.

## QuerySet.bulk_create {doc}

        Insert each of the instances into the database. Do *not* call
        save() on each of the instances, do not send any pre/post_save
        signals, and do not set the primary key attribute if it is an
        autoincrement field (except if features.can_return_rows_from_bulk_insert=True).
        Multi-table models are not supported.
        

## QuerySet.bulk_create#if:batch_size is not None and batch_size <= 0 {lead}
When you bulk insert you don't get the primary keys back (if it's an
autoincrement, except if can_return_rows_from_bulk_insert=True), so
you can't insert into the child tables which references this. There
are two workarounds:
1) This could be implemented if you didn't have an autoincrement pk
2) You could do it by doing O(n) normal inserts into the parent
   tables to get the primary keys back and then doing a single bulk
   insert into the childmost table.
We currently set the primary keys on the objects when using
PostgreSQL via the RETURNING ID clause. It should be possible for
Oracle as well, but the semantics for extracting the primary keys is
trickier so it's not done yet.

## QuerySet.bulk_create#for:parent in self.model._meta.get_parent_list() {lead}
Check that the parents share the same concrete model with the our
model to detect the inheritance pattern ConcreteGrandParent ->
MultiTableParent -> ProxyChild. Simply checking self.model._meta.proxy
would not identify that case as involving multiple tables.

## QuerySet.bulk_update {doc}

        Update the given fields in each of the given objects in the database.
        

## QuerySet.bulk_update#assign:connection {lead}
PK is used twice in the resulting update query, once in the filter
and once in the WHEN. Each field will also have one CAST.

## QuerySet.get_or_create {doc}

        Look up an object with the given kwargs, creating one if necessary.
        Return a tuple of (object, created), where created is a boolean
        specifying whether an object was created.
        

## QuerySet.get_or_create#assign:self._for_write {lead}
The get() needs to be targeted at the write database in order
to avoid potential transaction consistency problems.

## QuerySet.get_or_create#try/except:self.model.DoesNotExist/try {lead}
Try to create an object using passed params.

## QuerySet.update_or_create {doc}

        Look up an object with the given kwargs, updating one with defaults
        if it exists, otherwise create a new one.
        Return a tuple (object, created), where created is a boolean
        specifying whether an object was created.
        

## QuerySet.update_or_create#with:transaction.atomic(using=self.db)/assign:obj, created {lead}
Lock the row so that a concurrent update is blocked until
update_or_create() has performed its save.

## QuerySet._extract_model_params {doc}

        Prepare `params` for creating a model instance based on the given
        kwargs; for use by get_or_create().
        

## QuerySet._extract_model_params#for:param in params/try/except:exceptions.FieldDoesNotExist/if:not (param in property_names and getattr(self.model, param).fset) {lead}
It's okay to use a model's property if it has a setter.

## QuerySet._earliest {doc}

        Return the earliest object according to fields (if given) or by the
        model's Meta.get_latest_by.
        

## QuerySet.first {doc}
Return the first object of a query or None if no match is found.

## QuerySet.last {doc}
Return the last object of a query or None if no match is found.

## QuerySet.in_bulk {doc}

        Return a dictionary mapping each of the given IDs to the object with
        that ID. If `id_list` isn't provided, evaluate the entire QuerySet.
        

## QuerySet.in_bulk#if:id_list is not None/if:batch_size and batch_size < len(id_list) {lead}
If the database has a limit on the number of query parameters
(e.g. SQLite), retrieve objects in batches if necessary.

## QuerySet.delete {doc}
Delete the records in the current QuerySet.

## QuerySet.delete#assign:del_query._for_write {lead}
The delete is actually 2 queries - one to find related objects,
and one to delete. Make sure that the discovery of related
objects is performed on the same database as the deletion.

## QuerySet.delete#assign:del_query.query.select_for_update {lead}
Disable non-supported fields.

## QuerySet.delete#assign:self._result_cache {lead}
Clear the result cache, in case this QuerySet gets reused.

## QuerySet._raw_delete {doc}

        Delete objects found from the given queryset in single direct SQL
        query. No signals are sent and there is no protection for cascades.
        

## QuerySet.update {doc}

        Update all elements in the current QuerySet, setting all the given
        fields to the appropriate values.
        

## QuerySet.update#assign:query.annotations {lead}
Clear any annotations so that they won't be present in subqueries.

## QuerySet._update {doc}

        A version of update() that accepts field objects instead of field names.
        Used primarily for model saving and not intended for use by general
        code (it requires too much poking around at model internals to be
        useful at that level).
        

## QuerySet._update#assign:query.annotations {lead}
Clear any annotations so that they won't be present in subqueries.

## QuerySet.contains {doc}
Return True if the queryset contains an object.

## QuerySet._prefetch_related_objects#call:prefetch_related_objects {lead}
This method can only be called once the result cache has been filled.

## QuerySet.raw {lead}
\#################################################
PUBLIC METHODS THAT RETURN A QUERYSET SUBCLASS #
\#################################################

## QuerySet.dates {doc}

        Return a list of date objects representing all available dates for
        the given field_name, scoped to 'kind'.
        

## QuerySet.datetimes {lead}
RemovedInDjango50Warning: when the deprecation ends, remove is_dst
argument.

## QuerySet.datetimes {doc}

        Return a list of datetime objects representing all available
        datetimes for the given field_name, scoped to 'kind'.
        

## QuerySet.none {doc}
Return an empty QuerySet.

## QuerySet.all {lead}
\#################################################################
PUBLIC METHODS THAT ALTER ATTRIBUTES AND RETURN A NEW QUERYSET #
\#################################################################

## QuerySet.all {doc}

        Return a new QuerySet that is a copy of the current one. This allows a
        QuerySet to proxy for a model manager in some cases.
        

## QuerySet.filter {doc}

        Return a new QuerySet instance with the args ANDed to the existing
        set.
        

## QuerySet.exclude {doc}

        Return a new QuerySet instance with NOT (args) ANDed to the existing
        set.
        

## QuerySet.complex_filter {doc}

        Return a new QuerySet instance with filter_obj added to the filters.

        filter_obj can be a Q object or a dictionary of keyword lookup
        arguments.

        This exists to support framework features such as 'limit_choices_to',
        and usually it will be more natural to use other methods.
        

## QuerySet._combinator_query#assign:clone {lead}
Clone the query to inherit the select list and everything

## QuerySet._combinator_query#call:clone.query.clear_ordering {lead}
Clear limits and ordering so they can be reapplied

## QuerySet.union#if:isinstance(self, EmptyQuerySet) {lead}
If the query is an EmptyQuerySet, combine all nonempty querysets.

## QuerySet.intersection#if:isinstance(self, EmptyQuerySet) {lead}
If any query is an EmptyQuerySet, return it.

## QuerySet.difference#if:isinstance(self, EmptyQuerySet) {lead}
If the query is an EmptyQuerySet, return it.

## QuerySet.select_for_update {doc}

        Return a new QuerySet instance that will select objects with a
        FOR UPDATE lock.
        

## QuerySet.select_related {doc}

        Return a new QuerySet instance that will select related objects.

        If fields are specified, they must be ForeignKey fields and only those
        related objects are included in the selection.

        If select_related(None) is called, clear the list.
        

## QuerySet.prefetch_related {doc}

        Return a new QuerySet instance that will prefetch the specified
        Many-To-One and Many-To-Many related objects when the QuerySet is
        evaluated.

        When prefetch_related() is called more than once, append to the list of
        prefetch lookups. If prefetch_related(None) is called, clear the list.
        

## QuerySet.annotate {doc}

        Return a query set in which the returned objects have been annotated
        with extra data or aggregations.
        

## QuerySet.alias {doc}

        Return a query set with added aliases for extra data or aggregations.
        

## QuerySet._annotate#for:arg in args/try {lead}
The default_alias property may raise a TypeError.

## QuerySet.order_by {doc}
Return a new QuerySet instance with the ordering changed.

## QuerySet.distinct {doc}

        Return a new QuerySet instance that will select only distinct results.
        

## QuerySet.extra {doc}
Add extra SQL fragments to the query.

## QuerySet.reverse {doc}
Reverse the ordering of the QuerySet.

## QuerySet.defer {doc}

        Defer the loading of data for certain fields until they are accessed.
        Add the set of deferred fields to any existing set of deferred fields.
        The only exception to this is if None is passed in as the only
        parameter, in which case removal all deferrals.
        

## QuerySet.only {doc}

        Essentially, the opposite of defer(). Only the fields passed into this
        method and that are not already specified as deferred are loaded
        immediately when the queryset is evaluated.
        

## QuerySet.only#if:fields == (None,)/raise:TypeError {lead}
Can only pass None to defer(), not only(), as the rest option.
That won't stop people trying to do this, so let's be explicit.

## QuerySet.using {doc}
Select which database this QuerySet should execute against.

## QuerySet.ordered#decorator:property {lead}
\##################################
PUBLIC INTROSPECTION ATTRIBUTES #
\##################################

## QuerySet.ordered {doc}

        Return True if the QuerySet is ordered -- i.e. has an order_by()
        clause or a default ordering on the model (or is empty).
        

## QuerySet.ordered#if:self.query.extra_order_by or self.query.order_by/elif:self.query.default_ordering and self.query.get_meta().ordering and not self.query.group_by/return {lead}
A default ordering doesn't affect GROUP BY queries.

## QuerySet.db {doc}
Return the database used if this query is executed now.

## QuerySet._insert {lead}
\##################
PRIVATE METHODS #
\##################

## QuerySet._insert {doc}

        Insert a new record for the given model. This provides an interface to
        the InsertQuery class and is how Model.save() is implemented.
        

## QuerySet._batched_insert {doc}

        Helper method for bulk_create() to insert objs one batch at a time.
        

## QuerySet._chain {doc}

        Return a copy of the current QuerySet that's ready for another
        operation.
        

## QuerySet._clone {doc}

        Return a copy of the current QuerySet. A lightweight alternative
        to deepcopy().
        

## QuerySet._next_is_sticky {doc}

        Indicate that the next filter call and the one following that should
        be treated as a single filter. This is only important when it comes to
        determining when to reuse tables for many-to-many filters. Required so
        that we can filter naturally on the results of related managers.

        This doesn't return a clone of the current QuerySet (it returns
        "self"). The method is only used internally and should be immediately
        followed by a filter() that does create a clone.
        

## QuerySet._merge_sanity_check {doc}
Check that two QuerySet classes may be merged.

## QuerySet._merge_known_related_objects {doc}

        Keep track of all known related objects from either QuerySet instance.
        

## QuerySet.resolve_expression#if:self._fields and len(self._fields) > 1/raise:TypeError {lead}
values() queryset can only be used as nested queries
if they are set up to select only a single field.

## QuerySet._add_hints {doc}

        Update hinting information for use by routers. Add new key/values or
        overwrite existing key/values.
        

## QuerySet._has_filters {doc}

        Check if this QuerySet has any filtering going on. This isn't
        equivalent with checking if all objects are present in results, for
        example, qs[1:]._has_filters() -> False.
        

## EmptyQuerySet {doc}

    Marker class to checking if a queryset is empty by .none():
        isinstance(qs.none(), EmptyQuerySet) -> True
    

## RawQuerySet {doc}

    Provide an iterator which converts the results of raw SQL queries into
    annotated model instances.
    

## RawQuerySet.resolve_model_init_order {doc}
Resolve the init field names and value positions.

## RawQuerySet.prefetch_related {doc}
Same as QuerySet.prefetch_related()

## RawQuerySet._clone {doc}
Same as QuerySet._clone()

## RawQuerySet.iterator#assign:db {lead}
Cache some things for performance reasons outside the loop.

## RawQuerySet.iterator#try/for:values in query/assign:model_init_values {lead}
Associate fields to values

## RawQuerySet.iterator#try/finally/if:hasattr(self.query, 'cursor') and self.query.cursor {lead}
Done iterating the Query. If it has its own cursor, close it.

## RawQuerySet.db {doc}
Return the database used if this query is executed now.

## RawQuerySet.using {doc}
Select the database this RawQuerySet should execute against.

## RawQuerySet.columns {doc}

        A list of model field names in the order they'll appear in the
        query results.
        

## RawQuerySet.columns#for:(query_name, model_name) in self.translations.items() {lead}
Adjust any column names which don't match field names

## RawQuerySet.columns#for:(query_name, model_name) in self.translations.items()/try {lead}
Ignore translations for nonexistent column names

## RawQuerySet.model_fields {doc}
A dict mapping column names to model field names.

## Prefetch.prefetch_through {lead}
`prefetch_through` is the path we traverse to perform the prefetch.

## Prefetch.prefetch_to {lead}
`prefetch_to` is the path to the attribute that stores the result.

## Prefetch.__getstate__#if:self.queryset is not None/assign:queryset._result_cache {lead}
Prevent the QuerySet from being evaluated

## normalize_prefetch_lookups {doc}
Normalize lookups into Prefetch objects.

## prefetch_related_objects {doc}

    Populate prefetched object caches for a list of model instances based on
    the lookups/Prefetch instances given.
    

## prefetch_related_objects#if:not model_instances/return {trail}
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

## prefetch_related_objects#while:all_lookups/for:level, through_attr in enumerate(through_attrs)/if:not obj_list {lead}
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

## prefetch_related_objects#while:all_lookups/for:level, through_attr in enumerate(through_attrs)/if:obj_to_fetch/if:not (prefetch_to in done_queries and lookup in auto_lookups and descriptor in followed_descriptors) {lead}
We need to ensure we don't keep adding lookups from the
same relationships to stop infinite recursion. So, if we
are already on an automatically added lookup, don't add
the new lookups from relationships we've seen already.

## prefetch_related_objects#while:all_lookups/for:level, through_attr in enumerate(through_attrs)/if:obj_to_fetch/call:followed_descriptors.add/arg:descriptor {post}
Either a singly related object that has already been fetched
(e.g. via select_related), or hopefully some other property
that doesn't support prefetching but needs to be traversed.

## prefetch_related_objects#while:all_lookups/for:level, through_attr in enumerate(through_attrs)/if:obj_to_fetch/else/assign:new_obj_list {lead}
We replace the current list of parent objects with the list
of related objects, filtering out empty or missing values so
that we can continue with nullable or reverse relations.

## prefetch_related_objects#while:all_lookups/for:level, through_attr in enumerate(through_attrs)/if:obj_to_fetch/else/for:obj in obj_list/if:through_attr in getattr(obj, '_prefetched_objects_cache', ())/assign:new_obj {lead}
If related objects have been prefetched, use the
cache rather than the object's through_attr.

## prefetch_related_objects#while:all_lookups/for:level, through_attr in enumerate(through_attrs)/if:obj_to_fetch/else/for:obj in obj_list/if:isinstance(new_obj, list) {lead}
We special-case `list` rather than something more generic
like `Iterable` because we don't want to accidentally match
user models that define __iter__.

## get_prefetcher {doc}

    For the attribute 'through_attr' on the given instance, find
    an object that has a get_prefetch_queryset().
    Return a 4 tuple containing:
    (the object with get_prefetch_queryset (or None),
     the descriptor object representing this relationship (or None),
     a boolean that is False if the attribute was not found at all,
     a function that takes an instance and returns a boolean that is True if
     the attribute has already been fetched for that instance)
    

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

    Helper function for prefetch_related_objects().

    Run prefetches on all instances using the prefetcher object,
    assigning results to relevant caches in instance.

    Return the prefetched objects along with any additional prefetches that
    must be done due to prefetch_related lookups found from default managers.
    

## prefetch_one_level#param:instances {post}
prefetcher must have a method get_prefetch_queryset() which takes a list
of instances, and returns a tuple:

## prefetch_one_level#assign:rel_qs, rel_obj_attr, instance_attr, single, cache_name, is_descriptor {lead~1}
(queryset of instances of self.model that are related to passed in instances,
 callable that gets value to be matched for returned instances,
 callable that gets value to be matched for passed in instances,
 boolean that is True for singly related objects,
 cache or field name to assign to,
 boolean that is True when the previous argument is a cache name vs a field name).

## prefetch_one_level#assign:rel_qs, rel_obj_attr, instance_attr, single, cache_name, is_descriptor {lead~2}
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

## prefetch_one_level#for:obj in instances/if:single/if:as_attr/call:setattr {lead}
A to_attr has been given for the prefetch.

## prefetch_one_level#for:obj in instances/if:single/if:as_attr/elif:is_descriptor/call:setattr {lead}
cache_name points to a field name in obj.
This field is a descriptor for a related object.

## prefetch_one_level#for:obj in instances/if:single/if:as_attr/else/assign:obj._state.fields_cache[cache_name] {lead}
No to_attr has been given for this prefetch operation and the
cache_name does not point to a descriptor. Store the value of
the field in the object's field cache.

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
 - local_setter, remote_setter: Methods to set cached values on
   the object being populated and on the remote object. Usually
   these are Field.set_cached_value() methods.
