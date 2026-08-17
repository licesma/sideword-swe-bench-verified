---
style: plain
---

## SeparateDatabaseAndState {doc}

    Take two lists of operations - ones that will be used for the database,
    and ones that will be used for the state change. This allows operations
    that don't support state change to have it applied, or have operations
    that affect the state or not the database, or so on.
    

## SeparateDatabaseAndState.database_forwards#for:database_operation in self.database_operations {lead}
We calculate state separately in here since our state functions aren't useful

## SeparateDatabaseAndState.database_backwards#assign:to_states {lead}
We calculate state separately in here since our state functions aren't useful

## SeparateDatabaseAndState.database_backwards#for:database_operation in reversed(self.database_operations) {lead}
to_state now has the states of all the database_operations applied
which is the from_state for the backwards migration of the last
operation.

## RunSQL {doc}

    Run some raw SQL. A reverse SQL statement may be provided.

    Also accept a list of operations that represent the state change effected
    by this SQL change, in case it's custom column/table creation/deletion.
    

## RunPython {doc}

    Run Python code in a context suitable for doing versioned ORM operations.
    

## RunPython.__init__#if:not callable(code) {lead}
Forwards code

## RunPython.__init__#if:reverse_code is None {lead}
Reverse code

## RunPython.state_forwards#pass {lead}
RunPython objects have no state effect. To add some, combine this
with SeparateDatabaseAndState.

## RunPython.database_forwards#call:from_state.clear_delayed_apps_cache {lead}
RunPython has access to all models. Ensure that all models are
reloaded in case any are delayed.

## RunPython.database_forwards#if:router.allow_migrate(schema_editor.connection.alias, app_label, **self.hints)/call:self.code {lead}
We now execute the Python code in a context that contains a 'models'
object, representing the versioned models as an app registry.
We could try to override the global cache, but then people will still
use direct imports, so we go with a documentation approach instead.
