---
style: plain
---

## ALL_VAR {lead}
Changelist settings

## ChangeListSearchForm.fields {lead}
Populate "fields" dynamically because SEARCH_VAR is a variable:

## ChangeList.__init__#assign:_search_form {lead}
Get search parameters from the query string.

## ChangeList.get_filters_params {doc}

        Return all params except IGNORED_PARAMS.
        

## ChangeList.get_filters_params#assign:lookup_params {trail}
a dictionary of the query string

## ChangeList.get_filters_params#for:ignored in IGNORED_PARAMS {lead}
Remove all the parameters that are globally and systematically
ignored.

## ChangeList.get_filters#for:list_filter in self.list_filter/if:callable(list_filter)/assign:spec {lead}
This is simply a custom list filter class.

## ChangeList.get_filters#for:list_filter in self.list_filter/if:callable(list_filter)/else/if:isinstance(list_filter, (tuple, list))/assign:field, field_list_filter_class {lead}
This is a custom FieldListFilter class for a given field.

## ChangeList.get_filters#for:list_filter in self.list_filter/if:callable(list_filter)/else/if:isinstance(list_filter, (tuple, list))/else/assign:field, field_list_filter_class {lead}
This is simply a field name, so use the default
FieldListFilter class that has been registered for the
type of the given field.

## ChangeList.get_filters#for:list_filter in self.list_filter/if:callable(list_filter)/else/if:lookup_params_count > len(lookup_params) {lead}
field_list_filter_class removes any lookup_params it
processes. If that happened, check if duplicates should be
removed.

## ChangeList.get_filters#if:self.date_hierarchy/assign:year {lead}
Create bounded lookup parameters so that the query is more
efficient.

## ChangeList.get_filters#if:self.date_hierarchy/if:year is not None/if:day/elif:month/assign:to_date {lead}
In this branch, from_date will always be the first of a
month, so advancing 32 days gives the next month.

## ChangeList.get_filters#try {lead}
At this point, all the parameters used by the various ListFilters
have been removed from lookup_params, which now only contains other
parameters passed via the query string. We now loop through the
remaining parameters both to ensure that all the parameters are valid
fields and to determine if at least one of them spawns duplicates. If
the lookup parameters aren't real fields, then bail out.

## ChangeList.get_results#assign:result_count {lead}
Get the number of objects, with admin filters applied.

## ChangeList.get_results#if:self.model_admin.show_full_result_count {lead}
Get the total number of objects, with no admin filters applied.

## ChangeList.get_results#if:(self.show_all and can_show_all) or not multi_page {lead}
Get the list of objects to display on this page.

## ChangeList.show_admin_actions {lead}
Admin actions are shown if there is at least one entry
or if entries are not counted because show_full_result_count is disabled

## ChangeList.get_ordering_field {doc}

        Return the proper model field name corresponding to the given
        field_name to use for ordering. field_name may either be the name of a
        proper model field or the name of a method (on the admin or model) or a
        callable with the 'admin_order_field' attribute. Return None if no
        proper model field name can be matched.
        

## ChangeList.get_ordering_field#try/except:FieldDoesNotExist/if:callable(field_name) {lead}
See whether field_name is a name of a non-field
that allows sorting.

## ChangeList.get_ordering {doc}

        Return the list of ordering fields for the change list.
        First check the get_ordering() method in model admin, then check
        the object's default ordering. Then, any manually-specified ordering
        from the query string overrides anything. Finally, a deterministic
        order is guaranteed by calling _get_deterministic_ordering() with the
        constructed ordering.
        

## ChangeList.get_ordering#if:ORDER_VAR in params/assign:ordering {lead}
Clear ordering and used params

## ChangeList.get_ordering#if:ORDER_VAR in params/for:p in order_params/try/if:not order_field/continue {trail}
No 'admin_order_field', skip it

## ChangeList.get_ordering#if:ORDER_VAR in params/for:p in order_params/try/if:isinstance(order_field, OrderBy)/elif:hasattr(order_field, 'resolve_expression')/call:ordering.append {lead}
order_field is an expression.

## ChangeList.get_ordering#if:ORDER_VAR in params/for:p in order_params/try/if:isinstance(order_field, OrderBy)/elif:order_field.startswith('-') and pfx == '-' {lead}
reverse order if order_field has already "-" as prefix

## ChangeList.get_ordering#if:ORDER_VAR in params/for:p in order_params/try/except:(IndexError, ValueError)/continue {trail}
Invalid ordering specified, skip it.

## ChangeList.get_ordering#call:ordering.extend {lead}
Add the given query's ordering fields, if any.

## ChangeList._get_deterministic_ordering {doc}

        Ensure a deterministic order across all database backends. Search for a
        single field or unique together set of fields providing a total
        ordering. If these are missing, augment the ordering with a descendant
        primary key.
        

## ChangeList._get_deterministic_ordering#for:part in ordering/assign:field_name {lead}
Search for single field providing a total ordering.

## ChangeList._get_deterministic_ordering#for:part in ordering/if:field_name/try {lead}
Normalize attname references by using get_field().

## ChangeList._get_deterministic_ordering#for:part in ordering/if:field_name/try/except:FieldDoesNotExist/continue {lead}
Could be "?" for random ordering or a related field
lookup. Skip this part of introspection for now.

## ChangeList._get_deterministic_ordering#for:part in ordering/if:field_name/if:field.remote_field and field_name == field.name {lead}
Ordering by a related field name orders by the referenced
model's ordering. Skip this part of introspection for now.

## ChangeList._get_deterministic_ordering#for:part in ordering/else/assign:constraint_field_names {lead}
No single total ordering field, try unique_together and total
unique constraints.

## ChangeList._get_deterministic_ordering#for:part in ordering/else/for:field_names in constraint_field_names/assign:fields {lead}
Normalize attname references by using get_field().

## ChangeList._get_deterministic_ordering#for:part in ordering/else/for:field_names in constraint_field_names/if:any(field.null for field in fields) {lead}
Composite unique constraints containing a nullable column
cannot ensure total ordering.

## ChangeList._get_deterministic_ordering#for:part in ordering/else/for:field_names in constraint_field_names/else/call:ordering.append {lead}
If no set of unique fields is present in the ordering, rely
on the primary key to provide total ordering.

## ChangeList.get_ordering_field_columns {doc}

        Return a dictionary of ordering field column numbers and asc/desc.
        

## ChangeList.get_ordering_field_columns#assign:ordering {lead}
We must cope with more than one column having the same underlying sort
field, so we base things on column numbers.

## ChangeList.get_ordering_field_columns#if:ORDER_VAR not in self.params/for:field in ordering {lead}
for ordering specified on ModelAdmin or model Meta, we don't know
the right column numbers absolutely, because there might be more
than one column associated with that ordering, so we guess.

## ChangeList.get_ordering_field_columns#if:ORDER_VAR not in self.params/else/for:p in self.params[ORDER_VAR].split('.')/try/except:ValueError/continue {trail}
skip it

## ChangeList.get_queryset#assign:( self.filter_specs, self.has_filters, remaining_lookup_params, filters_may_have_duplicates, self.has_active_filters, ) {lead}
First, we collect all the declared list filters.

## ChangeList.get_queryset#assign:qs~1 {lead}
Then, we let every list filter modify the queryset to its liking.

## ChangeList.get_queryset#try/assign:qs {lead}
Finally, we apply the remaining lookup parameters from the query
string (i.e. those that haven't already been processed by the
filters).

## ChangeList.get_queryset#try/except:(SuspiciousOperation, ImproperlyConfigured)/raise {lead}
Allow certain types of errors to be re-raised as-is so that the
caller can treat them in a special way.

## ChangeList.get_queryset#try/except:Exception/raise:IncorrectLookupParameters {lead}
Every other error is caught with a naked except, because we don't
have any other way of validating lookup parameters. They might be
invalid if the keyword arguments are incorrect, or if the values
are not in the correct type, so we might get FieldError,
ValueError, ValidationError, or ?.

## ChangeList.get_queryset#assign:qs, search_may_have_duplicates {lead}
Apply search results

## ChangeList.get_queryset#assign:self.clear_all_filters_qs {lead}
Set query string for clearing all filters.

## ChangeList.get_queryset#if:filters_may_have_duplicates | search_may_have_duplicates {lead}
Remove duplicates from results, if necessary

## ChangeList.get_queryset#assign:ordering {lead}
Set ordering.

## ChangeList.has_related_field_in_list_display#for:field_name in self.list_display/try/else/if:isinstance(field.remote_field, ManyToOneRel)/if:field_name != field.get_attname() {lead}
<FK>_id field names don't require a join.
