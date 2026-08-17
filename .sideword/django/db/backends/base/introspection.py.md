---
style: plain
---

## TableInfo {lead}
Structure returned by DatabaseIntrospection.get_table_list()

## FieldInfo {lead}
Structure returned by the DB-API cursor.description interface (PEP 249)

## BaseDatabaseIntrospection {doc}

    This class encapsulates all backend-specific introspection utilities
    

## BaseDatabaseIntrospection.get_field_type {doc}
Hook for a database backend to use the cursor description to
        match a Django field type to a database column.

        For Oracle, the column data_type on its own is insufficient to
        distinguish between a FloatField and IntegerField, for example.

## BaseDatabaseIntrospection.table_name_converter {doc}
Apply a conversion to the name for the purposes of comparison.

        The default table name converter is for case sensitive comparison.
        

## BaseDatabaseIntrospection.column_name_converter {doc}

        Apply a conversion to the column name for the purposes of comparison.

        Uses table_name_converter() by default.
        

## BaseDatabaseIntrospection.table_names {doc}

        Returns a list of names of all tables that exist in the database.
        The returned table list is sorted by Python's default sorting. We
        do NOT use database's ORDER BY here to avoid subtle differences
        in sorting order between databases.
        

## BaseDatabaseIntrospection.get_table_list {doc}

        Returns an unsorted list of TableInfo named tuples of all tables and
        views that exist in the database.
        

## BaseDatabaseIntrospection.django_table_names {doc}

        Returns a list of all table names that have associated Django models and
        are in INSTALLED_APPS.

        If only_existing is True, the resulting list will only include the tables
        that actually exist in the database.
        

## BaseDatabaseIntrospection.installed_models {doc}
Returns a set of all models represented by the provided list of table names.

## BaseDatabaseIntrospection.sequence_list {doc}
Returns a list of information about all DB sequences for all models in all apps.

## BaseDatabaseIntrospection.sequence_list#for:app_config in apps.get_app_configs()/for:model in router.get_migratable_models(app_config, self.connection.alias)/for:f in model._meta.local_fields/if:isinstance(f, models.AutoField)/break {trail}
Only one AutoField is allowed per model, so don't bother continuing.

## BaseDatabaseIntrospection.sequence_list#for:app_config in apps.get_app_configs()/for:model in router.get_migratable_models(app_config, self.connection.alias)/for:f in model._meta.local_many_to_many/if:f.remote_field.through is None {lead}
If this is an m2m using an intermediate table,
we don't need to reset the sequence.

## BaseDatabaseIntrospection.get_key_columns {doc}

        Backends can override this to return a list of (column_name, referenced_table_name,
        referenced_column_name) for all key columns in given table.
        

## BaseDatabaseIntrospection.get_primary_key_column {doc}

        Returns the name of the primary key column for the given table.
        

## BaseDatabaseIntrospection.get_indexes {doc}

        Deprecated in Django 1.11, use get_constraints instead.
        Returns a dictionary of indexed fieldname -> infodict for the given
        table, where each infodict is in the format:
            {'primary_key': boolean representing whether it's the primary key,
             'unique': boolean representing whether it's a unique index}

        Only single-column indexes are introspected.
        

## BaseDatabaseIntrospection.get_constraints {doc}

        Retrieves any constraints or keys (unique, pk, fk, check, index)
        across one or more columns.

        Returns a dict mapping constraint names to their attributes,
        where attributes is a dict with keys:
         * columns: List of columns this covers
         * primary_key: True if primary key, False otherwise
         * unique: True if this is a unique constraint, False otherwise
         * foreign_key: (table, column) of target, or None
         * check: True if check constraint, False otherwise
         * index: True if index, False otherwise.
         * orders: The order (ASC/DESC) defined for the columns of indexes
         * type: The type of the index (btree, hash, etc.)

        Some backends may return special constraint names that don't exist
        if they don't name constraints of a certain type (e.g. SQLite)
        
