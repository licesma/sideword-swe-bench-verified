---
style: plain
---

## <module> {doc}

Helpers to manipulate deferred DDL statements that might need to be adjusted or
discarded within when executing a migration.


## Reference {doc}
Base class that defines the reference interface.

## Reference.references_table {doc}

        Return whether or not this instance references the specified table.
        

## Reference.references_column {doc}

        Return whether or not this instance references the specified column.
        

## Reference.rename_table_references {doc}

        Rename all references to the old_name to the new_table.
        

## Reference.rename_column_references {doc}

        Rename all references to the old_column to the new_column.
        

## Table {doc}
Hold a reference to a table.

## TableColumns {doc}
Base class for references to multiple columns of a table.

## Columns {doc}
Hold a reference to one or many columns.

## IndexName {doc}
Hold a reference to an index name.

## IndexColumns.__str__.col_str#assign:col {lead}
Index.__init__() guarantees that self.opclasses is the same
length as self.columns.

## ForeignKeyName {doc}
Hold a reference to a foreign key name.

## Statement {doc}

    Statement template and formatting parameters container.

    Allows keeping a reference to a statement without interpolating identifiers
    that might have to be adjusted if they're referencing a table or column
    that is removed
    
