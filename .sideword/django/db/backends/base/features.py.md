---
style: plain
---

## BaseDatabaseFeatures.allows_group_by_lob {lead}
Oracle can't group by LOB (large object) data types.

## BaseDatabaseFeatures.interprets_empty_strings_as_nulls {lead}
Does the backend distinguish between '' and None?

## BaseDatabaseFeatures.supports_nullable_unique_constraints {lead}
Does the backend allow inserting duplicate NULL rows in a nullable
unique field? All core backends implement this correctly, but other
databases such as SQL Server do not.

## BaseDatabaseFeatures.supports_partially_nullable_unique_constraints {lead}
Does the backend allow inserting duplicate rows when a unique_together
constraint exists and some fields are nullable but not all of them?

## BaseDatabaseFeatures.supports_deferrable_unique_constraints {lead}
Does the backend support initially deferrable unique constraints?

## BaseDatabaseFeatures.related_fields_match_type {lead}
If True, don't use integer foreign keys referring to, e.g., positive
integer primary keys.

## BaseDatabaseFeatures.select_for_update_of_column {lead}
Does the database's SELECT FOR UPDATE OF syntax require a column rather
than a table?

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

## BaseDatabaseFeatures.ignores_unnecessary_order_by_in_subqueries {lead}
Does the backend ignore unnecessary ORDER BY clauses in subqueries?

## BaseDatabaseFeatures.has_native_uuid_field {lead}
Is there a true datatype for uuid?

## BaseDatabaseFeatures.has_native_duration_field {lead}
Is there a true datatype for timedeltas?

## BaseDatabaseFeatures.supports_temporal_subtraction {lead}
Does the database driver supports same type temporal data subtraction
by returning the type used to store duration field?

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

## BaseDatabaseFeatures.supports_order_by_nulls_modifier {lead}
Does the backend support NULLS FIRST and NULLS LAST in ORDER BY?

## BaseDatabaseFeatures.order_by_nulls_first {lead}
Does the backend orders NULLS FIRST by default?

## BaseDatabaseFeatures.max_query_params {lead}
The database's limit on the number of query parameters.

## BaseDatabaseFeatures.allows_auto_pk_0 {lead}
Can an object have an autoincrement primary key of 0?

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

## BaseDatabaseFeatures.can_introspect_default {lead}
Can the backend introspect the default value of a column?

## BaseDatabaseFeatures.can_introspect_foreign_keys {lead}
Confirm support for introspected foreign keys
Every database can do this reliably, except MySQL,
which can't do it for MyISAM tables

## BaseDatabaseFeatures.introspected_field_types {lead}
Map fields which some backends may not be able to differentiate to the
field it's introspected as.

## BaseDatabaseFeatures.supports_index_column_ordering {lead}
Can the backend introspect the column order (ASC/DESC) for indexes?

## BaseDatabaseFeatures.can_introspect_materialized_views {lead}
Does the backend support introspection of materialized views?

## BaseDatabaseFeatures.can_distinct_on_fields {lead}
Support for the DISTINCT ON clause

## BaseDatabaseFeatures.atomic_transactions {lead}
Does the backend prevent running SQL queries in broken transactions?

## BaseDatabaseFeatures.can_rollback_ddl {lead}
Can we roll back DDL in a transaction?

## BaseDatabaseFeatures.supports_atomic_references_rename {lead}
Does it support operations requiring references rename in a transaction?

## BaseDatabaseFeatures.supports_combined_alters {lead}
Can we issue more than one ALTER COLUMN clause in an ALTER TABLE?

## BaseDatabaseFeatures.supports_foreign_keys {lead}
Does it support foreign keys?

## BaseDatabaseFeatures.can_create_inline_fk {lead}
Can it create foreign key constraints inline when adding columns?

## BaseDatabaseFeatures.indexes_foreign_keys {lead}
Does it automatically index foreign keys?

## BaseDatabaseFeatures.supports_column_check_constraints {lead}
Does it support CHECK constraints?

## BaseDatabaseFeatures.can_introspect_check_constraints {lead}
Does the backend support introspection of CHECK constraints?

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

## BaseDatabaseFeatures.ignores_table_name_case {lead}
Does the backend consider table names with different casing to
be equal?

## BaseDatabaseFeatures.for_update_after_from {lead}
Place FOR UPDATE right after FROM clause. Used on MSSQL.

## BaseDatabaseFeatures.supports_select_union {lead}
Combinatorial flags

## BaseDatabaseFeatures.supports_aggregate_filter_clause {lead}
Does the database support SQL 2003 FILTER (WHERE ...) in aggregate
expressions?

## BaseDatabaseFeatures.supports_index_on_text_field {lead}
Does the backend support indexing a TextField?

## BaseDatabaseFeatures.supports_over_clause {lead}
Does the backend support window expressions (expression OVER (...))?

## BaseDatabaseFeatures.supports_cast_with_precision {lead}
Does the backend support CAST with precision?

## BaseDatabaseFeatures.time_cast_precision {lead}
How many second decimals does the database return when casting a value to
a type with time?

## BaseDatabaseFeatures.create_test_procedure_without_params_sql {lead}
SQL to create a procedure for use by the Django test suite. The
functionality of the procedure isn't important.

## BaseDatabaseFeatures.supports_callproc_kwargs {lead}
Does the backend support keyword parameters for cursor.callproc()?

## BaseDatabaseFeatures.supported_explain_formats {lead}
What formats does the backend EXPLAIN syntax support?

## BaseDatabaseFeatures.validates_explain_options {lead}
Does DatabaseOperations.explain_query_prefix() raise ValueError if
unknown kwargs are passed to QuerySet.explain()?

## BaseDatabaseFeatures.supports_default_in_lead_lag {lead}
Does the backend support the default parameter in lead() and lag()?

## BaseDatabaseFeatures.supports_ignore_conflicts {lead}
Does the backend support ignoring constraint or uniqueness errors during
INSERT?

## BaseDatabaseFeatures.requires_casted_case_in_updates {lead}
Does this backend require casting the results of CASE expressions used
in UPDATE statements to ensure the expression has the correct type?

## BaseDatabaseFeatures.supports_partial_indexes {lead}
Does the backend support partial indexes (CREATE INDEX ... WHERE ...)?

## BaseDatabaseFeatures.supports_covering_indexes {lead}
Does the backend support covering indexes (CREATE INDEX ... INCLUDE ...)?

## BaseDatabaseFeatures.supports_expression_indexes {lead}
Does the backend support indexes on expressions?

## BaseDatabaseFeatures.collate_as_index_expression {lead}
Does the backend treat COLLATE as an indexed expression?

## BaseDatabaseFeatures.allows_multiple_constraints_on_same_fields {lead}
Does the database allow more than one constraint or index on the same
field(s)?

## BaseDatabaseFeatures.supports_boolean_expr_in_select_clause {lead}
Does the backend support boolean expressions in SELECT and GROUP BY
clauses?

## BaseDatabaseFeatures.supports_json_field {lead}
Does the backend support JSONField?

## BaseDatabaseFeatures.can_introspect_json_field {lead}
Can the backend introspect a JSONField?

## BaseDatabaseFeatures.supports_primitives_in_json_field {lead}
Does the backend support primitives in JSONField?

## BaseDatabaseFeatures.has_native_json_field {lead}
Is there a true datatype for JSON?

## BaseDatabaseFeatures.has_json_operators {lead}
Does the backend use PostgreSQL-style JSON operators like '->'?

## BaseDatabaseFeatures.supports_json_field_contains {lead}
Does the backend support __contains and __contained_by lookups for
a JSONField?

## BaseDatabaseFeatures.json_key_contains_list_matching_requires_list {lead}
Does value__d__contains={'f': 'g'} (without a list around the dict) match
{'d': [{'f': 'g'}]}?

## BaseDatabaseFeatures.has_json_object_function {lead}
Does the backend support JSONObject() database function?

## BaseDatabaseFeatures.supports_collation_on_charfield {lead}
Does the backend support column collations?

## BaseDatabaseFeatures.supports_non_deterministic_collations {lead}
Does the backend support non-deterministic collations?

## BaseDatabaseFeatures.test_collations {lead}
Collation names for use by the Django test suite.

## BaseDatabaseFeatures.test_collations#key:ci {trail}
Case-insensitive.

## BaseDatabaseFeatures.test_collations#key:cs {trail}
Case-sensitive.

## BaseDatabaseFeatures.test_collations#key:non_default {trail}
Non-default.

## BaseDatabaseFeatures.test_collations#key:swedish_ci {trail}
Swedish case-insensitive.

## BaseDatabaseFeatures.test_now_utc_template {lead}
SQL template override for tests.aggregation.tests.NowUTC

## BaseDatabaseFeatures.django_test_expected_failures {lead}
A set of dotted paths to tests in Django's test suite that are expected
to fail on this database.

## BaseDatabaseFeatures.django_test_skips {lead}
A map of reasons to sets of dotted paths to tests in Django's test suite
that should be skipped for this database.

## BaseDatabaseFeatures.supports_explaining_query_execution {doc}
Does this backend support explaining query execution?

## BaseDatabaseFeatures.supports_transactions {doc}
Confirm support for transactions.
