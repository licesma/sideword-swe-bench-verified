---
style: plain
---

## TransactionManagementError {doc}

    This exception is thrown when transaction management is used improperly.
    

## get_connection {doc}

    Get a database connection by name, or the default database connection
    if no name is provided. This is a private API.
    

## get_autocommit {doc}

    Get the autocommit status of the connection.
    

## set_autocommit {doc}

    Set the autocommit status of the connection.
    

## commit {doc}

    Commits a transaction.
    

## rollback {doc}

    Rolls back a transaction.
    

## savepoint {doc}

    Creates a savepoint (if supported and required by the backend) inside the
    current transaction. Returns an identifier for the savepoint that will be
    used for the subsequent rollback or commit.
    

## savepoint_rollback {doc}

    Rolls back the most recent savepoint (if one exists). Does nothing if
    savepoints are not supported.
    

## savepoint_commit {doc}

    Commits the most recent savepoint (if one exists). Does nothing if
    savepoints are not supported.
    

## clean_savepoints {doc}

    Resets the counter used to generate unique savepoint ids in this thread.
    

## get_rollback {doc}

    Gets the "needs rollback" flag -- for *advanced use* only.
    

## set_rollback {doc}

    Sets or unsets the "needs rollback" flag -- for *advanced use* only.

    When `rollback` is `True`, it triggers a rollback when exiting the
    innermost enclosing atomic block that has `savepoint=True` (that's the
    default). Use this to force a rollback without raising an exception.

    When `rollback` is `False`, it prevents such a rollback. Use this only
    after rolling back to a known-good state! Otherwise, you break the atomic
    block and data corruption may occur.
    

## on_commit {doc}

    Register `func` to be called when the current transaction is committed.
    If the current transaction is rolled back, `func` will not be called.
    

## Atomic {lead}
\################################
Decorators / context managers #
\################################

## Atomic {doc}

    This class guarantees the atomic execution of a given block.

    An instance can be used either as a decorator or as a context manager.

    When it's used as a decorator, __call__ wraps the execution of the
    decorated function in the instance itself, used as a context manager.

    When it's used as a context manager, __enter__ creates a transaction or a
    savepoint, depending on whether a transaction is already in progress, and
    __exit__ commits the transaction or releases the savepoint on normal exit,
    and rolls back the transaction or to the savepoint on exceptions.

    It's possible to disable the creation of savepoints if the goal is to
    ensure that some code runs within a transaction without creating overhead.

    A stack of savepoints identifiers is maintained as an attribute of the
    connection. None denotes the absence of a savepoint.

    This allows reentrancy even if the same AtomicWrapper is reused. For
    example, it's possible to define `oa = @atomic('other')` and use `@oa` or
    `with oa:` multiple times.

    Since database connections are thread-local, this is thread-safe.

    This is a private API.
    

## Atomic.__enter__#if:not connection.in_atomic_block/assign:connection.commit_on_exit {lead}
Reset state when entering an outermost atomic block.

## Atomic.__enter__#if:not connection.in_atomic_block/if:not connection.get_autocommit()/if:connection.features.autocommits_when_autocommit_is_off {lead}
Some database adapters (namely sqlite3) don't handle
transactions and savepoints properly when autocommit is off.
Turning autocommit back on isn't an option; it would trigger
a premature commit. Give up if that happens.

## Atomic.__enter__#if:not connection.in_atomic_block/if:not connection.get_autocommit()/assign:connection.in_atomic_block {lead}
Pretend we're already in an atomic block to bypass the code
that disables autocommit to enter a transaction, and make a
note to deal with this case in __exit__.

## Atomic.__enter__#if:connection.in_atomic_block/if:self.savepoint and not connection.needs_rollback {lead}
We're already in a transaction; create a savepoint, unless we
were told not to or we're already waiting for a rollback. The
second condition avoids creating useless savepoints and prevents
overwriting needs_rollback until the rollback is performed.

## Atomic.__exit__#if:connection.savepoint_ids/else/assign:connection.in_atomic_block {lead}
Prematurely unset this flag to allow using commit or rollback.

## Atomic.__exit__#try/if:connection.closed_in_transaction/pass {lead}
The database will perform a rollback by itself.
Wait until we exit the outermost block.

## Atomic.__exit__#try/if:connection.closed_in_transaction/elif:exc_type is None and not connection.needs_rollback/if:connection.in_atomic_block/if:sid is not None {lead}
Release savepoint if there is one

## Atomic.__exit__#try/if:connection.closed_in_transaction/elif:exc_type is None and not connection.needs_rollback/if:connection.in_atomic_block/if:sid is not None/try/except:DatabaseError/try/call:connection.savepoint_commit {lead}
The savepoint won't be reused. Release it to
minimize overhead for the database server.

## Atomic.__exit__#try/if:connection.closed_in_transaction/elif:exc_type is None and not connection.needs_rollback/if:connection.in_atomic_block/if:sid is not None/try/except:DatabaseError/try/except:Error/assign:connection.needs_rollback {lead}
If rolling back to a savepoint fails, mark for
rollback at a higher level and avoid shadowing
the original exception.

## Atomic.__exit__#try/if:connection.closed_in_transaction/elif:exc_type is None and not connection.needs_rollback/if:connection.in_atomic_block/else/try {lead}
Commit transaction

## Atomic.__exit__#try/if:connection.closed_in_transaction/elif:exc_type is None and not connection.needs_rollback/if:connection.in_atomic_block/else/try/except:DatabaseError/try/except:Error/call:connection.close {lead}
An error during rollback means that something
went wrong with the connection. Drop it.

## Atomic.__exit__#try/if:connection.closed_in_transaction/else/assign:connection.needs_rollback {lead}
This flag will be set to True again if there isn't a savepoint
allowing to perform the rollback at this level.

## Atomic.__exit__#try/if:connection.closed_in_transaction/else/if:connection.in_atomic_block/if:sid is None {lead}
Roll back to savepoint if there is one, mark for rollback
otherwise.

## Atomic.__exit__#try/if:connection.closed_in_transaction/else/if:connection.in_atomic_block/if:sid is None/else/try/call:connection.savepoint_commit {lead}
The savepoint won't be reused. Release it to
minimize overhead for the database server.

## Atomic.__exit__#try/if:connection.closed_in_transaction/else/if:connection.in_atomic_block/if:sid is None/else/try/except:Error/assign:connection.needs_rollback {lead}
If rolling back to a savepoint fails, mark for
rollback at a higher level and avoid shadowing
the original exception.

## Atomic.__exit__#try/if:connection.closed_in_transaction/else/if:connection.in_atomic_block/else/try {lead}
Roll back transaction

## Atomic.__exit__#try/if:connection.closed_in_transaction/else/if:connection.in_atomic_block/else/try/except:Error/call:connection.close {lead}
An error during rollback means that something
went wrong with the connection. Drop it.

## Atomic.__exit__#try/finally/if:not connection.in_atomic_block {lead}
Outermost block exit when autocommit was enabled.

## Atomic.__exit__#try/finally/if:not connection.in_atomic_block/elif:not connection.savepoint_ids and not connection.commit_on_exit {lead}
Outermost block exit when autocommit was disabled.

## atomic#if:callable(using) {lead}
Bare decorator: @atomic -- although the first argument is called
`using`, it's actually the function being decorated.

## atomic#if:callable(using)/else {lead}
Decorator: @atomic(...) or context manager: with atomic(...): ...
