---
style: plain
---

## timezone_constructor {lead}
RemovedInDjango50Warning

## BaseDatabaseWrapper {doc}
Represent a database connection.

## BaseDatabaseWrapper.data_types {lead}
Mapping of Field objects to their column types.

## BaseDatabaseWrapper.data_types_suffix {lead}
Mapping of Field objects to their SQL suffix such as AUTOINCREMENT.

## BaseDatabaseWrapper.data_type_check_constraints {lead}
Mapping of Field objects to their SQL for CHECK constraints.

## BaseDatabaseWrapper.client_class {lead}
Classes instantiated in __init__().

## BaseDatabaseWrapper.connection {lead}
Connection related attributes.
The underlying database connection.

## BaseDatabaseWrapper.settings_dict {lead}
`settings_dict` should be a dictionary containing keys such as
NAME, USER, etc. It's called `settings_dict` instead of `settings`
to disambiguate it from Django settings modules.

## BaseDatabaseWrapper.queries_log {lead}
Query logging in debug mode or when explicitly enabled.

## BaseDatabaseWrapper.autocommit {lead}
Transaction related attributes.
Tracks if the connection is in autocommit mode. Per PEP 249, by
default, it isn't.

## BaseDatabaseWrapper.in_atomic_block {lead}
Tracks if the connection is in a transaction managed by 'atomic'.

## BaseDatabaseWrapper.savepoint_state {lead}
Increment to generate unique savepoint ids.

## BaseDatabaseWrapper.savepoint_ids {lead}
List of savepoints created by 'atomic'.

## BaseDatabaseWrapper.commit_on_exit {lead}
Tracks if the outermost 'atomic' block should commit on exit,
ie. if autocommit was active on entry.

## BaseDatabaseWrapper.needs_rollback {lead}
Tracks if the transaction should be rolled back to the next
available savepoint because of an exception in an inner block.

## BaseDatabaseWrapper.close_at {lead}
Connection termination related attributes.

## BaseDatabaseWrapper._thread_sharing_lock {lead}
Thread-safety related attributes.

## BaseDatabaseWrapper.run_on_commit {lead}
A list of no-argument functions to run when the transaction commits.
Each entry is an (sids, func) tuple, where sids is a set of the
active savepoint IDs when this function was registered.

## BaseDatabaseWrapper.run_commit_hooks_on_set_autocommit_on {lead}
Should we run the on-commit hooks the next time set_autocommit(True)
is called?

## BaseDatabaseWrapper.execute_wrappers {lead}
A stack of wrappers to be invoked around execute()/executemany()
calls. Each entry is a function taking five arguments: execute, sql,
params, many, and context. It's the function's responsibility to
call execute(sql, params, many, context).

## BaseDatabaseWrapper.ensure_timezone {doc}

        Ensure the connection's timezone is set to `self.timezone_name` and
        return whether it changed or not.
        

## BaseDatabaseWrapper.timezone {doc}

        Return a tzinfo of the database connection time zone.

        This is only used when time zone support is enabled. When a datetime is
        read from the database, it is always returned in this time zone.

        When the database backend supports time zones, it doesn't matter which
        time zone Django uses, as long as aware datetimes are used everywhere.
        Other users connecting to the database can choose their own time zone.

        When the database backend doesn't support time zones, the time zone
        Django uses may be constrained by the requirements of other users of
        the database.
        

## BaseDatabaseWrapper.timezone_name {doc}

        Name of the time zone of the database connection.
        

## BaseDatabaseWrapper.get_connection_params {lead}
\##### Backend-specific methods for creating connections and cursors #####

## BaseDatabaseWrapper.get_connection_params {doc}
Return a dict of parameters suitable for get_new_connection.

## BaseDatabaseWrapper.get_new_connection {doc}
Open a connection to the database.

## BaseDatabaseWrapper.init_connection_state {doc}
Initialize the database connection settings.

## BaseDatabaseWrapper.create_cursor {doc}
Create a cursor. Assume that a connection is established.

## BaseDatabaseWrapper.connect#decorator:async_unsafe {lead}
\##### Backend-specific methods for creating connections #####

## BaseDatabaseWrapper.connect {doc}
Connect to the database. Assume that the connection is closed.

## BaseDatabaseWrapper.connect#call:self.check_settings {lead}
Check for invalid configurations.

## BaseDatabaseWrapper.connect#assign:self.in_atomic_block {lead}
In case the previous connection was closed while in an atomic block

## BaseDatabaseWrapper.connect#assign:max_age {lead}
Reset parameters defining when to close the connection

## BaseDatabaseWrapper.connect#assign:conn_params {lead}
Establish the connection

## BaseDatabaseWrapper.ensure_connection {doc}
Guarantee that a connection to the database is established.

## BaseDatabaseWrapper._prepare_cursor {lead}
\##### Backend-specific wrappers for PEP-249 connection methods #####

## BaseDatabaseWrapper._prepare_cursor {doc}

        Validate the connection is usable and perform database cursor wrapping.
        

## BaseDatabaseWrapper.cursor#decorator:async_unsafe {lead}
\##### Generic wrappers for PEP-249 connection methods #####

## BaseDatabaseWrapper.cursor {doc}
Create a cursor, opening a connection if necessary.

## BaseDatabaseWrapper.commit {doc}
Commit a transaction and reset the dirty flag.

## BaseDatabaseWrapper.commit#assign:self.errors_occurred {lead}
A successful commit means that the database connection works.

## BaseDatabaseWrapper.rollback {doc}
Roll back a transaction and reset the dirty flag.

## BaseDatabaseWrapper.rollback#assign:self.errors_occurred {lead}
A successful rollback means that the database connection works.

## BaseDatabaseWrapper.close {doc}
Close the connection to the database.

## BaseDatabaseWrapper.close#if:self.closed_in_transaction or self.connection is None {lead}
Don't call validate_no_atomic_block() to avoid making it difficult
to get rid of a connection in an invalid state. The next connect()
will reset the transaction state anyway.

## BaseDatabaseWrapper._savepoint {lead}
\##### Backend-specific savepoint management methods #####

## BaseDatabaseWrapper._savepoint_allowed#return {lead}
Savepoints cannot be created outside a transaction

## BaseDatabaseWrapper.savepoint#decorator:async_unsafe {lead}
\##### Generic savepoint management methods #####

## BaseDatabaseWrapper.savepoint {doc}

        Create a savepoint inside the current transaction. Return an
        identifier for the savepoint that will be used for the subsequent
        rollback or commit. Do nothing if savepoints are not supported.
        

## BaseDatabaseWrapper.savepoint_rollback {doc}

        Roll back to a savepoint. Do nothing if savepoints are not supported.
        

## BaseDatabaseWrapper.savepoint_rollback#assign:self.run_on_commit {lead}
Remove any callbacks registered while this savepoint was active.

## BaseDatabaseWrapper.savepoint_commit {doc}

        Release a savepoint. Do nothing if savepoints are not supported.
        

## BaseDatabaseWrapper.clean_savepoints {doc}

        Reset the counter used to generate unique savepoint ids in this thread.
        

## BaseDatabaseWrapper._set_autocommit {lead}
\##### Backend-specific transaction management methods #####

## BaseDatabaseWrapper._set_autocommit {doc}

        Backend-specific implementation to enable or disable autocommit.
        

## BaseDatabaseWrapper.get_autocommit {lead}
\##### Generic transaction management methods #####

## BaseDatabaseWrapper.get_autocommit {doc}
Get the autocommit state.

## BaseDatabaseWrapper.set_autocommit {doc}

        Enable or disable autocommit.

        The usual way to start a transaction is to turn autocommit off.
        SQLite does not properly start a transaction when disabling
        autocommit. To avoid this buggy behavior and to actually enter a new
        transaction, an explicit BEGIN is required. Using
        force_begin_transaction_with_broken_autocommit=True will issue an
        explicit BEGIN with SQLite. This option will be ignored for other
        backends.
        

## BaseDatabaseWrapper.get_rollback {doc}
Get the "needs rollback" flag -- for *advanced use* only.

## BaseDatabaseWrapper.set_rollback {doc}

        Set or unset the "needs rollback" flag -- for *advanced use* only.
        

## BaseDatabaseWrapper.validate_no_atomic_block {doc}
Raise an error if an atomic block is active.

## BaseDatabaseWrapper.constraint_checks_disabled#decorator:contextmanager {lead}
\##### Foreign key constraints checks handling #####

## BaseDatabaseWrapper.constraint_checks_disabled {doc}

        Disable foreign key constraint checking.
        

## BaseDatabaseWrapper.disable_constraint_checking {doc}

        Backends can implement as needed to temporarily disable foreign key
        constraint checking. Should return True if the constraints were
        disabled and will need to be reenabled.
        

## BaseDatabaseWrapper.enable_constraint_checking {doc}

        Backends can implement as needed to re-enable foreign key constraint
        checking.
        

## BaseDatabaseWrapper.check_constraints {doc}

        Backends can override this method if they can apply constraint
        checking (e.g. via "SET CONSTRAINTS ALL IMMEDIATE"). Should raise an
        IntegrityError if any invalid foreign key references are encountered.
        

## BaseDatabaseWrapper.is_usable {lead}
\##### Connection termination handling #####

## BaseDatabaseWrapper.is_usable {doc}

        Test if the database connection is usable.

        This method may assume that self.connection is not None.

        Actual implementations should take care not to raise exceptions
        as that may prevent Django from recycling unusable connections.
        

## BaseDatabaseWrapper.close_if_unusable_or_obsolete {doc}

        Close the current connection if unrecoverable errors have occurred
        or if it outlived its maximum age.
        

## BaseDatabaseWrapper.close_if_unusable_or_obsolete#if:self.connection is not None/if:self.get_autocommit() != self.settings_dict['AUTOCOMMIT'] {lead}
If the application didn't restore the original autocommit setting,
don't take chances, drop the connection.

## BaseDatabaseWrapper.close_if_unusable_or_obsolete#if:self.connection is not None/if:self.errors_occurred {lead}
If an exception other than DataError or IntegrityError occurred
since the last commit / rollback, check if the connection works.

## BaseDatabaseWrapper.allow_thread_sharing#decorator:property {lead}
\##### Thread safety handling #####

## BaseDatabaseWrapper.validate_thread_sharing {doc}

        Validate that the connection isn't accessed by another thread than the
        one which originally created it, unless the connection was explicitly
        authorized to be shared between threads (via the `inc_thread_sharing()`
        method). Raise an exception if the validation fails.
        

## BaseDatabaseWrapper.prepare_database {lead}
\##### Miscellaneous #####

## BaseDatabaseWrapper.prepare_database {doc}

        Hook to do any database check or preparation, generally called before
        migrating a project or an app.
        

## BaseDatabaseWrapper.wrap_database_errors {doc}

        Context manager and decorator that re-throws backend-specific database
        exceptions using Django's common wrappers.
        

## BaseDatabaseWrapper.chunked_cursor {doc}

        Return a cursor that tries to avoid caching in the database (if
        supported by the database), otherwise return a regular cursor.
        

## BaseDatabaseWrapper.make_debug_cursor {doc}
Create a cursor that logs all queries in self.queries_log.

## BaseDatabaseWrapper.make_cursor {doc}
Create a cursor without debug logging.

## BaseDatabaseWrapper.temporary_connection {doc}

        Context manager that ensures that a connection is established, and
        if it opened one, closes it to avoid leaving a dangling connection.
        This is useful for operations outside of the request-response cycle.

        Provide a cursor: with self.temporary_connection() as cursor: ...
        

## BaseDatabaseWrapper._nodb_cursor {doc}

        Return a cursor from an alternative connection to be used when there is
        no need to access the main database, specifically for test db
        creation/deletion. This also prevents the production database from
        being exposed to potential child threads while (or after) the test
        database is destroyed. Refs #10868, #17786, #16969.
        

## BaseDatabaseWrapper.schema_editor {doc}

        Return a new instance of this backend's SchemaEditor.
        

## BaseDatabaseWrapper.on_commit#if:self.in_atomic_block/call:self.run_on_commit.append {lead}
Transaction in progress; save for execution on commit.

## BaseDatabaseWrapper.on_commit#if:self.in_atomic_block/else/call:func {lead}
No transaction in progress and in autocommit mode; execute
immediately.

## BaseDatabaseWrapper.execute_wrapper {doc}

        Return a context manager under which the wrapper is applied to suitable
        database query executions.
        

## BaseDatabaseWrapper.copy {doc}

        Return a copy of this connection.

        For tests that require two connections to the same database.
        
