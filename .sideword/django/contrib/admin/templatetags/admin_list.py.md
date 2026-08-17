---
style: plain
---

## paginator_number {doc}

    Generates an individual page index link in a paginated list.
    

## pagination {doc}

    Generates the series of links to the pages in a paginated list.
    

## pagination#if:not pagination_required/else/if:paginator.num_pages <= 10 {lead}
If there are 10 or fewer pages, display links to every page.
Otherwise, do some fancy

## pagination#if:not pagination_required/else/if:paginator.num_pages <= 10/else/assign:page_range {lead}
Insert "smart" pagination links, so that there are always ON_ENDS
links at either end of the list of pages, and there are always
ON_EACH_SIDE links at either end of the "current page" link.

## result_headers {doc}

    Generates the list column headers.
    

## result_headers#for:i, field_name in enumerate(cl.list_display)/if:attr/assign:field_name/arg:field_name {post}
Potentially not sortable

## result_headers#for:i, field_name in enumerate(cl.list_display)/if:attr/if:field_name == 'action_checkbox' {lead}
if the field is the action checkbox: no sorting and special class

## result_headers#for:i, field_name in enumerate(cl.list_display)/if:attr/if:not admin_order_field/yield {lead}
Not sortable

## result_headers#for:i, field_name in enumerate(cl.list_display)/assign:th_classes {lead}
OK, it is sortable if we got this far

## result_headers#for:i, field_name in enumerate(cl.list_display)/if:i in ordering_field_columns {lead}
Is it currently being sorted on?

## result_headers#for:i, field_name in enumerate(cl.list_display)/assign:o_list_primary {lead}
build new ordering param

## result_headers#for:i, field_name in enumerate(cl.list_display)/assign:o_list_primary {trail}
URL for making this field the primary sort

## result_headers#for:i, field_name in enumerate(cl.list_display)/assign:o_list_remove {trail}
URL for removing this field from sort

## result_headers#for:i, field_name in enumerate(cl.list_display)/assign:o_list_toggle {trail}
URL for toggling order type for this field

## result_headers#for:i, field_name in enumerate(cl.list_display)/for:j, ot in ordering_field_columns.items()/if:j == i {trail}
Same column

## result_headers#for:i, field_name in enumerate(cl.list_display)/for:j, ot in ordering_field_columns.items()/if:j == i/call:o_list_primary.insert {lead}
We want clicking on this header to bring the ordering to the
front

## result_headers#for:i, field_name in enumerate(cl.list_display)/for:j, ot in ordering_field_columns.items()/if:j == i/call:o_list_toggle.append/arg:param {post}
o_list_remove - omit

## _coerce_field_name {doc}

    Coerce a field_name (which may be a callable) to a string.
    

## items_for_result {doc}

    Generates the actual list of data.
    

## items_for_result#for:field_index, field_name in enumerate(cl.list_display)/if:link_in_col(first, field_name, cl) {lead}
If list_display_links not defined, add the link tag to the first field

## items_for_result#for:field_index, field_name in enumerate(cl.list_display)/if:link_in_col(first, field_name, cl)/try {lead}
Display link to the result's change_view if the url exists, else
display just the result's representation.

## items_for_result#for:field_index, field_name in enumerate(cl.list_display)/if:link_in_col(first, field_name, cl)/try/else/if:cl.to_field {lead}
Convert the pk to something that can be used in Javascript.
Problem cases are long ints (23L) and non-ASCII strings.

## items_for_result#for:field_index, field_name in enumerate(cl.list_display)/if:link_in_col(first, field_name, cl)/else/if:form and field_name in form.fields and not ( field_name == cl.model._meta.pk.name and form[cl.model._meta.pk.name].is_hidden) {lead}
By default the fields come from ModelAdmin.list_editable, but if we pull
the fields out of the form instead of list_editable custom admins
can provide fields on a per request basis

## ResultList.__init__ {lead}
Wrapper class used to return items in a list_editable
changelist, annotated with the form object for error
reporting purposes. Needed to maintain backwards
compatibility with existing admin templates.

## result_list {doc}

    Displays the headers and data list together
    

## date_hierarchy {doc}

    Displays the date hierarchy for date drill-down functionality.
    

## date_hierarchy#if:cl.date_hierarchy/if:not (year_lookup or month_lookup or day_lookup)/assign:date_range {lead}
select appropriate start level

## search_form {doc}

    Displays a search form for searching the list.
    

## admin_actions {doc}

    Track the number of times the action field has been rendered on the page,
    so we know which value to use.
    
