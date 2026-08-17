from django.db.models.aggregates import StdDev
from django.db.utils import ProgrammingError
from django.utils.functional import cached_property


class BaseDatabaseFeatures(object):
    gis_enabled = False
    allows_group_by_pk = False
    allows_group_by_selected_pks = False
    empty_fetchmany_value = []
    update_can_self_select = True

    interprets_empty_strings_as_nulls = False

    supports_nullable_unique_constraints = True

    supports_partially_nullable_unique_constraints = True

    can_use_chunked_reads = True
    can_return_id_from_insert = False
    can_return_ids_from_bulk_insert = False
    has_bulk_insert = False
    uses_savepoints = False
    can_release_savepoints = False

    related_fields_match_type = False
    allow_sliced_subqueries = True
    has_select_for_update = False
    has_select_for_update_nowait = False
    has_select_for_update_skip_locked = False

    supports_select_related = True

    test_db_allows_multiple_connections = True

    supports_unspecified_pk = False

    supports_forward_references = True

    truncates_names = False

    has_real_datatype = False
    supports_subqueries_in_group_by = True
    supports_bitwise_or = True

    has_native_uuid_field = False

    has_native_duration_field = False

    supports_temporal_subtraction = False

    driver_supports_timedelta_args = False

    supports_microsecond_precision = True

    supports_regex_backreferencing = True

    supports_date_lookup_using_string = True

    supports_timezones = True

    has_zoneinfo_database = True

    requires_explicit_null_ordering_when_grouping = False

    nulls_order_largest = False

    supports_1000_query_parameters = True

    allows_auto_pk_0 = True

    can_defer_constraint_checks = False

    supports_mixed_date_datetime_comparisons = True

    supports_tablespaces = False

    supports_sequence_reset = True

    can_introspect_max_length = True

    can_introspect_null = True

    can_introspect_default = True

    can_introspect_foreign_keys = True

    can_introspect_autofield = False

    can_introspect_big_integer_field = True

    can_introspect_binary_field = True

    can_introspect_decimal_field = True

    can_introspect_ip_address_field = False

    can_introspect_positive_integer_field = False

    can_introspect_small_integer_field = False

    can_introspect_time_field = True

    supports_index_column_ordering = True

    can_distinct_on_fields = False

    autocommits_when_autocommit_is_off = False

    atomic_transactions = True

    can_rollback_ddl = False

    supports_combined_alters = False

    supports_foreign_keys = True

    supports_column_check_constraints = True

    supports_paramstyle_pyformat = True

    requires_literal_defaults = False

    connection_persists_old_columns = False

    closed_cursor_error_class = ProgrammingError

    has_case_insensitive_like = True

    requires_sqlparse_for_splitting = True

    bare_select_suffix = ''

    implied_column_null = False

    uppercases_column_names = False

    supports_select_for_update_with_limit = True

    greatest_least_ignores_nulls = False

    can_clone_databases = False

    ignores_quoted_identifier_case = False

    for_update_after_from = False

    def __init__(self, connection):
        self.connection = connection

    @cached_property
    def supports_transactions(self):
        with self.connection.cursor() as cursor:
            cursor.execute('CREATE TABLE ROLLBACK_TEST (X INT)')
            self.connection.set_autocommit(False)
            cursor.execute('INSERT INTO ROLLBACK_TEST (X) VALUES (8)')
            self.connection.rollback()
            self.connection.set_autocommit(True)
            cursor.execute('SELECT COUNT(X) FROM ROLLBACK_TEST')
            count, = cursor.fetchone()
            cursor.execute('DROP TABLE ROLLBACK_TEST')
        return count == 0

    @cached_property
    def supports_stddev(self):
        try:
            self.connection.ops.check_expression_support(StdDev(1))
            return True
        except NotImplementedError:
            return False

    def introspected_boolean_field_type(self, field=None, created_separately=False):
        if self.can_introspect_null and field and field.null:
            return 'NullBooleanField'
        return 'BooleanField'
