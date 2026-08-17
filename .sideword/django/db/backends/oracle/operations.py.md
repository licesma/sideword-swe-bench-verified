---
style: plain
---

## DatabaseOperations.integer_field_ranges {lead}
Oracle uses NUMBER(11) and NUMBER(19) for integer fields.

## DatabaseOperations._sequence_reset_sql {lead}
TODO: colorize this SQL code with style.SQL_KEYWORD(), etc.

## DatabaseOperations.autoinc_sql#assign:args {lead}
To simulate auto-incrementing primary keys in Oracle, we have to
create a sequence and a trigger.

## DatabaseOperations.date_extract_sql#if:lookup_type == 'week_day'/return {lead}
TO_CHAR(field, 'D') returns an integer from 1-7, where 1=Sunday.

## DatabaseOperations.date_extract_sql#if:lookup_type == 'week_day'/else/return {lead}
http://docs.oracle.com/cd/B19306_01/server.102/b14200/functions050.htm

## DatabaseOperations.date_interval_sql {doc}

        Implements the interval functionality for expressions
        format for Oracle:
        INTERVAL '3 00:03:20.000000' DAY(1) TO SECOND(6)
        

## DatabaseOperations.date_trunc_sql#if:lookup_type in ('year', 'month') {lead}
http://docs.oracle.com/cd/B19306_01/server.102/b14200/functions230.htm#i1002084

## DatabaseOperations._tzname_re {lead}
Oracle crashes with "ORA-03113: end-of-file on communication channel"
if the time zone name is passed in parameter. Use interpolation instead.
https://groups.google.com/forum/#!msg/django-developers/zwQju7hbG78/9l934yelwfsJ
This regexp matches all time zone names from the zoneinfo database.

## DatabaseOperations._convert_field_to_tz#return {lead}
Convert from UTC to local time, returning TIMESTAMP WITH TIME ZONE
and cast it back to TIMESTAMP to strip the TIME ZONE details.

## DatabaseOperations.datetime_cast_time_sql#assign:field_name {lead}
Since `TimeField` values are stored as TIMESTAMP where only the date
part is ignored, convert the field to the specified timezone.

## DatabaseOperations.datetime_trunc_sql#if:lookup_type in ('year', 'month') {lead}
http://docs.oracle.com/cd/B19306_01/server.102/b14200/functions230.htm#i1002084

## DatabaseOperations.datetime_trunc_sql#if:lookup_type in ('year', 'month')/else/assign:sql {trail}
Cast to DATE removes sub-second precision.

## DatabaseOperations.time_trunc_sql#if:lookup_type == 'hour' {lead}
The implementation is similar to `datetime_trunc_sql` as both
`DateTimeField` and `TimeField` are stored as TIMESTAMP where
the date part of the later is ignored.

## DatabaseOperations.time_trunc_sql#if:lookup_type == 'hour'/elif:lookup_type == 'second'/assign:sql {trail}
Cast to DATE removes sub-second precision.

## DatabaseOperations.convert_datetimefield_value {lead}
cx_Oracle always returns datetime.datetime objects for
DATE and TIMESTAMP columns, but Django wants to see a
python datetime.date, .time, or .datetime.

## DatabaseOperations.convert_empty_values#assign:field {lead}
Oracle stores empty strings as null. We need to undo this in
order to adhere to the Django convention of using the empty
string instead of null, but only if the field accepts the
empty string.

## DatabaseOperations.last_executed_query#assign:statement {lead}
https://cx-oracle.readthedocs.io/en/latest/cursor.html#Cursor.statement
The DB API definition does not define this attribute.

## DatabaseOperations.last_executed_query#return {lead}
Unlike Psycopg's `query` and MySQLdb`'s `_last_executed`, CxOracle's
`statement` doesn't contain the query parameters. refs #20010.

## DatabaseOperations.quote_name#if:not name.startswith('"') and not name.endswith('"') {lead}
SQL92 requires delimited (quoted) names to be case-sensitive.  When
not quoted, Oracle has case-insensitive behavior for identifiers, but
always defaults to uppercase.
We simplify things by making Oracle identifiers always uppercase.

## DatabaseOperations.quote_name#assign:name {lead}
Oracle puts the query text into a (query % args) construct, so % signs
in names need to be escaped. The '%%' will be collapsed back to '%' at
that stage so we aren't really making the name longer here.

## DatabaseOperations.sql_flush#if:tables {lead}
Return a list of 'TRUNCATE x;', 'TRUNCATE y;',
'TRUNCATE z;'... style SQL statements

## DatabaseOperations.sql_flush#if:tables/assign:sql {lead}
Oracle does support TRUNCATE, but it seems to get us into
FK referential trouble, whereas DELETE FROM table works.

## DatabaseOperations.sql_flush#if:tables/call:sql.extend {lead}
Since we've just deleted all the rows, running our sequence
ALTER code will reset the sequence to 0.

## DatabaseOperations.sequence_reset_sql#for:model in model_list/for:f in model._meta.local_fields/if:isinstance(f, models.AutoField)/break {lead}
Only one AutoField is allowed per model, so don't
continue to loop

## DatabaseOperations.adapt_datefield_value {doc}

        Transform a date value to an object compatible with what is expected
        by the backend driver for date columns.
        The default implementation transforms the date to text, but that is not
        necessary for Oracle.
        

## DatabaseOperations.adapt_datetimefield_value {doc}

        Transform a datetime value to an object compatible with what is expected
        by the backend driver for datetime columns.

        If naive datetime is passed assumes that is in UTC. Normally Django
        models.DateTimeField makes sure that if USE_TZ is True passed datetime
        is timezone aware.
        

## DatabaseOperations.adapt_datetimefield_value#if:hasattr(value, 'resolve_expression') {lead}
Expression values are adapted by the database.

## DatabaseOperations.adapt_datetimefield_value#if:timezone.is_aware(value) {lead}
cx_Oracle doesn't support tz-aware datetimes

## DatabaseOperations.adapt_timefield_value#if:hasattr(value, 'resolve_expression') {lead}
Expression values are adapted by the database.

## DatabaseOperations.adapt_timefield_value#if:timezone.is_aware(value) {lead}
Oracle doesn't support tz-aware times

## DatabaseOperations.combine_expression {doc}
Oracle requires special cases for %% and & operators in query expressions
