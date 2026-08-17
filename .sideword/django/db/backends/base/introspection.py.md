---
style: plain
---

## TableInfo {lead}
Structure returned by DatabaseIntrospection.get_table_list()

## FieldInfo {lead}
Structure returned by the DB-API cursor.description interface (PEP 249)

## BaseDatabaseIntrospection {doc}
Encapsulate backend-specific introspection utilities.

## BaseDatabaseIntrospection.get_field_type {doc}

        Hook for a database backend to use the cursor description to
        match a Django field type to a database column.

        For Oracle, the column data_type on its own is insufficient to
        distinguish between a FloatField and IntegerField, for example.
        

## BaseDatabaseIntrospection.identifier_converter {doc}

        Apply a conversion to the identifier for the purposes of comparison.

        The default identifier converter is for case sensitive comparison.
        

## BaseDatabaseIntrospection.table_names {doc}

        Return a list of names of all tables that exist in the database.
        Sort the returned table list by Python's default sorting. Do NOT use
        the database's ORDER BY here to avoid subtle differences in sorting
        order between databases.
        

## BaseDatabaseIntrospection.get_table_list {doc}

        Return an unsorted list of TableInfo named tuples of all tables and
        views that exist in the database.
        

## BaseDatabaseIntrospection.get_table_description {doc}

        Return a description of the table with the DB-API cursor.description
        interface.
        

## BaseDatabaseIntrospection.django_table_names {doc}

        Return a list of all table names that have associated Django models and
        are in INSTALLED_APPS.

        If only_existing is True, include only the tables in the database.
        

## BaseDatabaseIntrospection.installed_models {doc}

        Return a set of all models represented by the provided list of table
        names.
        

## BaseDatabaseIntrospection.sequence_list {doc}

        Return a list of information about all DB sequences for all models in
        all apps.
        

## BaseDatabaseIntrospection.sequence_list#with:self.connection.cursor()/for:model in self.get_migratable_models()/for:f in model._meta.local_many_to_many/if:f.remote_field.through._meta.auto_created {lead}
If this is an m2m using an intermediate table,
we don't need to reset the sequence.

## BaseDatabaseIntrospection.get_sequences {doc}

        Return a list of introspected sequences for table_name. Each sequence
        is a dict: {'table': <table_name>, 'column': <column_name>}. An optional
        'name' key can be added if the backend supports named sequences.
        

## BaseDatabaseIntrospection.get_relations {doc}

        Return a dictionary of
        {field_name: (field_name_other_table, other_table)} representing all
        relationships to the given table.
        

## BaseDatabaseIntrospection.get_key_columns {doc}

        Backends can override this to return a list of:
            (column_name, referenced_table_name, referenced_column_name)
        for all key columns in given table.
        

## BaseDatabaseIntrospection.get_primary_key_column {doc}

        Return the name of the primary key column for the given table.
        

## BaseDatabaseIntrospection.get_constraints {doc}

        Retrieve any constraints or keys (unique, pk, fk, check, index)
        across one or more columns.

        Return a dict mapping constraint names to their attributes,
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
        
