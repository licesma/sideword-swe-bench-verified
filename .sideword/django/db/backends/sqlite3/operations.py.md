---
style: plain
---

## DatabaseOperations.jsonfield_datatype_values {lead}
List of datatypes to that cannot be extracted with JSON_EXTRACT() on
SQLite. Use JSON_TYPE() instead.

## DatabaseOperations.bulk_batch_size {doc}

        SQLite has a compile-time default (SQLITE_LIMIT_VARIABLE_NUMBER) of
        999 variables per query.

        If there's only a single field to insert, the limit is 500
        (SQLITE_MAX_COMPOUND_SELECT).
        

## DatabaseOperations.check_expression_support#if:isinstance(expression, bad_aggregates)/for:expr in expression.get_source_expressions()/try/except:(AttributeError, FieldError)/pass {lead}
Not every subexpression has an output_field which is fine
to ignore.

## DatabaseOperations.date_extract_sql {doc}

        Support EXTRACT with a user-defined function django_date_extract()
        that's registered in connect(). Use single quotes because this is a
        string and could otherwise cause a collision with a field name.
        

## DatabaseOperations.fetch_returned_insert_rows {doc}

        Given a cursor object that has just performed an INSERT...RETURNING
        statement into a table, return the list of returned data.
        

## DatabaseOperations.format_for_duration_arithmetic {doc}
Do nothing since formatting is handled in the custom function.

## DatabaseOperations._quote_params_for_last_executed_query {doc}

        Only for last_executed_query! Don't use this to execute SQL queries!
        

## DatabaseOperations._quote_params_for_last_executed_query#assign:BATCH_SIZE {lead}
This function is limited both by SQLITE_LIMIT_VARIABLE_NUMBER (the
number of parameters, default = 999) and SQLITE_MAX_COLUMN (the
number of return values, default = 2000). Since Python's sqlite3
module doesn't expose the get_limit() C API, assume the default
limits are in effect and split the work in batches if needed.

## DatabaseOperations._quote_params_for_last_executed_query#assign:cursor {lead}
Bypass Django's wrappers and use the underlying sqlite3 connection
to avoid logging this query - it would trigger infinite recursion.

## DatabaseOperations._quote_params_for_last_executed_query#try {lead}
Native sqlite3 cursors cannot be used as context managers.

## DatabaseOperations.last_executed_query#if:params {lead}
Python substitutes parameters in Modules/_sqlite/cursor.c with:
pysqlite_statement_bind_parameters(self->statement, parameters, allow_8bit_chars);
Unfortunately there is no way to reach self->statement from Python,
so we quote and substitute parameters manually.

## DatabaseOperations.last_executed_query#if:params/else {lead}
For consistency with SQLiteCursorWrapper.execute(), just return sql
when there are no parameters. See #13648 and #17158.

## DatabaseOperations.quote_name#if:name.startswith('"') and name.endswith('"')/return {trail}
Quoting once is enough.

## DatabaseOperations._references_graph#return {lead}
512 is large enough to fit the ~330 tables (as of this writing) in
Django's test suite.

## DatabaseOperations.sql_flush#if:tables and allow_cascade/assign:tables {lead}
Simulate TRUNCATE CASCADE by recursively collecting the tables
referencing the tables to be flushed.

## DatabaseOperations.adapt_datetimefield_value#if:hasattr(value, 'resolve_expression') {lead}
Expression values are adapted by the database.

## DatabaseOperations.adapt_datetimefield_value#if:timezone.is_aware(value) {lead}
SQLite doesn't support tz-aware datetimes

## DatabaseOperations.adapt_timefield_value#if:hasattr(value, 'resolve_expression') {lead}
Expression values are adapted by the database.

## DatabaseOperations.adapt_timefield_value#if:timezone.is_aware(value) {lead}
SQLite doesn't support tz-aware datetimes

## DatabaseOperations.get_decimalfield_converter#assign:create_decimal {lead}
SQLite stores only 15 significant digits. Digits coming from
float inaccuracy must be removed.

## DatabaseOperations.combine_expression#if:connector == '^' {lead}
SQLite doesn't have a ^ operator, so use the user-defined POWER
function that's registered in connect().

## DatabaseOperations.integer_field_range#return {lead}
SQLite doesn't enforce any integer constraints

## DatabaseOperations.return_insert_columns#if:not fields {lead}
SQLite < 3.35 doesn't support an INSERT...RETURNING statement.
