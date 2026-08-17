---
style: plain
---

## <module> {doc}

SQLite backend for the sqlite3 module in the standard library.


## decoder {doc}

    Convert bytestrings from Python's sqlite3 interface to a regular string.
    

## none_guard {doc}

    Decorator that returns None if any of the arguments to the decorated
    function are None. Many SQL functions return NULL if any of their arguments
    are NULL. This decorator simplifies the implementation of this for the
    custom functions registered below.
    

## list_aggregate {doc}

    Return an aggregate class that accumulates values in a list and applies
    the provided function to the data.
    

## DatabaseWrapper.data_types {lead}
SQLite doesn't actually support most of these types, but it "does the right
thing" given more verbose field definitions, so leave them as is so that
schema inspection is more useful.

## DatabaseWrapper.operators {lead}
SQLite requires LIKE statements to include an ESCAPE clause if the value
being escaped has a percent or underscore in it.
See https://www.sqlite.org/lang_expr.html for an explanation.

## DatabaseWrapper.pattern_esc {lead}
The patterns below are used to generate SQL pattern lookup clauses when
the right-hand side of the lookup isn't a raw string (it might be an expression
or the result of a bilateral transformation).
In those cases, special characters for LIKE operators (e.g. \, *, _) should be
escaped on database side.

Note: we use str.format() here for readability as '%' is used as a wildcard for
the LIKE operator.

## DatabaseWrapper.client_class {lead}
Classes instantiated in __init__().

## DatabaseWrapper.get_connection_params#if:'check_same_thread' in kwargs and kwargs['check_same_thread'] {lead}
Always allow the underlying SQLite connection to be shareable
between multiple threads. The safe-guarding will be handled at a
higher level by the `BaseDatabaseWrapper.allow_thread_sharing`
property. This is necessary as the shareability is disabled by
default in pysqlite and it cannot be changed once a connection is
opened.

## DatabaseWrapper.get_new_connection#call:conn.create_function {lead}
Don't use the built-in RANDOM() function because it returns a value
in the range [-1 * 2^63, 2^63 - 1] instead of [0, 1).

## DatabaseWrapper.close#if:not self.is_in_memory_db() {lead}
If database is in memory, closing the connection destroys the
database. To prevent accidental data loss, ignore close requests on
an in-memory db.

## DatabaseWrapper._savepoint_allowed#return {lead}
When 'isolation_level' is not None, sqlite3 commits before each
savepoint; it's a bug. When it is None, savepoints don't make sense
because autocommit is enabled. The only exception is inside 'atomic'
blocks. To work around that bug, on SQLite, 'atomic' starts a
transaction explicitly rather than simply disable autocommit.

## DatabaseWrapper._set_autocommit#if:autocommit/else/assign:level {lead}
sqlite3's internal default is ''. It's different from None.
See Modules/_sqlite/connection.c.

## DatabaseWrapper._set_autocommit#with:self.wrap_database_errors {lead}
'isolation_level' is a misleading API.
SQLite always runs at the SERIALIZABLE isolation level.

## DatabaseWrapper.disable_constraint_checking#with:self.cursor()/assign:enabled {lead}
Foreign key constraints cannot be turned off while in a multi-
statement transaction. Fetch the current state of the pragma
to determine if constraints are effectively disabled.

## DatabaseWrapper.check_constraints {doc}

        Check each table name in `table_names` for rows with invalid foreign
        key references. This method is intended to be used in conjunction with
        `disable_constraint_checking()` and `enable_constraint_checking()`, to
        determine if rows with invalid references were entered while constraint
        checks were off.
        

## DatabaseWrapper.check_constraints#if:self.features.supports_pragma_foreign_key_check/with:self.cursor()/for:table_name, rowid, referenced_table_name, foreign_key_index in violations {lead}
See https://www.sqlite.org/pragma.html#pragma_foreign_key_check

## DatabaseWrapper._start_transaction_under_autocommit {doc}

        Start a transaction explicitly in autocommit mode.

        Staying in autocommit mode works around a bug of sqlite3 that breaks
        savepoints when autocommit is disabled.
        

## SQLiteCursorWrapper {doc}

    Django uses "format" style placeholders, but pysqlite2 uses "qmark" style.
    This fixes it -- but note that if you want to use a literal "%s" in a query,
    you'll need to use "%%s".
    

## _sqlite_format_dtdelta {doc}

    LHS and RHS can be either:
    - An integer number of microseconds
    - A string representing a datetime
    - A scalar value, e.g. float
    

## _sqlite_format_dtdelta#if:conn == '+'/assign:out {lead}
typecast_timestamp returns a date or a datetime without timezone.
It will be formatted as "%Y-%m-%d" or "%Y-%m-%d %H:%M:%S[.%f]"
