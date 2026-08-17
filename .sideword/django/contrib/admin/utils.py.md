---
style: plain
---

## FieldIsAForeignKeyColumnName {doc}
A field is a foreign key attname, i.e. <FK>_id.

## lookup_needs_distinct {doc}

    Returns True if 'distinct()' should be used to query the given lookup path.
    

## lookup_needs_distinct#if:lookup_fields[-1] in QUERY_TERMS {lead}
Remove the last item of the lookup path if it is a query term

## lookup_needs_distinct#for:field_name in lookup_fields {lead}
Now go through the fields (following all relations) and look for an m2m

## lookup_needs_distinct#for:field_name in lookup_fields/if:hasattr(field, 'get_path_info')/assign:path_info {lead}
This field is a relation, update opts to follow the relation

## lookup_needs_distinct#for:field_name in lookup_fields/if:hasattr(field, 'get_path_info')/if:any(path.m2m for path in path_info)/return {lead}
This field is a m2m relation so we know we need to call distinct

## prepare_lookup_value {doc}

    Returns a lookup value prepared to be used in queryset filtering.
    

## prepare_lookup_value#if:key.endswith('__in') {lead}
if key ends with __in, split parameter into separate values

## prepare_lookup_value#if:key.endswith('__isnull') {lead}
if key ends with __isnull, special case '' and the string literals 'false' and '0'

## quote {doc}

    Ensure that primary key values do not confuse the admin URLs by escaping
    any '/', '_' and ':' and similarly problematic characters.
    Similar to urllib.quote, except that the quoting is slightly different so
    that it doesn't get automatically unquoted by the Web browser.
    

## unquote {doc}

    Undo the effects of quote(). Based heavily on urllib.unquote().
    

## flatten {doc}
Returns a list which is a single level of flattening of the
    original list.

## flatten_fieldsets {doc}
Returns a list of field names from an admin fieldsets structure.

## get_deleted_objects {doc}

    Find all objects related to ``objs`` that should also be deleted. ``objs``
    must be a homogeneous iterable of objects (e.g. a QuerySet).

    Returns a nested list of strings suitable for display in the
    template with the ``unordered_list`` filter.
    

## get_deleted_objects.format_callback#if:has_admin/try/except:NoReverseMatch/return {lead}
Change url doesn't exist -- don't display link to edit

## get_deleted_objects.format_callback#if:has_admin/return {lead}
Display a link to the admin page.

## get_deleted_objects.format_callback#if:has_admin/else/return {lead}
Don't display link to edit, because it either has no
admin or is edited inline.

## NestedObjects.edges {trail}
{from_instance: [to_instances]}

## NestedObjects.nested {doc}

        Return the graph as a nested list.
        

## NestedObjects.can_fast_delete {doc}

        We always want to load the objects into memory so that we can display
        them to the user in confirm page.
        

## model_format_dict {doc}

    Return a `dict` with keys 'verbose_name' and 'verbose_name_plural',
    typically for use with string formatting.

    `obj` may be a `Model` instance, `Model` subclass, or `QuerySet` instance.
    

## model_ngettext {doc}

    Return the appropriate `verbose_name` or `verbose_name_plural` value for
    `obj` depending on the count `n`.

    `obj` may be a `Model` instance, `Model` subclass, or `QuerySet` instance.
    If `obj` is a `QuerySet` instance, `n` is optional and the length of the
    `QuerySet` is used.
    

## lookup_field#try/except:(FieldDoesNotExist, FieldIsAForeignKeyColumnName)/if:callable(name) {lead}
For non-field values, the value is either a method, property or
returned via a callable.

## _get_non_gfk_field {doc}

    For historical reasons, the admin app relies on GenericForeignKeys as being
    "not found" by get_field(). This could likely be cleaned up.

    Reverse relations should also be excluded as these aren't attributes of the
    model (rather something like `foo_set`).
    

## _get_non_gfk_field#assign:field/arg:name {post}
Generic foreign keys OR reverse relations

## _get_non_gfk_field#if:field.is_relation and not field.many_to_many and hasattr(field, 'attname') and field.attname == name {lead}
Avoid coercing <FK>_id fields to FK

## label_for_field {doc}

    Returns a sensible label for a field name. The name can be a callable,
    property (but not created with @property decorator) or the name of an
    object's attribute, as well as a genuine fields. If return_attr is
    True, the resolved attribute (which could be a callable) is also returned.
    This will be None if (and only if) the name refers to a field.
    

## label_for_field#try/try/except:AttributeError/assign:label {lead}
field is likely a ForeignObjectRel

## display_for_field#if:getattr(field, 'flatchoices', None)/elif:isinstance(field, models.BooleanField) or isinstance(field, models.NullBooleanField) {lead}
NullBooleanField needs special-case null-handling, so it comes
before the general null test.

## reverse_field_path {doc}
 Create a reversed field path.

    E.g. Given (Order, "user__groups"),
    return (Group, "user__order").

    Final field must be a related model, not a data field.
    

## reverse_field_path#for:piece in pieces/if:len(reversed_path) == len(pieces) - 1 {lead}
skip trailing data field if extant:

## reverse_field_path#for:piece in pieces/if:len(reversed_path) == len(pieces) - 1 {trail}
final iteration

## reverse_field_path#for:piece in pieces/if:field.is_relation and not (field.auto_created and not field.concrete) {lead}
Field should point to another model

## get_fields_from_path {doc}
 Return list of Fields given path relative to model.

    e.g. (ModelX, "user__groups__name") -> [
        <django.db.models.fields.related.ForeignKey object at 0x...>,
        <django.db.models.fields.related.ManyToManyField object at 0x...>,
        <django.db.models.fields.CharField object at 0x...>,
    ]
    

## construct_change_message {doc}

    Construct a JSON structure describing changes from a changed object.
    Translations are deactivated so that strings are stored untranslated.
    Translation happens later on LogEntry access.
    
