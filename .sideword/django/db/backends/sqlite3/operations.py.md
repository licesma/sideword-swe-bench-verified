---
style: plain
---

## DatabaseOperations.bulk_batch_size {doc}

        SQLite has a compile-time default (SQLITE_LIMIT_VARIABLE_NUMBER) of
        999 variables per query.

        If there is just single field to insert, then we can hit another
        limit, SQLITE_MAX_COMPOUND_SELECT which defaults to 500.
        

## DatabaseOperations.check_expression_support#if:isinstance(expression, bad_aggregates)/for:expr in expression.get_source_expressions()/try/except:FieldError/pass {lead}
Not every subexpression has an output_field which is fine
to ignore.

## DatabaseOperations.date_extract_sql#return {lead}
sqlite doesn't support extract, so we fake it with the user-defined
function django_date_extract that's registered in connect(). Note that
single quotes are used because this is a string (and could otherwise
cause a collision with a field name).

## DatabaseOperations.format_for_duration_arithmetic {doc}
Do nothing here, we will handle it in the custom function.

## DatabaseOperations.date_trunc_sql#return {lead}
sqlite doesn't support DATE_TRUNC, so we fake it with a user-defined
function django_date_trunc that's registered in connect(). Note that
single quotes are used because this is a string (and could otherwise
cause a collision with a field name).

## DatabaseOperations.time_trunc_sql#return {lead}
sqlite doesn't support DATE_TRUNC, so we fake it with a user-defined
function django_date_trunc that's registered in connect(). Note that
single quotes are used because this is a string (and could otherwise
cause a collision with a field name).

## DatabaseOperations.datetime_extract_sql#return {lead}
Same comment as in date_extract_sql.

## DatabaseOperations.datetime_trunc_sql#return {lead}
Same comment as in date_trunc_sql.

## DatabaseOperations.time_extract_sql#return {lead}
sqlite doesn't support extract, so we fake it with the user-defined
function django_time_extract that's registered in connect(). Note that
single quotes are used because this is a string (and could otherwise
cause a collision with a field name).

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

## DatabaseOperations.sql_flush#assign:sql {lead}
NB: The generated SQL below is specific to SQLite
Note: The DELETE FROM... SQL generated below works for SQLite databases
because constraints don't exist

## DatabaseOperations.sql_flush#return {lead}
Note: No requirement for reset of auto-incremented indices (cf. other
sql_flush() implementations). Just return SQL at this point

## DatabaseOperations.adapt_datetimefield_value#if:hasattr(value, 'resolve_expression') {lead}
Expression values are adapted by the database.

## DatabaseOperations.adapt_datetimefield_value#if:timezone.is_aware(value) {lead}
SQLite doesn't support tz-aware datetimes

## DatabaseOperations.adapt_timefield_value#if:hasattr(value, 'resolve_expression') {lead}
Expression values are adapted by the database.

## DatabaseOperations.adapt_timefield_value#if:timezone.is_aware(value) {lead}
SQLite doesn't support tz-aware datetimes

## DatabaseOperations.combine_expression#if:connector == '^' {lead}
SQLite doesn't have a power function, so we fake it with a
user-defined function django_power that's registered in connect().

## DatabaseOperations.integer_field_range#return {lead}
SQLite doesn't enforce any integer constraints
