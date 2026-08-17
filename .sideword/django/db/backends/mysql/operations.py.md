---
style: plain
---

## DatabaseOperations.integer_field_ranges {lead}
MySQL stores positive fields as UNSIGNED ints.

## DatabaseOperations.date_extract_sql#if:lookup_type == 'week_day' {lead}
http://dev.mysql.com/doc/mysql/en/date-and-time-functions.html

## DatabaseOperations.date_extract_sql#if:lookup_type == 'week_day'/return {lead}
DAYOFWEEK() returns an integer, 1-7, Sunday=1.
Note: WEEKDAY() returns 0-6, Monday=0.

## DatabaseOperations.date_trunc_sql#assign:fields {trail}
Use double percents to escape.

## DatabaseOperations.datetime_trunc_sql#assign:format/item:'%%Y-' {trail}
Use double percents to escape.

## DatabaseOperations.time_trunc_sql#assign:fields {trail}
Use double percents to escape.

## DatabaseOperations.force_no_ordering {doc}

        "ORDER BY NULL" prevents MySQL from implicitly ordering by grouped
        columns. If no ordering would otherwise be applied, we don't want any
        implicit sorting going on.
        

## DatabaseOperations.fulltext_search_sql#return {lead}
RemovedInDjango20Warning

## DatabaseOperations.last_executed_query#return {lead}
With MySQLdb, cursor objects have an (undocumented) "_last_executed"
attribute where the exact query sent to the database is saved.
See MySQLdb/cursors.py in the source distribution.

## DatabaseOperations.no_limit_value#return {lead}
2**64 - 1, as recommended by the MySQL documentation

## DatabaseOperations.quote_name#if:name.startswith("`") and name.endswith("`")/return {trail}
Quoting once is enough.

## DatabaseOperations.sql_flush#if:tables {lead}
NB: The generated SQL below is specific to MySQL
'TRUNCATE x;', 'TRUNCATE y;', 'TRUNCATE z;'... style SQL statements
to clear all tables of all data

## DatabaseOperations.validate_autopk_value#if:value == 0 {lead}
MySQLism: zero in AUTO_INCREMENT field does not work. Refs #17653.

## DatabaseOperations.adapt_datetimefield_value#if:hasattr(value, 'resolve_expression') {lead}
Expression values are adapted by the database.

## DatabaseOperations.adapt_datetimefield_value#if:timezone.is_aware(value) {lead}
MySQL doesn't support tz-aware datetimes

## DatabaseOperations.adapt_timefield_value#if:hasattr(value, 'resolve_expression') {lead}
Expression values are adapted by the database.

## DatabaseOperations.adapt_timefield_value#if:timezone.is_aware(value) {lead}
MySQL doesn't support tz-aware times

## DatabaseOperations.combine_expression {doc}

        MySQL requires special cases for ^ operators in query expressions
        
