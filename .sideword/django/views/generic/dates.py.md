---
style: plain
---

## YearMixin {doc}

    Mixin for views manipulating year-based data.
    

## YearMixin.get_year_format {doc}

        Get a year format string in strptime syntax to be used to parse the
        year from url variables.
        

## YearMixin.get_year {doc}

        Return the year for which this view should display data.
        

## YearMixin.get_next_year {doc}

        Get the next valid year.
        

## YearMixin.get_previous_year {doc}

        Get the previous valid year.
        

## YearMixin._get_next_year {doc}

        Return the start date of the next interval.

        The interval is defined by start date <= item date < next start date.
        

## YearMixin._get_current_year {doc}

        Return the start date of the current interval.
        

## MonthMixin {doc}

    Mixin for views manipulating month-based data.
    

## MonthMixin.get_month_format {doc}

        Get a month format string in strptime syntax to be used to parse the
        month from url variables.
        

## MonthMixin.get_month {doc}

        Return the month for which this view should display data.
        

## MonthMixin.get_next_month {doc}

        Get the next valid month.
        

## MonthMixin.get_previous_month {doc}

        Get the previous valid month.
        

## MonthMixin._get_next_month {doc}

        Return the start date of the next interval.

        The interval is defined by start date <= item date < next start date.
        

## MonthMixin._get_current_month {doc}

        Return the start date of the previous interval.
        

## DayMixin {doc}

    Mixin for views manipulating day-based data.
    

## DayMixin.get_day_format {doc}

        Get a day format string in strptime syntax to be used to parse the day
        from url variables.
        

## DayMixin.get_day {doc}

        Return the day for which this view should display data.
        

## DayMixin.get_next_day {doc}

        Get the next valid day.
        

## DayMixin.get_previous_day {doc}

        Get the previous valid day.
        

## DayMixin._get_next_day {doc}

        Return the start date of the next interval.

        The interval is defined by start date <= item date < next start date.
        

## DayMixin._get_current_day {doc}

        Return the start date of the current interval.
        

## WeekMixin {doc}

    Mixin for views manipulating week-based data.
    

## WeekMixin.get_week_format {doc}

        Get a week format string in strptime syntax to be used to parse the
        week from url variables.
        

## WeekMixin.get_week {doc}

        Return the week for which this view should display data
        

## WeekMixin.get_next_week {doc}

        Get the next valid week.
        

## WeekMixin.get_previous_week {doc}

        Get the previous valid week.
        

## WeekMixin._get_next_week {doc}

        Return the start date of the next interval.

        The interval is defined by start date <= item date < next start date.
        

## WeekMixin._get_current_week {doc}

        Return the start date of the current interval.
        

## WeekMixin._get_weekday {doc}

        Return the weekday for a given date.

        The first day according to the week format is 0 and the last day is 6.
        

## WeekMixin._get_weekday#if:week_format == '%W' {trail}
week starts on Monday

## WeekMixin._get_weekday#if:week_format == '%W'/elif:week_format == '%U' {trail}
week starts on Sunday

## DateMixin {doc}

    Mixin class for views manipulating date-based data.
    

## DateMixin.get_date_field {doc}

        Get the name of the date field to be used to filter by.
        

## DateMixin.get_allow_future {doc}

        Returns `True` if the view should be allowed to display objects from
        the future.
        

## DateMixin.uses_datetime_field#decorator:cached_property {lead}
Note: the following three methods only work in subclasses that also
inherit SingleObjectMixin or MultipleObjectMixin.

## DateMixin.uses_datetime_field {doc}

        Return `True` if the date field is a `DateTimeField` and `False`
        if it's a `DateField`.
        

## DateMixin._make_date_lookup_arg {doc}

        Convert a date into a datetime when the date field is a DateTimeField.

        When time zone support is enabled, `date` is assumed to be in the
        current time zone, so that displayed items are consistent with the URL.
        

## DateMixin._make_single_date_lookup {doc}

        Get the lookup kwargs for filtering on a single date.

        If the date field is a DateTimeField, we can't just filter on
        date_field=date because that doesn't take the time into account.
        

## DateMixin._make_single_date_lookup#if:self.uses_datetime_field/else/return {lead}
Skip self._make_date_lookup_arg, it's a no-op in this branch.

## BaseDateListView {doc}

    Abstract base class for date-based views displaying a list of objects.
    

## BaseDateListView.get_dated_items {doc}

        Obtain the list of dates and items.
        

## BaseDateListView.get_ordering {doc}

        Returns the field or fields to use for ordering the queryset; uses the
        date field by default.
        

## BaseDateListView.get_dated_queryset {doc}

        Get a queryset properly filtered according to `allow_future` and any
        extra lookup kwargs.
        

## BaseDateListView.get_dated_queryset#if:not allow_empty/assign:is_empty {lead}
When pagination is enabled, it's better to do a cheap query
than to load the unpaginated queryset in memory.

## BaseDateListView.get_date_list_period {doc}

        Get the aggregation period for the list of dates: 'year', 'month', or 'day'.
        

## BaseDateListView.get_date_list {doc}

        Get a date list by calling `queryset.dates/datetimes()`, checking
        along the way for empty lists that aren't allowed.
        

## BaseArchiveIndexView {doc}

    Base class for archives of date-based items.

    Requires a response mixin.
    

## BaseArchiveIndexView.get_dated_items {doc}

        Return (date_list, items, extra_context) for this request.
        

## ArchiveIndexView {doc}

    Top-level archive of date-based items.
    

## BaseYearArchiveView {doc}

    List of objects published in a given year.
    

## BaseYearArchiveView.get_dated_items {doc}

        Return (date_list, items, extra_context) for this request.
        

## BaseYearArchiveView.get_dated_items#if:not self.get_make_object_list()/assign:qs {lead}
We need this to be a queryset since parent classes introspect it
to find information about the model.

## BaseYearArchiveView.get_make_object_list {doc}

        Return `True` if this view should contain the full list of objects in
        the given year.
        

## YearArchiveView {doc}

    List of objects published in a given year.
    

## BaseMonthArchiveView {doc}

    List of objects published in a given month.
    

## BaseMonthArchiveView.get_dated_items {doc}

        Return (date_list, items, extra_context) for this request.
        

## MonthArchiveView {doc}

    List of objects published in a given month.
    

## BaseWeekArchiveView {doc}

    List of objects published in a given week.
    

## BaseWeekArchiveView.get_dated_items {doc}

        Return (date_list, items, extra_context) for this request.
        

## WeekArchiveView {doc}

    List of objects published in a given week.
    

## BaseDayArchiveView {doc}

    List of objects published on a given day.
    

## BaseDayArchiveView.get_dated_items {doc}

        Return (date_list, items, extra_context) for this request.
        

## BaseDayArchiveView._get_dated_items {doc}

        Do the actual heavy lifting of getting the dated items; this accepts a
        date object so that TodayArchiveView can be trivial.
        

## DayArchiveView {doc}

    List of objects published on a given day.
    

## BaseTodayArchiveView {doc}

    List of objects published today.
    

## BaseTodayArchiveView.get_dated_items {doc}

        Return (date_list, items, extra_context) for this request.
        

## TodayArchiveView {doc}

    List of objects published today.
    

## BaseDateDetailView {doc}

    Detail view of a single object on a single date; this differs from the
    standard DetailView by accepting a year/month/day in the URL.
    

## BaseDateDetailView.get_object {doc}

        Get the object this request displays.
        

## BaseDateDetailView.get_object#assign:qs~1 {lead}
Use a custom queryset if provided

## BaseDateDetailView.get_object#assign:lookup_kwargs {lead}
Filter down a queryset from self.queryset using the date from the
URL. This'll get passed as the queryset to DetailView.get_object,
which'll handle the 404

## DateDetailView {doc}

    Detail view of a single object on a single date; this differs from the
    standard DetailView by accepting a year/month/day in the URL.
    

## _date_from_string {doc}

    Helper: get a datetime.date object given a format string and a year,
    month, and day (only year is mandatory). Raise a 404 for an invalid date.
    

## _get_next_prev {doc}

    Helper: Get the next or the previous valid date. The idea is to allow
    links on month/day views to never be 404s by never providing a date
    that'll be invalid for the given view.

    This is a bit complicated since it handles different intervals of time,
    hence the coupling to generic_view.

    However in essence the logic comes down to:

        * If allow_empty and allow_future are both true, this is easy: just
          return the naive result (just the next/previous day/week/month,
          regardless of object existence.)

        * If allow_empty is true, allow_future is false, and the naive result
          isn't in the future, then return it; otherwise return None.

        * If allow_empty is false and allow_future is true, return the next
          date *that contains a valid object*, even if it's in the future. If
          there are no next objects, return None.

        * If allow_empty is false and allow_future is false, return the next
          date that contains a valid object. If that date is in the future, or
          if there are no next objects, return None.
    

## _get_next_prev#assign:start, end {lead}
Bounds of the current interval

## _get_next_prev#if:allow_empty {lead}
If allow_empty is True, the naive result will be valid

## _get_next_prev#if:allow_empty/else {lead}
Otherwise, we'll need to go to the database to look for an object
whose date_field is at least (greater than/less than) the given
naive result

## _get_next_prev#if:allow_empty/else/if:is_previous {lead}
Construct a lookup and an ordering depending on whether we're doing
a previous date or a next date lookup.

## _get_next_prev#if:allow_empty/else/if:not allow_future {lead}
Filter out objects in the future if appropriate.

## _get_next_prev#if:allow_empty/else/if:not allow_future/if:generic_view.uses_datetime_field {lead}
Fortunately, to match the implementation of allow_future,
we need __lte, which doesn't conflict with __lt above.

## _get_next_prev#if:allow_empty/else/try {lead}
Snag the first object from the queryset; if it doesn't exist that
means there's no next/previous link available.

## _get_next_prev#if:allow_empty/else/if:generic_view.uses_datetime_field {lead}
Convert datetimes to dates in the current time zone.

## _get_next_prev#if:allow_empty/else/return {lead}
Return the first day of the period.

## timezone_today {doc}

    Return the current date in the current time zone.
    
