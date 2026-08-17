---
style: plain
---

## DatabaseOperations.integer_field_ranges {lead}
MySQL stores positive fields as UNSIGNED ints.

## DatabaseOperations.date_extract_sql#if:lookup_type == 'week_day' {lead}
https://dev.mysql.com/doc/mysql/en/date-and-time-functions.html

## DatabaseOperations.date_extract_sql#if:lookup_type == 'week_day'/return {lead}
DAYOFWEEK() returns an integer, 1-7, Sunday=1.

## DatabaseOperations.date_extract_sql#if:lookup_type == 'week_day'/elif:lookup_type == 'iso_week_day'/return {lead}
WEEKDAY() returns an integer, 0-6, Monday=0.

## DatabaseOperations.date_extract_sql#if:lookup_type == 'week_day'/elif:lookup_type == 'week'/return {lead}
Override the value of default_week_format for consistency with
other database backends.
Mode 3: Monday, 1-53, with 4 or more days this year.

## DatabaseOperations.date_extract_sql#if:lookup_type == 'week_day'/elif:lookup_type == 'iso_year'/return {lead}
Get the year part from the YEARWEEK function, which returns a
number as year * 100 + week.

## DatabaseOperations.date_extract_sql#if:lookup_type == 'week_day'/else/return {lead}
EXTRACT returns 1-53 based on ISO-8601 for the week number.

## DatabaseOperations.date_trunc_sql#assign:fields {trail}
Use double percents to escape.

## DatabaseOperations.datetime_trunc_sql#assign:format/item:'%%Y-' {trail}
Use double percents to escape.

## DatabaseOperations.time_trunc_sql#assign:fields {trail}
Use double percents to escape.

## DatabaseOperations.fetch_returned_insert_rows {doc}

        Given a cursor object that has just performed an INSERT...RETURNING
        statement into a table, return the tuple of returned data.
        

## DatabaseOperations.force_no_ordering {doc}

        "ORDER BY NULL" prevents MySQL from implicitly ordering by grouped
        columns. If no ordering would otherwise be applied, we don't want any
        implicit sorting going on.
        

## DatabaseOperations.last_executed_query#return {lead}
With MySQLdb, cursor objects have an (undocumented) "_executed"
attribute where the exact query sent to the database is saved.
See MySQLdb/cursors.py in the source distribution.
MySQLdb returns string, PyMySQL bytes.

## DatabaseOperations.no_limit_value#return {lead}
2**64 - 1, as recommended by the MySQL documentation

## DatabaseOperations.quote_name#if:name.startswith("`") and name.endswith("`")/return {trail}
Quoting once is enough.

## DatabaseOperations.return_insert_columns#if:not fields {lead}
MySQL and MariaDB < 10.5.0 don't support an INSERT...RETURNING
statement.

## DatabaseOperations.sql_flush#if:reset_sequences/call:sql.extend {lead}
It's faster to TRUNCATE tables that require a sequence reset
since ALTER TABLE AUTO_INCREMENT is slower than TRUNCATE.

## DatabaseOperations.sql_flush#if:reset_sequences/else/call:sql.extend {lead}
Otherwise issue a simple DELETE since it's faster than TRUNCATE
and preserves sequences.

## DatabaseOperations.validate_autopk_value#if:value == 0 and not self.connection.features.allows_auto_pk_0 {lead}
Zero in AUTO_INCREMENT field does not work without the
NO_AUTO_VALUE_ON_ZERO SQL mode.

## DatabaseOperations.adapt_datetimefield_value#if:hasattr(value, 'resolve_expression') {lead}
Expression values are adapted by the database.

## DatabaseOperations.adapt_datetimefield_value#if:timezone.is_aware(value) {lead}
MySQL doesn't support tz-aware datetimes

## DatabaseOperations.adapt_timefield_value#if:hasattr(value, 'resolve_expression') {lead}
Expression values are adapted by the database.

## DatabaseOperations.adapt_timefield_value#if:timezone.is_aware(value) {lead}
MySQL doesn't support tz-aware times

## DatabaseOperations.combine_expression#if:connector == '^'/elif:connector in ('&', '|', '<<', '#') {lead}
Convert the result to a signed integer since MySQL's binary operators
return an unsigned integer.

## DatabaseOperations.subtract_temporals#if:internal_type == 'TimeField'/if:self.connection.mysql_is_mariadb/return {lead}
MariaDB includes the microsecond component in TIME_TO_SEC as
a decimal. MySQL returns an integer without microseconds.

## DatabaseOperations.explain_query_prefix#if:format and format.upper() == 'TEXT' {lead}
Alias MySQL's TRADITIONAL to TEXT for consistency with other backends.

## DatabaseOperations.explain_query_prefix#if:format and format.upper() == 'TEXT'/elif:not format and 'TREE' in self.connection.features.supported_explain_formats/assign:format {lead}
Use TREE by default (if supported) as it's more informative.

## DatabaseOperations.explain_query_prefix#if:analyze and self.connection.features.supports_explain_analyze/assign:prefix {lead}
MariaDB uses ANALYZE instead of EXPLAIN ANALYZE.

## DatabaseOperations.explain_query_prefix#if:format and not (analyze and not self.connection.mysql_is_mariadb)/assign:prefix {lead}
Only MariaDB supports the analyze option with formats.

## DatabaseOperations.regex_lookup#if:self.connection.mysql_version < (8, 0, 0) or self.connection.mysql_is_mariadb {lead}
REGEXP BINARY doesn't work correctly in MySQL 8+ and REGEXP_LIKE
doesn't exist in MySQL 5.x or in MariaDB.
