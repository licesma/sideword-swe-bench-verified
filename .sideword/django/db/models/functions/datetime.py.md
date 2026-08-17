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

## ExtractWeekDay {doc}

    Return Sunday=1 through Saturday=7.

    To replicate this in Python: (mydatetime.isoweekday() % 7) + 1
    

## TruncBase.as_sql#assign:inner_sql {lead}
Escape any params because trunc_sql will format the string.

## TruncBase.resolve_expression#assert:isinstance(field, (DateField, TimeField)) {lead}
DateTimeField is a subclass of DateField so this works for both.

## TruncBase.resolve_expression#if:not isinstance(copy.output_field, (DateField, DateTimeField, TimeField)) {lead}
If self.output_field was None, then accessing the field will trigger
the resolver to assign it to self.lhs.output_field.

## TruncBase.resolve_expression#assign:output_field {lead}
Passing dates or times to functions expecting datetimes is most
likely a mistake.

## TruncDate.as_sql#assign:lhs, lhs_params {lead}
Cast to date rather than truncate to date.

## TruncTime.as_sql#assign:lhs, lhs_params {lead}
Cast to date rather than truncate to date.
