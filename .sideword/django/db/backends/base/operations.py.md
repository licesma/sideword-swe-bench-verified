---
style: plain
---

## BaseDatabaseOperations {doc}

    Encapsulate backend-specific differences, such as the way a backend
    performs ordering or calculates the ID of a recently-inserted row.
    

## BaseDatabaseOperations.integer_field_ranges {lead}
Integer field safe ranges by `internal_type` as documented
in docs/ref/models/fields.txt.

## BaseDatabaseOperations.cast_data_types {lead}
Mapping of Field.get_internal_type() (typically the model field's class
name) to the data type to use for the Cast() function, if different from
DatabaseWrapper.data_types.

## BaseDatabaseOperations.cast_char_field_without_max_length {lead}
CharField data type if the max_length argument isn't provided.

## BaseDatabaseOperations.PRECEDING {lead}
Start and end points for window expressions.

## BaseDatabaseOperations.explain_prefix {lead}
Prefix for EXPLAIN queries, or None EXPLAIN isn't supported.

## BaseDatabaseOperations.autoinc_sql {doc}

        Return any SQL needed to support auto-incrementing primary keys, or
        None if no SQL is necessary.

        This SQL is executed when a table is created.
        

## BaseDatabaseOperations.bulk_batch_size {doc}

        Return the maximum allowed batch size for the backend. The fields
        are the fields going to be inserted in the batch, the objs contains
        all the objects to be inserted.
        

## BaseDatabaseOperations.cache_key_culling_sql {doc}

        Return an SQL query that retrieves the first cache key greater than the
        n smallest.

        This is used by the 'db' cache backend to determine where to start
        culling.
        

## BaseDatabaseOperations.unification_cast_sql {doc}

        Given a field instance, return the SQL that casts the result of a union
        to that type. The resulting string should contain a '%s' placeholder
        for the expression being cast.
        

## BaseDatabaseOperations.date_extract_sql {doc}

        Given a lookup_type of 'year', 'month', or 'day', return the SQL that
        extracts a value from the given date field field_name.
        

## BaseDatabaseOperations.date_trunc_sql {doc}

        Given a lookup_type of 'year', 'month', or 'day', return the SQL that
        truncates the given date or datetime field field_name to a date object
        with only the given specificity.

        If `tzname` is provided, the given value is truncated in a specific
        timezone.
        

## BaseDatabaseOperations.datetime_cast_date_sql {doc}

        Return the SQL to cast a datetime value to date value.
        

## BaseDatabaseOperations.datetime_cast_time_sql {doc}

        Return the SQL to cast a datetime value to time value.
        

## BaseDatabaseOperations.datetime_extract_sql {doc}

        Given a lookup_type of 'year', 'month', 'day', 'hour', 'minute', or
        'second', return the SQL that extracts a value from the given
        datetime field field_name.
        

## BaseDatabaseOperations.datetime_trunc_sql {doc}

        Given a lookup_type of 'year', 'month', 'day', 'hour', 'minute', or
        'second', return the SQL that truncates the given datetime field
        field_name to a datetime object with only the given specificity.
        

## BaseDatabaseOperations.time_trunc_sql {doc}

        Given a lookup_type of 'hour', 'minute' or 'second', return the SQL
        that truncates the given time or datetime field field_name to a time
        object with only the given specificity.

        If `tzname` is provided, the given value is truncated in a specific
        timezone.
        

## BaseDatabaseOperations.time_extract_sql {doc}

        Given a lookup_type of 'hour', 'minute', or 'second', return the SQL
        that extracts a value from the given time field field_name.
        

## BaseDatabaseOperations.deferrable_sql {doc}

        Return the SQL to make a constraint "initially deferred" during a
        CREATE TABLE statement.
        

## BaseDatabaseOperations.distinct_sql {doc}

        Return an SQL DISTINCT clause which removes duplicate rows from the
        result set. If any fields are given, only check the given fields for
        duplicates.
        

## BaseDatabaseOperations.fetch_returned_insert_columns {doc}

        Given a cursor object that has just performed an INSERT...RETURNING
        statement into a table, return the newly created data.
        

## BaseDatabaseOperations.field_cast_sql {doc}

        Given a column type (e.g. 'BLOB', 'VARCHAR') and an internal type
        (e.g. 'GenericIPAddressField'), return the SQL to cast it before using
        it in a WHERE statement. The resulting string should contain a '%s'
        placeholder for the column being searched against.
        

## BaseDatabaseOperations.force_no_ordering {doc}

        Return a list used in the "ORDER BY" clause to force no ordering at
        all. Return an empty list to include nothing in the ordering.
        

## BaseDatabaseOperations.for_update_sql {doc}

        Return the FOR UPDATE SQL clause to lock rows for an update operation.
        

## BaseDatabaseOperations.limit_offset_sql {doc}
Return LIMIT/OFFSET SQL clause.

## BaseDatabaseOperations.last_executed_query {doc}

        Return a string of the query last executed by the given cursor, with
        placeholders replaced with actual values.

        `sql` is the raw query containing placeholders and `params` is the
        sequence of parameters. These are used by default, but this method
        exists for database backends to provide a better implementation
        according to their own quoting schemes.
        

## BaseDatabaseOperations.last_executed_query.to_string {lead}
Convert params to contain string values.

## BaseDatabaseOperations.last_insert_id {doc}

        Given a cursor object that has just performed an INSERT statement into
        a table that has an auto-incrementing ID, return the newly created ID.

        `pk_name` is the name of the primary-key column.
        

## BaseDatabaseOperations.lookup_cast {doc}

        Return the string to use in a query when performing lookups
        ("contains", "like", etc.). It should contain a '%s' placeholder for
        the column being searched against.
        

## BaseDatabaseOperations.max_in_list_size {doc}

        Return the maximum number of items that can be passed in a single 'IN'
        list condition, or None if the backend does not impose a limit.
        

## BaseDatabaseOperations.max_name_length {doc}

        Return the maximum length of table and column names, or None if there
        is no limit.
        

## BaseDatabaseOperations.no_limit_value {doc}

        Return the value to use for the LIMIT when we are wanting "LIMIT
        infinity". Return None if the limit clause can be omitted in this case.
        

## BaseDatabaseOperations.pk_default_value {doc}

        Return the value to use during an INSERT statement to specify that
        the field should use its default value.
        

## BaseDatabaseOperations.prepare_sql_script {doc}

        Take an SQL script that may contain multiple lines and return a list
        of statements to feed to successive cursor.execute() calls.

        Since few databases are able to process raw SQL scripts in a single
        cursor.execute() call and PEP 249 doesn't talk about this use case,
        the default implementation is conservative.
        

## BaseDatabaseOperations.process_clob {doc}

        Return the value of a CLOB column, for backends that return a locator
        object that requires additional processing.
        

## BaseDatabaseOperations.return_insert_columns {doc}

        For backends that support returning columns as part of an insert query,
        return the SQL and params to append to the INSERT query. The returned
        fragment should contain a format string to hold the appropriate column.
        

## BaseDatabaseOperations.compiler {doc}

        Return the SQLCompiler class corresponding to the given name,
        in the namespace corresponding to the `compiler_module` attribute
        on this backend.
        

## BaseDatabaseOperations.quote_name {doc}

        Return a quoted version of the given table, index, or column name. Do
        not quote the given name if it's already been quoted.
        

## BaseDatabaseOperations.regex_lookup {doc}

        Return the string to use in a query when performing regular expression
        lookups (using "regex" or "iregex"). It should contain a '%s'
        placeholder for the column being searched against.

        If the feature is not supported (or part of it is not supported), raise
        NotImplementedError.
        

## BaseDatabaseOperations.savepoint_create_sql {doc}

        Return the SQL for starting a new savepoint. Only required if the
        "uses_savepoints" feature is True. The "sid" parameter is a string
        for the savepoint id.
        

## BaseDatabaseOperations.savepoint_commit_sql {doc}

        Return the SQL for committing the given savepoint.
        

## BaseDatabaseOperations.savepoint_rollback_sql {doc}

        Return the SQL for rolling back the given savepoint.
        

## BaseDatabaseOperations.set_time_zone_sql {doc}

        Return the SQL that will set the connection's time zone.

        Return '' if the backend doesn't support time zones.
        

## BaseDatabaseOperations.sql_flush {doc}

        Return a list of SQL statements required to remove all data from
        the given database tables (without actually removing the tables
        themselves).

        The `style` argument is a Style object as returned by either
        color_style() or no_style() in django.core.management.color.

        If `reset_sequences` is True, the list includes SQL statements required
        to reset the sequences.

        The `allow_cascade` argument determines whether truncation may cascade
        to tables with foreign keys pointing the tables being truncated.
        PostgreSQL requires a cascade even if these tables are empty.
        

## BaseDatabaseOperations.execute_sql_flush {doc}
Execute a list of SQL statements to flush the database.

## BaseDatabaseOperations.sequence_reset_by_name_sql {doc}

        Return a list of the SQL statements required to reset sequences
        passed in `sequences`.

        The `style` argument is a Style object as returned by either
        color_style() or no_style() in django.core.management.color.
        

## BaseDatabaseOperations.sequence_reset_sql {doc}

        Return a list of the SQL statements required to reset sequences for
        the given models.

        The `style` argument is a Style object as returned by either
        color_style() or no_style() in django.core.management.color.
        

## BaseDatabaseOperations.sequence_reset_sql#return {trail}
No sequence reset required by default.

## BaseDatabaseOperations.start_transaction_sql {doc}
Return the SQL statement required to start a transaction.

## BaseDatabaseOperations.end_transaction_sql {doc}
Return the SQL statement required to end a transaction.

## BaseDatabaseOperations.tablespace_sql {doc}

        Return the SQL that will be used in a query to define the tablespace.

        Return '' if the backend doesn't support tablespaces.

        If `inline` is True, append the SQL to a row; otherwise append it to
        the entire CREATE TABLE or CREATE INDEX statement.
        

## BaseDatabaseOperations.prep_for_like_query {doc}
Prepare a value for use in a LIKE query.

## BaseDatabaseOperations.prep_for_iexact_query {lead}
Same as prep_for_like_query(), but called for "iexact" matches, which
need not necessarily be implemented using "LIKE" in the backend.

## BaseDatabaseOperations.validate_autopk_value {doc}

        Certain backends do not accept some values for "serial" fields
        (for example zero in MySQL). Raise a ValueError if the value is
        invalid, otherwise return the validated value.
        

## BaseDatabaseOperations.adapt_unknown_value {doc}

        Transform a value to something compatible with the backend driver.

        This method only depends on the type of the value. It's designed for
        cases where the target type isn't known, such as .raw() SQL queries.
        As a consequence it may not work perfectly in all circumstances.
        

## BaseDatabaseOperations.adapt_unknown_value#if:isinstance(value, datetime.datetime) {trail}
must be before date

## BaseDatabaseOperations.adapt_datefield_value {doc}

        Transform a date value to an object compatible with what is expected
        by the backend driver for date columns.
        

## BaseDatabaseOperations.adapt_datetimefield_value {doc}

        Transform a datetime value to an object compatible with what is expected
        by the backend driver for datetime columns.
        

## BaseDatabaseOperations.adapt_timefield_value {doc}

        Transform a time value to an object compatible with what is expected
        by the backend driver for time columns.
        

## BaseDatabaseOperations.adapt_decimalfield_value {doc}

        Transform a decimal.Decimal value to an object compatible with what is
        expected by the backend driver for decimal (numeric) columns.
        

## BaseDatabaseOperations.adapt_ipaddressfield_value {doc}

        Transform a string representation of an IP address into the expected
        type for the backend driver.
        

## BaseDatabaseOperations.year_lookup_bounds_for_date_field {doc}

        Return a two-elements list with the lower and upper bound to be used
        with a BETWEEN operator to query a DateField value using a year
        lookup.

        `value` is an int, containing the looked-up year.
        If `iso_year` is True, return bounds for ISO-8601 week-numbering years.
        

## BaseDatabaseOperations.year_lookup_bounds_for_datetime_field {doc}

        Return a two-elements list with the lower and upper bound to be used
        with a BETWEEN operator to query a DateTimeField value using a year
        lookup.

        `value` is an int, containing the looked-up year.
        If `iso_year` is True, return bounds for ISO-8601 week-numbering years.
        

## BaseDatabaseOperations.get_db_converters {doc}

        Return a list of functions needed to convert field data.

        Some field types on some backends do not provide data in the correct
        format, this is the hook for converter functions.
        

## BaseDatabaseOperations.check_expression_support {doc}

        Check that the backend supports the provided expression.

        This is used on specific backends to rule out known expressions
        that have problematic or nonexistent implementations. If the
        expression has a known problem, the backend should raise
        NotSupportedError.
        

## BaseDatabaseOperations.conditional_expression_supported_in_where_clause {doc}

        Return True, if the conditional expression is supported in the WHERE
        clause.
        

## BaseDatabaseOperations.combine_expression {doc}

        Combine a list of subexpressions into a single expression, using
        the provided connecting operator. This is required because operators
        can vary between backends (e.g., Oracle with %% and &) and between
        subexpression types (e.g., date expressions).
        

## BaseDatabaseOperations.binary_placeholder_sql {doc}

        Some backends require special syntax to insert binary content (MySQL
        for example uses '_binary %s').
        

## BaseDatabaseOperations.modify_insert_params {doc}

        Allow modification of insert parameters. Needed for Oracle Spatial
        backend due to #10888.
        

## BaseDatabaseOperations.integer_field_range {doc}

        Given an integer field internal type (e.g. 'PositiveIntegerField'),
        return a tuple of the (min_value, max_value) form representing the
        range of the column type bound to the field.
        

## BaseDatabaseOperations.window_frame_rows_start_end {doc}

        Return SQL for start and end points in an OVER clause window frame.
        
