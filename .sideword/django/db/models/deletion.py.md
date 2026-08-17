---
style: plain
---

## get_candidate_relations_to_delete#return {lead}
The candidate relations are the ones that come from N-1 and 1-1 relations.
N-N  (i.e., many-to-many) relations aren't candidates for deletion.

## Collector.data {lead}
Initially, {model: {instances}}, later values become lists.

## Collector.field_updates {trail}
{model: {(field, value): {instances}}}

## Collector.fast_deletes {lead}
fast_deletes is a list of queryset-likes that can be deleted without
fetching the objects into memory.

## Collector.dependencies {lead}
Tracks deletion-order dependency for databases without transactions
or ability to defer constraint checks. Only concrete model classes
should be included, as the dependencies exist only between actual
database tables; proxy models are represented here by their concrete
parent.

## Collector.dependencies {trail}
{model: {models}}

## Collector.add {doc}

        Adds 'objs' to the collection of objects to be deleted.  If the call is
        the result of a cascade, 'source' should be the model that caused it,
        and 'nullable' should be set to True if the relation can be null.

        Returns a list of all objects that were not already collected.
        

## Collector.add#if:source is not None and not nullable {lead}
Nullable relationships can be ignored -- they are nulled out before
deleting, and therefore do not affect the order in which objects have
to be deleted.

## Collector.add_field_update {doc}

        Schedules a field update. 'objs' must be a homogeneous iterable
        collection of model instances (e.g. a QuerySet).
        

## Collector.can_fast_delete {doc}

        Determines if the objects in the given queryset-like can be
        fast-deleted. This can be done if there are no cascades, no
        parents and no signal listeners for the object class.

        The 'from_field' tells where we are coming from - we need this to
        determine if the objects are in fact to be deleted. Allows also
        skipping parent -> child -> parent chain preventing fast delete of
        the child.
        

## Collector.can_fast_delete#assign:opts {lead}
The use of from_field comes from the need to avoid cascade back to
parent when parent delete is cascading to child.

## Collector.can_fast_delete#for:related in get_candidate_relations_to_delete(opts) {lead}
Foreign keys pointing to this model, both from m2m and other
models.

## Collector.can_fast_delete#for:field in model._meta.private_fields/if:hasattr(field, 'bulk_related_objects')/return {lead}
It's something like generic foreign key.

## Collector.get_del_batches {doc}

        Returns the objs in suitably sized batches for the used connection.
        

## Collector.collect {doc}

        Adds 'objs' to the collection of objects to be deleted as well as all
        parent instances.  'objs' must be a homogeneous iterable collection of
        model instances (e.g. a QuerySet).  If 'collect_related' is True,
        related objects will be handled by their respective on_delete handler.

        If the call is the result of a cascade, 'source' should be the model
        that caused it and 'nullable' should be set to True, if the relation
        can be null.

        If 'reverse_dependency' is True, 'source' will be deleted before the
        current model, rather than after. (Needed for cascading to parent
        models, the one case in which the cascade follows the forwards
        direction of an FK rather than the reverse direction.)

        If 'keep_parents' is True, data of parent model's will be not deleted.
        

## Collector.collect#if:not keep_parents/assign:concrete_model {lead}
Recursively collect concrete model's parent models, but not their
related objects. These will be found by meta.get_fields()

## Collector.collect#if:collect_related/for:field in model._meta.private_fields/if:hasattr(field, 'bulk_related_objects')/assign:sub_objs {lead}
It's something like generic foreign key.

## Collector.related_objects {doc}

        Gets a QuerySet of objects related to ``objs`` via the relation ``related``.
        

## Collector.delete#for:model, instances in self.data.items() {lead}
sort instance collections

## Collector.delete#call:self.sort {lead}
if possible, bring the models in an order suitable for databases that
don't support transactions or cannot defer constraint checks until the
end of a transaction.

## Collector.delete#assign:deleted_counter {lead}
number of objects deleted for each model label

## Collector.delete#with:transaction.atomic(using=self.using, savepoint=False)/for:model, obj in self.instances_with_model() {lead}
send pre_delete signals

## Collector.delete#with:transaction.atomic(using=self.using, savepoint=False)/for:qs in self.fast_deletes {lead}
fast deletes

## Collector.delete#with:transaction.atomic(using=self.using, savepoint=False)/for:model, instances_for_fieldvalues in six.iteritems(self.field_updates) {lead}
update fields

## Collector.delete#with:transaction.atomic(using=self.using, savepoint=False)/for:instances in six.itervalues(self.data) {lead}
reverse instance collections

## Collector.delete#with:transaction.atomic(using=self.using, savepoint=False)/for:model, instances in six.iteritems(self.data) {lead}
delete instances

## Collector.delete#for:model, instances_for_fieldvalues in six.iteritems(self.field_updates) {lead}
update collected instances
