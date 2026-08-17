---
style: plain
---

## <module> {doc}

Accessors for related objects.

When a field defines a relation between two models, each model class provides
an attribute to access related instances of the other model class (unless the
reverse accessor has been disabled with related_name='+').

Accessors are implemented as descriptors in order to customize access and
assignment. This module defines the descriptor classes.

Forward accessors follow foreign keys. Reverse accessors trace them back. For
example, with the following models::

    class Parent(Model):
        pass

    class Child(Model):
        parent = ForeignKey(Parent, related_name='children')

 ``child.parent`` is a forward many-to-one relation. ``parent.children`` is a
reverse many-to-one relation.

There are three types of relations (many-to-one, one-to-one, and many-to-many)
and two directions (forward and reverse) for a total of six combinations.

1. Related instance on the forward side of a many-to-one relation:
   ``ForwardManyToOneDescriptor``.

   Uniqueness of foreign key values is irrelevant to accessing the related
   instance, making the many-to-one and one-to-one cases identical as far as
   the descriptor is concerned. The constraint is checked upstream (unicity
   validation in forms) or downstream (unique indexes in the database).

2. Related instance on the forward side of a one-to-one
   relation: ``ForwardOneToOneDescriptor``.

   It avoids querying the database when accessing the parent link field in
   a multi-table inheritance scenario.

3. Related instance on the reverse side of a one-to-one relation:
   ``ReverseOneToOneDescriptor``.

   One-to-one relations are asymmetrical, despite the apparent symmetry of the
   name, because they're implemented in the database with a foreign key from
   one table to another. As a consequence ``ReverseOneToOneDescriptor`` is
   slightly different from ``ForwardManyToOneDescriptor``.

4. Related objects manager for related instances on the reverse side of a
   many-to-one relation: ``ReverseManyToOneDescriptor``.

   Unlike the previous two classes, this one provides access to a collection
   of objects. It returns a manager rather than an instance.

5. Related objects manager for related instances on the forward or reverse
   sides of a many-to-many relation: ``ManyToManyDescriptor``.

   Many-to-many relations are symmetrical. The syntax of Django models
   requires declaring them on one side but that's an implementation detail.
   They could be declared on the other side without any change in behavior.
   Therefore the forward and reverse descriptors can be the same.

   If you're looking for ``ForwardManyToManyDescriptor`` or
   ``ReverseManyToManyDescriptor``, use ``ManyToManyDescriptor`` instead.


## ForwardManyToOneDescriptor {doc}

    Accessor to the related object on the forward side of a many-to-one or
    one-to-one (via ForwardOneToOneDescriptor subclass) relation.

    In the example::

        class Child(Model):
            parent = ForeignKey(Parent, related_name='children')

    ``child.parent`` is a ``ForwardManyToOneDescriptor`` instance.
    

## ForwardManyToOneDescriptor.RelatedObjectDoesNotExist#return {lead}
The exception can't be created at initialization time since the
related model might not be resolved yet; `rel.model` might still be
a string model reference.

## ForwardManyToOneDescriptor.get_prefetch_queryset#if:self.field.remote_field.is_hidden() or len(self.field.foreign_related_fields) == 1 {lead}
FIXME: This will need to be revisited when we introduce support for
composite fields. In the meantime we take this practical approach to
solve a regression on 1.6 when the reverse manager in hidden
(related_name ends with a '+'). Refs #21410.
The check for len(...) == 1 is a special case that allows the query
to be join-less and smaller. Refs #21760.

## ForwardManyToOneDescriptor.get_prefetch_queryset#if:not self.field.remote_field.multiple {lead}
Since we're going to assign directly in the cache,
we must manage the reverse relation cache manually.

## ForwardManyToOneDescriptor.get_object#return {lead}
Assuming the database enforces foreign keys, this won't fail.

## ForwardManyToOneDescriptor.__get__ {doc}

        Get the related instance through the forward relation.

        With the example above, when getting ``child.parent``:

        - ``self`` is the descriptor managing the ``parent`` attribute
        - ``instance`` is the ``child`` instance
        - ``cls`` is the ``Child`` class (we don't need it)
        

## ForwardManyToOneDescriptor.__get__#try {lead}
The related instance is loaded from the database and then cached in
the attribute defined in self.cache_name. It can also be pre-cached
by the reverse accessor (ReverseOneToOneDescriptor).

## ForwardManyToOneDescriptor.__get__#try/except:AttributeError/if:None in val/else/if:not self.field.remote_field.multiple {lead}
If this is a one-to-one relation, set the reverse accessor
cache on the related object to the current instance to avoid
an extra SQL query if it's accessed later on.

## ForwardManyToOneDescriptor.__set__ {doc}

        Set the related instance through the forward relation.

        With the example above, when setting ``child.parent = parent``:

        - ``self`` is the descriptor managing the ``parent`` attribute
        - ``instance`` is the ``child`` instance
        - ``value`` is the ``parent`` instance on the right of the equal sign
        

## ForwardManyToOneDescriptor.__set__#if:value is not None and not isinstance(value, self.field.remote_field.model._meta.concrete_model) {lead}
An object must be an instance of the related class.

## ForwardManyToOneDescriptor.__set__#if:value is None {lead}
If we're setting the value of a OneToOneField to None, we need to clear
out the cache on any old related object. Otherwise, deleting the
previously-related object will also cause this object to be deleted,
which is wrong.

## ForwardManyToOneDescriptor.__set__#if:value is None/assign:related {lead}
Look up the previously-related object, which may still be available
since we've not yet cleared out the related field.
Use the cache directly, instead of the accessor; if we haven't
populated the cache, then we don't care - we're only accessing
the object to invalidate the accessor cache, so there's no
need to populate the cache just to expire it again.

## ForwardManyToOneDescriptor.__set__#if:value is None/if:related is not None {lead}
If we've got an old related object, we need to clear out its
cache. This cache also might not exist if the related object
hasn't been accessed yet.

## ForwardManyToOneDescriptor.__set__#if:value is None/else {lead}
Set the values of the related field.

## ForwardManyToOneDescriptor.__set__#call:setattr {lead}
Set the related instance cache used by __get__ to avoid an SQL query
when accessing the attribute we just set.

## ForwardManyToOneDescriptor.__set__#if:value is not None and not self.field.remote_field.multiple {lead}
If this is a one-to-one relation, set the reverse accessor cache on
the related object to the current instance to avoid an extra SQL
query if it's accessed later on.

## ForwardOneToOneDescriptor {doc}

    Accessor to the related object on the forward side of a one-to-one relation.

    In the example::

        class Restaurant(Model):
            place = OneToOneField(Place, related_name='restaurant')

    ``restaurant.place`` is a ``ForwardOneToOneDescriptor`` instance.
    

## ForwardOneToOneDescriptor.get_object#if:self.field.remote_field.parent_link/assign:rel_model {lead}
Because it's a parent link, all the data is available in the
instance, so populate the parent model with this data.

## ForwardOneToOneDescriptor.get_object#if:self.field.remote_field.parent_link/if:not any(field in fields for field in deferred) {lead}
If any of the related model's fields are deferred, fallback to
fetching all fields from the related model. This avoids a query
on the related model for every deferred field.

## ReverseOneToOneDescriptor {doc}

    Accessor to the related object on the reverse side of a one-to-one
    relation.

    In the example::

        class Restaurant(Model):
            place = OneToOneField(Place, related_name='restaurant')

    ``place.restaurant`` is a ``ReverseOneToOneDescriptor`` instance.
    

## ReverseOneToOneDescriptor.RelatedObjectDoesNotExist#return {lead}
The exception isn't created at initialization time for the sake of
consistency with `ForwardManyToOneDescriptor`.

## ReverseOneToOneDescriptor.get_prefetch_queryset#assign:rel_obj_cache_name {lead}
Since we're going to assign directly in the cache,
we must manage the reverse relation cache manually.

## ReverseOneToOneDescriptor.__get__ {doc}

        Get the related instance through the reverse relation.

        With the example above, when getting ``place.restaurant``:

        - ``self`` is the descriptor managing the ``restaurant`` attribute
        - ``instance`` is the ``place`` instance
        - ``cls`` is the ``Place`` class (unused)

        Keep in mind that ``Restaurant`` holds the foreign key to ``Place``.
        

## ReverseOneToOneDescriptor.__get__#try {lead}
The related instance is loaded from the database and then cached in
the attribute defined in self.cache_name. It can also be pre-cached
by the forward accessor (ForwardManyToOneDescriptor).

## ReverseOneToOneDescriptor.__get__#try/except:AttributeError/if:related_pk is None/else/try/else/call:setattr {lead}
Set the forward accessor cache on the related object to
the current instance to avoid an extra SQL query if it's
accessed later on.

## ReverseOneToOneDescriptor.__set__ {doc}

        Set the related instance through the reverse relation.

        With the example above, when setting ``place.restaurant = restaurant``:

        - ``self`` is the descriptor managing the ``restaurant`` attribute
        - ``instance`` is the ``place`` instance
        - ``value`` is the ``restaurant`` instance on the right of the equal sign

        Keep in mind that ``Restaurant`` holds the foreign key to ``Place``.
        

## ReverseOneToOneDescriptor.__set__#param:self {post}
The similarity of the code below to the code in
ForwardManyToOneDescriptor is annoying, but there's a bunch
of small differences that would make a common base class convoluted.

## ReverseOneToOneDescriptor.__set__#if:value is None/try {lead}
Update the cached related instance (if any) & clear the cache.

## ReverseOneToOneDescriptor.__set__#if:value is None/elif:not isinstance(value, self.related.related_model)/raise:ValueError {lead}
An object must be an instance of the related class.

## ReverseOneToOneDescriptor.__set__#if:value is None/else/for:index, field in enumerate(self.related.field.local_related_fields) {lead}
Set the value of the related field to the value of the related object's related field

## ReverseOneToOneDescriptor.__set__#if:value is None/else/call:setattr~1 {lead}
Set the related instance cache used by __get__ to avoid an SQL query
when accessing the attribute we just set.

## ReverseOneToOneDescriptor.__set__#if:value is None/else/call:setattr~2 {lead}
Set the forward accessor cache on the related object to the current
instance to avoid an extra SQL query if it's accessed later on.

## ReverseManyToOneDescriptor {doc}

    Accessor to the related objects manager on the reverse side of a
    many-to-one relation.

    In the example::

        class Child(Model):
            parent = ForeignKey(Parent, related_name='children')

    ``parent.children`` is a ``ReverseManyToOneDescriptor`` instance.

    Most of the implementation is delegated to a dynamically defined manager
    class built by ``create_forward_many_to_many_manager()`` defined below.
    

## ReverseManyToOneDescriptor.__get__ {doc}

        Get the related objects through the reverse relation.

        With the example above, when getting ``parent.children``:

        - ``self`` is the descriptor managing the ``children`` attribute
        - ``instance`` is the ``parent`` instance
        - ``cls`` is the ``Parent`` class (unused)
        

## ReverseManyToOneDescriptor._get_set_deprecation_msg_params#return {lead}
RemovedInDjango20Warning

## ReverseManyToOneDescriptor.__set__ {doc}

        Set the related objects through the reverse relation.

        With the example above, when setting ``parent.children = children``:

        - ``self`` is the descriptor managing the ``children`` attribute
        - ``instance`` is the ``parent`` instance
        - ``value`` is the ``children`` sequence on the right of the equal sign
        

## create_reverse_many_to_one_manager {doc}

    Create a manager for the reverse side of a many-to-one relation.

    This manager subclasses another manager, generally the default manager of
    the related model, and adds behaviors specific to many-to-one relations.
    

## create_reverse_many_to_one_manager.RelatedManager.__call__#assign:manager {lead}
We use **kwargs rather than a kwarg argument to enforce the
`manager='manager_name'` syntax.

## create_reverse_many_to_one_manager.RelatedManager._apply_rel_filters {doc}

            Filter the queryset for the instance this manager is bound to.
            

## create_reverse_many_to_one_manager.RelatedManager._remove_prefetched_objects#try/except:(AttributeError, KeyError)/pass {trail}
nothing to clear from cache

## create_reverse_many_to_one_manager.RelatedManager.get_prefetch_queryset#for:rel_obj in queryset {lead}
Since we just bypassed this class' get_queryset(), we must manage
the reverse relation manually.

## create_reverse_many_to_one_manager.RelatedManager#if:rel.field.null {lead}
remove() and clear() are only provided if the ForeignKey can have a value of null.

## create_reverse_many_to_one_manager.RelatedManager.remove#for:obj in objs/if:self.field.get_local_related_value(obj) == val {lead}
Is obj actually part of this descriptor set?

## create_reverse_many_to_one_manager.RelatedManager._clear#if:bulk/call:queryset.update {lead}
`QuerySet.update()` is intrinsically atomic.

## create_reverse_many_to_one_manager.RelatedManager.set#assign:objs {lead}
Force evaluation of `objs` in case it's a queryset whose value
could be affected by `manager.clear()`. Refs #19816.

## ManyToManyDescriptor {doc}

    Accessor to the related objects manager on the forward and reverse sides of
    a many-to-many relation.

    In the example::

        class Pizza(Model):
            toppings = ManyToManyField(Topping, related_name='pizzas')

    ``pizza.toppings`` and ``topping.pizzas`` are ``ManyToManyDescriptor``
    instances.

    Most of the implementation is delegated to a dynamically defined manager
    class built by ``create_forward_many_to_many_manager()`` defined below.
    

## ManyToManyDescriptor.through#return {lead}
through is provided so that you have easy access to the through
model (Book.authors.through) for inlines, etc. This is done as
a property to ensure that the fully resolved value is returned.

## ManyToManyDescriptor._get_set_deprecation_msg_params#return {lead}
RemovedInDjango20Warning

## create_forward_many_to_many_manager {doc}

    Create a manager for the either side of a many-to-many relation.

    This manager subclasses another manager, generally the default manager of
    the related model, and adds behaviors specific to many-to-many relations.
    

## create_forward_many_to_many_manager.ManyRelatedManager.__init__#if:instance.pk is None {lead}
Even if this relation is not to pk, we require still pk value.
The wish is that the instance has been already saved to DB,
although having a pk value isn't a guarantee of that.

## create_forward_many_to_many_manager.ManyRelatedManager.__call__#assign:manager {lead}
We use **kwargs rather than a kwarg argument to enforce the
`manager='manager_name'` syntax.

## create_forward_many_to_many_manager.ManyRelatedManager._build_remove_filters#assign:removed_vals_filters {lead}
No need to add a subquery condition if removed_vals is a QuerySet without
filters.

## create_forward_many_to_many_manager.ManyRelatedManager._apply_rel_filters {doc}

            Filter the queryset for the instance this manager is bound to.
            

## create_forward_many_to_many_manager.ManyRelatedManager._remove_prefetched_objects#try/except:(AttributeError, KeyError)/pass {trail}
nothing to clear from cache

## create_forward_many_to_many_manager.ManyRelatedManager.get_prefetch_queryset#assign:fk {lead~1}
M2M: need to annotate the query in order to get the primary model
that the secondary model was actually related to. We know that
there will already be a join on the join table, so we can just add
the select.

## create_forward_many_to_many_manager.ManyRelatedManager.get_prefetch_queryset#assign:fk {lead~2}
For non-autocreated 'through' models, can't assume we are
dealing with PK values.

## create_forward_many_to_many_manager.ManyRelatedManager.add#with:transaction.atomic(using=db, savepoint=False)/if:self.symmetrical {lead}
If this is a symmetrical m2m relation to self, add the mirror entry in the m2m table

## create_forward_many_to_many_manager.ManyRelatedManager.set#assign:objs {lead}
Force evaluation of `objs` in case it's a queryset whose value
could be affected by `manager.clear()`. Refs #19816.

## create_forward_many_to_many_manager.ManyRelatedManager.create#if:not self.through._meta.auto_created {lead}
This check needs to be done here, since we can't later remove this
from the method lookup table, as we do with add and remove.

## create_forward_many_to_many_manager.ManyRelatedManager.get_or_create#if:created {lead}
We only need to add() if created because if we got an object back
from get() then the relationship already exists.

## create_forward_many_to_many_manager.ManyRelatedManager.update_or_create#if:created {lead}
We only need to add() if created because if we got an object back
from get() then the relationship already exists.

## create_forward_many_to_many_manager.ManyRelatedManager._add_items#param:self {post}
source_field_name: the PK fieldname in join table for the source object
target_field_name: the PK fieldname in join table for the target object
*objs - objects to add. Either object instances, or primary keys of object instances.

## create_forward_many_to_many_manager.ManyRelatedManager._add_items#import:django.db.models {lead}
If there aren't any objects, there is nothing to do.

## create_forward_many_to_many_manager.ManyRelatedManager._add_items#if:objs/with:transaction.atomic(using=db, savepoint=False)/if:self.reverse or source_field_name == self.source_field_name~1/call:signals.m2m_changed.send {lead}
Don't send the signal when we are inserting the
duplicate data row for symmetrical reverse entries.

## create_forward_many_to_many_manager.ManyRelatedManager._add_items#if:objs/with:transaction.atomic(using=db, savepoint=False)/call:self.through._default_manager.using(db).bulk_create {lead}
Add the ones that aren't there already

## create_forward_many_to_many_manager.ManyRelatedManager._add_items#if:objs/with:transaction.atomic(using=db, savepoint=False)/if:self.reverse or source_field_name == self.source_field_name~2/call:signals.m2m_changed.send {lead}
Don't send the signal when we are inserting the
duplicate data row for symmetrical reverse entries.

## create_forward_many_to_many_manager.ManyRelatedManager._remove_items#if:not objs {lead}
source_field_name: the PK colname in join table for the source object
target_field_name: the PK colname in join table for the target object
*objs - objects to remove

## create_forward_many_to_many_manager.ManyRelatedManager._remove_items#assign:old_ids {lead}
Check that all the objects are of the right type

## create_forward_many_to_many_manager.ManyRelatedManager._remove_items#with:transaction.atomic(using=db, savepoint=False)/call:signals.m2m_changed.send~1 {lead}
Send a signal to the other end if need be.
