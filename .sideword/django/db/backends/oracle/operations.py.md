---
style: plain
---

## DatabaseOperations.integer_field_ranges {lead}
Oracle uses NUMBER(5), NUMBER(11), and NUMBER(19) for integer fields.
SmallIntegerField uses NUMBER(11) instead of NUMBER(5), which is used by
SmallAutoField, to preserve backward compatibility.

## DatabaseOperations._sequence_reset_sql {lead}
TODO: colorize this SQL code with style.SQL_KEYWORD(), etc.

## DatabaseOperations.cast_char_field_without_max_length {lead}
Oracle doesn't support string without precision; use the max string size.

## DatabaseOperations.date_extract_sql#if:lookup_type == 'week_day'/return {lead}
TO_CHAR(field, 'D') returns an integer from 1-7, where 1=Sunday.

## DatabaseOperations.date_extract_sql#if:lookup_type == 'week_day'/elif:lookup_type == 'week'/return {lead}
IW = ISO week number

## DatabaseOperations.date_extract_sql#if:lookup_type == 'week_day'/else/return {lead}
https://docs.oracle.com/en/database/oracle/oracle-database/18/sqlrf/EXTRACT-datetime.html

## DatabaseOperations.date_trunc_sql#if:lookup_type in ('year', 'month') {lead}
https://docs.oracle.com/en/database/oracle/oracle-database/18/sqlrf/ROUND-and-TRUNC-Date-Functions.html

## DatabaseOperations._tzname_re {lead}
Oracle crashes with "ORA-03113: end-of-file on communication channel"
if the time zone name is passed in parameter. Use interpolation instead.
https://groups.google.com/forum/#!msg/django-developers/zwQju7hbG78/9l934yelwfsJ
This regexp matches all time zone names from the zoneinfo database.

## DatabaseOperations._convert_field_to_tz#if:self.connection.timezone_name != tzname {lead}
Convert from connection timezone to the local time, returning
TIMESTAMP WITH TIME ZONE and cast it back to TIMESTAMP to strip the
TIME ZONE details.

## DatabaseOperations.datetime_cast_time_sql#assign:convert_datetime_sql {lead}
Since `TimeField` values are stored as TIMESTAMP change to the
default date and convert the field to the specified timezone.

## DatabaseOperations.datetime_trunc_sql#if:lookup_type in ('year', 'month') {lead}
https://docs.oracle.com/en/database/oracle/oracle-database/18/sqlrf/ROUND-and-TRUNC-Date-Functions.html

## DatabaseOperations.datetime_trunc_sql#if:lookup_type in ('year', 'month')/else/assign:sql {trail}
Cast to DATE removes sub-second precision.

## DatabaseOperations.time_trunc_sql#assign:field_name {lead}
The implementation is similar to `datetime_trunc_sql` as both
`DateTimeField` and `TimeField` are stored as TIMESTAMP where
the date part of the later is ignored.

## DatabaseOperations.time_trunc_sql#if:lookup_type == 'hour'/elif:lookup_type == 'second'/assign:sql {trail}
Cast to DATE removes sub-second precision.

## DatabaseOperations.get_db_converters#if:expression.output_field.empty_strings_allowed {lead}
Oracle stores empty strings as null. If the field accepts the empty
string, undo this to adhere to the Django convention of using
the empty string instead of null.

## DatabaseOperations.convert_datetimefield_value {lead}
cx_Oracle always returns datetime.datetime objects for
DATE and TIMESTAMP columns, but Django wants to see a
python datetime.date, .time, or .datetime.

## DatabaseOperations.last_executed_query#assign:statement {lead}
https://cx-oracle.readthedocs.io/en/latest/cursor.html#Cursor.statement
The DB API definition does not define this attribute.

## DatabaseOperations.last_executed_query#if:isinstance(params, (tuple, list)) {lead}
Unlike Psycopg's `query` and MySQLdb`'s `_executed`, cx_Oracle's
`statement` doesn't contain the query parameters. Substitute
parameters manually.

## DatabaseOperations.quote_name#if:not name.startswith('"') and not name.endswith('"') {lead}
SQL92 requires delimited (quoted) names to be case-sensitive.  When
not quoted, Oracle has case-insensitive behavior for identifiers, but
always defaults to uppercase.
We simplify things by making Oracle identifiers always uppercase.

## DatabaseOperations.quote_name#assign:name {lead}
Oracle puts the query text into a (query % args) construct, so % signs
in names need to be escaped. The '%%' will be collapsed back to '%' at
that stage so we aren't really making the name longer here.

## DatabaseOperations._foreign_key_constraints#return {lead}
512 is large enough to fit the ~330 tables (as of this writing) in
Django's test suite.

## DatabaseOperations.sql_flush#for:table in tables {lead}
Oracle's TRUNCATE CASCADE only works with ON DELETE CASCADE foreign
keys which Django doesn't define. Emulate the PostgreSQL behavior
which truncates all dependent tables by manually retrieving all
foreign key constraints and resolving dependencies.

## DatabaseOperations.sql_flush#if:reset_sequences/call:sql.extend {lead}
Since we've just deleted all the rows, running our sequence ALTER
code will reset the sequence to 0.

## DatabaseOperations.sequence_reset_sql#for:model in model_list/for:f in model._meta.local_fields/if:isinstance(f, AutoField)/break {lead}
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

## DatabaseOperations._get_no_autofield_sequence_name {doc}

        Manually created sequence name to keep backward compatibility for
        AutoFields that aren't Oracle identity columns.
        

## DatabaseOperations.bulk_insert_sql#for:row in placeholder_rows/for:i, placeholder in enumerate(row)/if:fields[i] {lead}
A model without any fields has fields=[None].

## DatabaseOperations.bulk_insert_sql#for:row in placeholder_rows/for:i, placeholder in enumerate(row)/if:not query {lead}
Add columns aliases to the first select to avoid "ORA-00918:
column ambiguously defined" when two or more columns in the
first select have the same value.

## DatabaseOperations.bulk_insert_sql#return {lead}
Bulk insert to tables with Oracle identity columns causes Oracle to
add sequence.nextval to it. Sequence.nextval cannot be used with the
UNION operator. To prevent incorrect SQL, move UNION to a subquery.

## DatabaseOperations.bulk_batch_size {doc}
Oracle restricts the number of parameters in a query.

## DatabaseOperations.conditional_expression_supported_in_where_clause {doc}

        Oracle supports only EXISTS(...) or filters in the WHERE clause, others
        must be compared with True.
        
