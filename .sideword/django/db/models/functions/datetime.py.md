---
style: plain
---

## TimezoneMixin.get_tzname#assign:tzname {lead}
Timezone conversions must happen to the input datetime *before*
applying a function. 2015-12-31 23:00:00 -02:00 is stored in the
database as 2016-01-01 01:00:00 +00:00. Any results should be
based on the input datetime not the stored datetime.

## Extract.as_sql#if:isinstance(lhs_output_field, DateTimeField)/else/assert:False {lead}
resolve_expression has already validated the output_field so this
assert should never be hit.

## Extract.resolve_expression#if:type(field) == DateField and copy.lookup_name in ('hour', 'minute', 'second') {lead}
Passing dates to functions expecting datetimes is most likely a mistake.

## ExtractIsoYear {doc}
Return the ISO-8601 week-numbering year.

## ExtractWeek {doc}

    Return 1-52 or 53, based on ISO-8601, i.e., Monday is the first of the
    week.
    

## ExtractWeekDay {doc}

    Return Sunday=1 through Saturday=7.

    To replicate this in Python: (mydatetime.isoweekday() % 7) + 1
    

## ExtractIsoWeekDay {doc}
Return Monday=1 through Sunday=7, based on ISO-8601.

## Now.as_postgresql#return {lead}
PostgreSQL's CURRENT_TIMESTAMP means "the time at the start of the
transaction". Use STATEMENT_TIMESTAMP to be cross-compatible with
other databases.

## TruncBase.__init__ {lead}
RemovedInDjango50Warning: when the deprecation ends, remove is_dst
argument.

## TruncBase.resolve_expression#if:not isinstance(field, (DateField, TimeField)) {lead}
DateTimeField is a subclass of DateField so this works for both.

## TruncBase.resolve_expression#if:not isinstance(copy.output_field, (DateField, DateTimeField, TimeField)) {lead}
If self.output_field was None, then accessing the field will trigger
the resolver to assign it to self.lhs.output_field.

## TruncBase.resolve_expression#assign:class_output_field {lead}
Passing dates or times to functions expecting datetimes is most
likely a mistake.

## Trunc.__init__ {lead}
RemovedInDjango50Warning: when the deprecation ends, remove is_dst
argument.

## TruncWeek {doc}
Truncate to midnight on the Monday of the week.

## TruncDate.as_sql#assign:lhs, lhs_params {lead}
Cast to date rather than truncate to date.

## TruncTime.as_sql#assign:lhs, lhs_params {lead}
Cast to time rather than truncate to time.
