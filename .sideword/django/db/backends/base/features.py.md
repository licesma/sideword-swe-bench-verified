---
style: plain
---

## BaseDatabaseFeatures.interprets_empty_strings_as_nulls {lead}
Does the backend distinguish between '' and None?

## BaseDatabaseFeatures.supports_nullable_unique_constraints {lead}
Does the backend allow inserting duplicate NULL rows in a nullable
unique field? All core backends implement this correctly, but other
databases such as SQL Server do not.

## BaseDatabaseFeatures.supports_partially_nullable_unique_constraints {lead}
Does the backend allow inserting duplicate rows when a unique_together
constraint exists and some fields are nullable but not all of them?

## BaseDatabaseFeatures.related_fields_match_type {lead}
If True, don't use integer foreign keys referring to, e.g., positive
integer primary keys.

## BaseDatabaseFeatures.test_db_allows_multiple_connections {lead}
Does the default test database allow multiple connections?
Usually an indication that the test database is in-memory

## BaseDatabaseFeatures.supports_unspecified_pk {lead}
Can an object be saved without an explicit primary key?

## BaseDatabaseFeatures.supports_forward_references {lead}
Can a fixture contain forward references? i.e., are
FK constraints checked at the end of transaction, or
at the end of each save operation?

## BaseDatabaseFeatures.truncates_names {lead}
Does the backend truncate names properly when they are too long?

## BaseDatabaseFeatures.has_real_datatype {lead}
Is there a REAL datatype in addition to floats/doubles?

## BaseDatabaseFeatures.has_native_uuid_field {lead}
Is there a true datatype for uuid?

## BaseDatabaseFeatures.has_native_duration_field {lead}
Is there a true datatype for timedeltas?

## BaseDatabaseFeatures.supports_temporal_subtraction {lead}
Does the database driver supports same type temporal data subtraction
by returning the type used to store duration field?

## BaseDatabaseFeatures.driver_supports_timedelta_args {lead}
Does the database driver support timedeltas as arguments?
This is only relevant when there is a native duration field.
Specifically, there is a bug with cx_Oracle:
https://bitbucket.org/anthony_tuininga/cx_oracle/issue/7/

## BaseDatabaseFeatures.supports_microsecond_precision {lead}
Do time/datetime fields have microsecond precision?

## BaseDatabaseFeatures.supports_regex_backreferencing {lead}
Does the __regex lookup support backreferencing and grouping?

## BaseDatabaseFeatures.supports_date_lookup_using_string {lead}
Can date/datetime lookups be performed using a string?

## BaseDatabaseFeatures.supports_timezones {lead}
Can datetimes with timezones be used?

## BaseDatabaseFeatures.has_zoneinfo_database {lead}
Does the database have a copy of the zoneinfo database?

## BaseDatabaseFeatures.requires_explicit_null_ordering_when_grouping {lead}
When performing a GROUP BY, is an ORDER BY NULL required
to remove any ordering?

## BaseDatabaseFeatures.nulls_order_largest {lead}
Does the backend order NULL values as largest or smallest?

## BaseDatabaseFeatures.supports_1000_query_parameters {lead}
Is there a 1000 item limit on query parameters?

## BaseDatabaseFeatures.allows_auto_pk_0 {lead}
Can an object have an autoincrement primary key of 0? MySQL says No.

## BaseDatabaseFeatures.can_defer_constraint_checks {lead}
Do we need to NULL a ForeignKey out, or can the constraint check be
deferred

## BaseDatabaseFeatures.supports_mixed_date_datetime_comparisons {lead}
date_interval_sql can properly handle mixed Date/DateTime fields and timedeltas

## BaseDatabaseFeatures.supports_tablespaces {lead}
Does the backend support tablespaces? Default to False because it isn't
in the SQL standard.

## BaseDatabaseFeatures.supports_sequence_reset {lead}
Does the backend reset sequences between tests?

## BaseDatabaseFeatures.can_introspect_max_length {lead}
Can the backend determine reliably the length of a CharField?

## BaseDatabaseFeatures.can_introspect_null {lead}
Can the backend determine reliably if a field is nullable?
Note that this is separate from interprets_empty_strings_as_nulls,
although the latter feature, when true, interferes with correct
setting (and introspection) of CharFields' nullability.
This is True for all core backends.

## BaseDatabaseFeatures.can_introspect_default {lead}
Can the backend introspect the default value of a column?

## BaseDatabaseFeatures.can_introspect_foreign_keys {lead}
Confirm support for introspected foreign keys
Every database can do this reliably, except MySQL,
which can't do it for MyISAM tables

## BaseDatabaseFeatures.can_introspect_autofield {lead}
Can the backend introspect an AutoField, instead of an IntegerField?

## BaseDatabaseFeatures.can_introspect_big_integer_field {lead}
Can the backend introspect a BigIntegerField, instead of an IntegerField?

## BaseDatabaseFeatures.can_introspect_binary_field {lead}
Can the backend introspect an BinaryField, instead of an TextField?

## BaseDatabaseFeatures.can_introspect_decimal_field {lead}
Can the backend introspect an DecimalField, instead of an FloatField?

## BaseDatabaseFeatures.can_introspect_ip_address_field {lead}
Can the backend introspect an IPAddressField, instead of an CharField?

## BaseDatabaseFeatures.can_introspect_positive_integer_field {lead}
Can the backend introspect a PositiveIntegerField, instead of an IntegerField?

## BaseDatabaseFeatures.can_introspect_small_integer_field {lead}
Can the backend introspect a SmallIntegerField, instead of an IntegerField?

## BaseDatabaseFeatures.can_introspect_time_field {lead}
Can the backend introspect a TimeField, instead of a DateTimeField?

## BaseDatabaseFeatures.supports_index_column_ordering {lead}
Can the backend introspect the column order (ASC/DESC) for indexes?

## BaseDatabaseFeatures.can_distinct_on_fields {lead}
Support for the DISTINCT ON clause

## BaseDatabaseFeatures.autocommits_when_autocommit_is_off {lead}
Does the backend decide to commit before SAVEPOINT statements
when autocommit is disabled? http://bugs.python.org/issue8145#msg109965

## BaseDatabaseFeatures.atomic_transactions {lead}
Does the backend prevent running SQL queries in broken transactions?

## BaseDatabaseFeatures.can_rollback_ddl {lead}
Can we roll back DDL in a transaction?

## BaseDatabaseFeatures.supports_combined_alters {lead}
Can we issue more than one ALTER COLUMN clause in an ALTER TABLE?

## BaseDatabaseFeatures.supports_foreign_keys {lead}
Does it support foreign keys?

## BaseDatabaseFeatures.supports_column_check_constraints {lead}
Does it support CHECK constraints?

## BaseDatabaseFeatures.supports_paramstyle_pyformat {lead}
Does the backend support 'pyformat' style ("... %(name)s ...", {'name': value})
parameter passing? Note this can be provided by the backend even if not
supported by the Python driver

## BaseDatabaseFeatures.requires_literal_defaults {lead}
Does the backend require literal defaults, rather than parameterized ones?

## BaseDatabaseFeatures.connection_persists_old_columns {lead}
Does the backend require a connection reset after each material schema change?

## BaseDatabaseFeatures.closed_cursor_error_class {lead}
What kind of error does the backend throw when accessing closed cursor?

## BaseDatabaseFeatures.has_case_insensitive_like {lead}
Does 'a' LIKE 'A' match?

## BaseDatabaseFeatures.requires_sqlparse_for_splitting {lead}
Does the backend require the sqlparse library for splitting multi-line
statements before executing them?

## BaseDatabaseFeatures.bare_select_suffix {lead}
Suffix for backends that don't support "SELECT xxx;" queries.

## BaseDatabaseFeatures.implied_column_null {lead}
If NULL is implied on columns without needing to be explicitly specified

## BaseDatabaseFeatures.supports_select_for_update_with_limit {lead}
Does the backend support "select for update" queries with limit (and offset)?

## BaseDatabaseFeatures.greatest_least_ignores_nulls {lead}
Does the backend ignore null expressions in GREATEST and LEAST queries unless
every expression is null?

## BaseDatabaseFeatures.can_clone_databases {lead}
Can the backend clone databases for parallel test execution?
Defaults to False to allow third-party backends to opt-in.

## BaseDatabaseFeatures.ignores_quoted_identifier_case {lead}
Does the backend consider quoted identifiers with different casing to
be equal?

## BaseDatabaseFeatures.for_update_after_from {lead}
Place FOR UPDATE right after FROM clause. Used on MSSQL.

## BaseDatabaseFeatures.supports_transactions {doc}
Confirm support for transactions.

## BaseDatabaseFeatures.supports_stddev {doc}
Confirm support for STDDEV and related stats functions.

## BaseDatabaseFeatures.introspected_boolean_field_type {doc}

        What is the type returned when the backend introspects a BooleanField?
        The optional arguments may be used to give further details of the field to be
        introspected; in particular, they are provided by Django's test suite:
        field -- the field definition
        created_separately -- True if the field was added via a SchemaEditor's AddField,
                              False if the field was created with the model

        Note that return value from this function is compared by tests against actual
        introspection results; it should provide expectations, not run an introspection
        itself.
        
