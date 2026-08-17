---
style: plain
---

## <module> {doc}

SQLite3 backend for django.

Works with either the pysqlite2 module or the sqlite3 module in the
standard library.


## <module>#import:.client {lead}
Some of these import sqlite3, so import them after checking if it's installed.

## adapt_datetime_warn_on_aware_datetime#if:settings.USE_TZ and timezone.is_aware(value) {lead}
Remove this function and rely on the default adapter in Django 2.0.

## adapt_datetime_warn_on_aware_datetime#if:settings.USE_TZ and timezone.is_aware(value)/assign:value {lead}
This doesn't account for the database connection's timezone,
which isn't known. (That's why this adapter is deprecated.)

## decoder {doc}
 The Python sqlite3 interface returns always byte strings.
        This function converts the received value to a regular string before
        passing it to the receiver function.
    

## DatabaseWrapper.data_types {lead}
SQLite doesn't actually support most of these types, but it "does the right
thing" given more verbose field definitions, so leave them as is so that
schema inspection is more useful.

## DatabaseWrapper.operators {lead}
SQLite requires LIKE statements to include an ESCAPE clause if the value
being escaped has a percent or underscore in it.
See http://www.sqlite.org/lang_expr.html for an explanation.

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

## DatabaseWrapper.close#if:not self.is_in_memory_db() {lead}
If database is in memory, closing the connection destroys the
database. To prevent accidental data loss, ignore close requests on
an in-memory db.

## DatabaseWrapper._savepoint_allowed#param:self {post}
Two conditions are required here:
- A sufficiently recent version of SQLite to support savepoints,
- Being in a transaction, which can only happen inside 'atomic'.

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

## DatabaseWrapper.check_constraints {doc}

        Checks each table name in `table_names` for rows with invalid foreign
        key references. This method is intended to be used in conjunction with
        `disable_constraint_checking()` and `enable_constraint_checking()`, to
        determine if rows with invalid references were entered while constraint
        checks were off.

        Raises an IntegrityError on the first invalid foreign key reference
        encountered (if any) and provides detailed information about the
        invalid reference in the error message.

        Backends can override this method if they can more directly apply
        constraint checking (e.g. via "SET CONSTRAINTS ALL IMMEDIATE")
        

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
        - A string representing a timedelta object
        - A string representing a datetime
    

## _sqlite_format_dtdelta#return {lead}
typecast_timestamp returns a date or a datetime without timezone.
It will be formatted as "%Y-%m-%d" or "%Y-%m-%d %H:%M:%S[.%f]"
