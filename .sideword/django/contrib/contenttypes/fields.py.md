---
style: plain
---

## GenericForeignKey {doc}

    Provide a generic many-to-one relation through the ``content_type`` and
    ``object_id`` fields.

    This class also doubles as an accessor to the related object (similar to
    ForwardManyToOneDescriptor) by adding itself as a model attribute.
    

## GenericForeignKey.auto_created {lead}
Field flags

## GenericForeignKey.get_filter_kwargs_for_object {doc}
See corresponding method on Field

## GenericForeignKey.get_forward_related_filter {doc}
See corresponding method on RelatedField

## GenericForeignKey._check_content_type_field {doc}

        Check if field named `field_name` in model `model` exists and is a
        valid content_type field (is a ForeignKey to ContentType).
        

## GenericForeignKey.get_content_type#if:obj is not None/else/raise:Exception {lead}
This should never happen. I love comments like this, don't you?

## GenericForeignKey.get_prefetch_queryset#assign:fk_dict {lead}
For efficiency, group the instances by content type and then do one
query per model

## GenericForeignKey.get_prefetch_queryset#assign:instance_dict {lead}
We need one instance for each group in order to get the right db:

## GenericForeignKey.get_prefetch_queryset#for:instance in instances/assign:ct_id {lead}
We avoid looking for values if either ct_id or fkey value is None

## GenericForeignKey.get_prefetch_queryset.gfk_key {lead}
For doing the join in Python, we have to match both the FK val and the
content type, so we use a callable that returns a (fk, class) pair.

## GenericForeignKey.__get__#assign:f {lead}
Don't use getattr(instance, self.ct_field) here because that might
reload the same ContentType over and over (#5570). Instead, get the
content type ID here, and later when the actual instance is needed,
use ContentType.objects.get_for_id(), which has a global cache.

## GenericRel {doc}

    Used by GenericRelation to store information about the relation.
    

## GenericRelation {doc}

    Provide a reverse to a relation created by a GenericForeignKey.
    

## GenericRelation.auto_created {lead}
Field flags

## GenericRelation.__init__#assign:kwargs['null'] {lead}
Reverse relations are always nullable (Django can't enforce that a
foreign key on the related model points to this model).

## GenericRelation.__init__#call:super().__init__ {lead}
This construct is somewhat of an abuse of ForeignObject. This field
represents a relation from pk to object_id field. But, this relation
isn't direct, the join is generated reverse along foreign key. So,
the from_field is object_id field, to_field is pk because of the
reverse join.

## GenericRelation._is_matching_generic_foreign_key {doc}

        Return True if field is a GenericForeignKey whose content type and
        object id fields correspond to the equivalent attributes on this
        GenericRelation.
        

## GenericRelation._get_path_info_with_parent {doc}

        Return the path that joins the current model through any parent models.
        The idea is that if you have a GFK defined on a parent model then we
        need to join the parent model first, then the child model.
        

## GenericRelation._get_path_info_with_parent#assign:path {lead}
With an inheritance chain ChildTag -> Tag and Tag defines the
GenericForeignKey, and a TaggedItem model has a GenericRelation to
ChildTag, then we need to generate a join from TaggedItem to Tag
(as Tag.object_id == TaggedItem.pk), and another join from Tag to
ChildTag (as that is where the relation is to). Do this by first
generating a join to the parent model, then generating joins to the
child models.

## GenericRelation._get_path_info_with_parent#assign:parent_field_chain {lead}
Collect joins needed for the parent -> child chain. This is easiest
to do if we collect joins for the child -> parent chain and then
reverse the direction (call to reverse() and use of
field.remote_field.get_path_info()).

## GenericRelation.contribute_to_class#if:self.mti_inherited {lead}
Disable the reverse relation for fields inherited by subclasses of a
model in multi-table inheritance. The reverse relation points to the
field of the base model.

## GenericRelation.contribute_to_class#if:not cls._meta.abstract {lead}
Add get_RELATED_order() and set_RELATED_order() to the model this
field belongs to, if the model on the other end of this relation
is ordered with respect to its corresponding GenericForeignKey.

## GenericRelation.get_content_type {doc}

        Return the content type associated with this field's model.
        

## GenericRelation.bulk_related_objects {doc}

        Return all objects related to ``objs`` via this ``GenericRelation``.
        

## ReverseGenericManyToOneDescriptor {doc}

    Accessor to the related objects manager on the one-to-many relation created
    by GenericRelation.

    In the example::

        class Post(Model):
            comments = GenericRelation(Comment)

    ``post.comments`` is a ReverseGenericManyToOneDescriptor instance.
    

## create_generic_related_manager {doc}

    Factory function to create a manager that subclasses another manager
    (generally the default manager of a given model) and adds behaviors
    specific to generic relations.
    

## create_generic_related_manager.GenericRelatedObjectManager._apply_rel_filters {doc}

            Filter the queryset for the instance this manager is bound to.
            

## create_generic_related_manager.GenericRelatedObjectManager._remove_prefetched_objects#try/except:(AttributeError, KeyError)/pass {trail}
nothing to clear from cache

## create_generic_related_manager.GenericRelatedObjectManager.get_prefetch_queryset#assign:content_type_queries {lead}
Group instances by content types.

## create_generic_related_manager.GenericRelatedObjectManager.get_prefetch_queryset#assign:object_id_converter {lead}
We (possibly) need to convert object IDs to the type of the
instances' PK in order to match up instances:

## create_generic_related_manager.GenericRelatedObjectManager._clear#if:bulk/call:queryset.delete {lead}
`QuerySet.delete()` creates its own atomic block which
contains the `pre_delete` and `post_delete` signal handlers.

## create_generic_related_manager.GenericRelatedObjectManager.set#assign:objs {lead}
Force evaluation of `objs` in case it's a queryset whose value
could be affected by `manager.clear()`. Refs #19816.
