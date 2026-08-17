---
style: plain
---

## <module> {doc}

This encapsulates the logic for displaying filters in the Django admin.
Filters are specified in models with the "list_filter" option.

Each filter subclass knows how to display a filter for a field that passes a
certain test -- e.g. being a DateField or ForeignKey.


## ListFilter.title {trail}
Human-readable title to appear in the right sidebar.

## ListFilter.used_parameters {lead}
This dictionary will eventually contain the request's query string
parameters actually used by this filter.

## ListFilter.has_output {doc}

        Return True if some choices would be output for this filter.
        

## ListFilter.choices {doc}

        Return choices ready to be output in the template.

        `changelist` is the ChangeList to be displayed.
        

## ListFilter.queryset {doc}

        Return the filtered queryset.
        

## ListFilter.expected_parameters {doc}

        Return the list of parameter names that are expected from the
        request's query string and that will be used by this filter.
        

## SimpleListFilter.parameter_name {lead}
The parameter that should be used in the query string for that filter.

## SimpleListFilter.value {doc}

        Return the value (in string format) provided in the request's
        query string for this filter, if any, or None if the value wasn't
        provided.
        

## SimpleListFilter.lookups {doc}

        Must be overridden to return a list of tuples (value, verbose value)
        

## FieldListFilter.queryset#try/except:(ValueError, ValidationError)/raise:IncorrectLookupParameters {lead}
Fields may raise a ValueError or ValidationError when converting
the parameters to the correct type.

## FieldListFilter.register#if:take_priority/call:cls._field_list_filters.insert {lead}
This is to allow overriding the default filters for certain types
of fields with some custom filters. The first found in the list
is used in priority.

## RelatedFieldListFilter.include_empty_choice {doc}

        Return True if a "(None)" choice should be included, which filters
        out everything except empty relationships.
        

## RelatedFieldListFilter.field_admin_ordering {doc}

        Return the model admin's ordering for related field, if provided.
        

## DateFieldListFilter.__init__#if:timezone.is_aware(now) {lead}
When time zone support is enabled, convert "now" to the user's time
zone so Django's definition of "Today" matches what the user expects.

## DateFieldListFilter.__init__#if:isinstance(field, models.DateTimeField)/else {trail}
field is a models.DateField

## AllValuesFieldListFilter {lead}
This should be registered last, because it's a last resort. For example,
if a field is eligible to use the BooleanFieldListFilter, that'd be much
more appropriate, and the AllValuesFieldListFilter won't get used for it.

## AllValuesFieldListFilter.__init__#if:model == parent_model {lead}
Obey parent ModelAdmin queryset when deciding which options to show
