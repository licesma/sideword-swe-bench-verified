---
style: plain
---

## <module> {doc}

Various data structures used in query construction.

Factored out from django.db.models.query to avoid making the main module very
large and/or so that they can be used by other modules without getting into
circular import difficulties.


## PathInfo {lead}
PathInfo is used when converting lookups (fk__somecol). The contents
describe the relation in Model terms (model Options and Fields for both
sides of the relation. The join_field is the field backing the relation.

## InvalidQuery {doc}

    The query passed to raw isn't a safe query to use with raw.
    

## subclasses#for:subclass in cls.__subclasses__() {lead}
Python 2 lacks 'yield from', which could replace the inner loop

## subclasses#for:subclass in cls.__subclasses__()/for:item in subclasses(subclass) {lead}
yield from subclasses(subclass)

## QueryWrapper {doc}

    A type that indicates the contents are an SQL fragment and the associate
    parameters. Can be used to pass opaque data to a where-clause, for example.
    

## Q {doc}

    Encapsulates filters as objects that can then be combined logically (using
    `&` and `|`).
    

## Q.AND {lead}
Connection types

## Q.resolve_expression#assign:clause, joins {lead}
We must promote any new joins to left outer joins so that when Q is
used as an expression, rows aren't filtered due to joins.

## DeferredAttribute {doc}

    A wrapper for a deferred-loading field. When the value is read from this
    object the first time, the query is executed.
    

## DeferredAttribute.__get__ {doc}

        Retrieves and caches the value from the datastore on the first lookup.
        Returns the cached value.
        

## DeferredAttribute.__get__#if:data.get(self.field_name, self) is self/assign:val {lead}
Let's see if the field is part of the parent chain. If so we
might be able to reuse the already loaded value. Refs #18343.

## DeferredAttribute._check_parent_chain {doc}

        Check if the field value can be fetched from a parent field already
        loaded in the instance. This can be done if the to-be fetched
        field is a primary key field.
        

## RegisterLookupMixin.merge_dicts {doc}

        Merge dicts in reverse to preference the order of the original list. e.g.,
        merge_dicts([a, b]) will preference the keys in 'a' over those in 'b'.
        

## RegisterLookupMixin._unregister_lookup {doc}

        Remove given lookup from cls lookups. For use in tests only as it's
        not thread-safe.
        

## select_related_descend {doc}

    Returns True if this field should be used to descend deeper for
    select_related() purposes. Used by both the query construction code
    (sql.query.fill_related_selections()) and the model instance creation code
    (query.get_klass_info()).

    Arguments:
     * field - the field to be checked
     * restricted - a boolean field, indicating if the field list has been
       manually restricted using a requested clause)
     * requested - The select_related() dictionary.
     * load_fields - the set of fields to be loaded on this model
     * reverse - boolean, True if we are checking a reverse select related
    

## refs_expression {doc}

    A helper method to check if the lookup_parts contains references
    to the given annotations set. Because the LOOKUP_SEP is contained in the
    default annotation names we must check each prefix of the lookup_parts
    for a match.
    

## check_rel_lookup_compatibility {doc}

    Check that self.model is compatible with target_opts. Compatibility
    is OK if:
      1) model and opts match (where proxy inheritance is removed)
      2) model is parent of opts' model or the other way around
    

## check_rel_lookup_compatibility#return {lead}
If the field is a primary key, then doing a query against the field's
model is ok, too. Consider the case:
class Restaurant(models.Model):
    place = OnetoOneField(Place, primary_key=True):
Restaurant.objects.filter(pk__in=Restaurant.objects.all()).
If we didn't have the primary key check, then pk__in (== place__in) would
give Place's opts as the target opts, but Restaurant isn't compatible
with that. This logic applies only to primary keys, as when doing __in=qs,
we are going to turn this into __in=qs.values('pk') later on.
