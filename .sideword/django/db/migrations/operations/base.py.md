---
style: plain
---

## Operation {doc}

    Base class for migration operations.

    It's responsible for both mutating the in-memory model state
    (see db/migrations/state.py) to represent what it performs, as well
    as actually performing it against a live database.

    Note that some operations won't modify memory state at all (e.g. data
    copying operations), and some will need their modifications to be
    optionally specified by the user (e.g. custom Python code snippets)

    Due to the way this class deals with deconstruction, it should be
    considered immutable.
    

## Operation.reversible {lead}
If this migration can be run in reverse.
Some operations are impossible to reverse, like deleting data.

## Operation.reduces_to_sql {lead}
Can this migration be represented as SQL? (things like RunPython cannot)

## Operation.atomic {lead}
Should this operation be forced as atomic even on backends with no
DDL transaction support (i.e., does it have no DDL, like RunPython)

## Operation.elidable {lead}
Should this operation be considered safe to elide and optimize across?

## Operation.__new__#assign:self {lead}
We capture the arguments to make returning them trivial

## Operation.deconstruct {doc}

        Returns a 3-tuple of class import path (or just name if it lives
        under django.db.migrations), positional arguments, and keyword
        arguments.
        

## Operation.state_forwards {doc}

        Takes the state from the previous migration, and mutates it
        so that it matches what this migration would perform.
        

## Operation.database_forwards {doc}

        Performs the mutation on the database schema in the normal
        (forwards) direction.
        

## Operation.database_backwards {doc}

        Performs the mutation on the database schema in the reverse
        direction - e.g. if this were CreateModel, it would in fact
        drop the model's table.
        

## Operation.describe {doc}

        Outputs a brief summary of what the action does.
        

## Operation.references_model {doc}

        Returns True if there is a chance this operation references the given
        model name (as a string), with an optional app label for accuracy.

        Used for optimization. If in doubt, return True;
        returning a false positive will merely make the optimizer a little
        less efficient, while returning a false negative may result in an
        unusable optimized migration.
        

## Operation.references_field {doc}

        Returns True if there is a chance this operation references the given
        field name, with an optional app label for accuracy.

        Used for optimization. If in doubt, return True.
        

## Operation.allow_migrate_model {doc}

        Returns if we're allowed to migrate the model.

        This is a thin wrapper around router.allow_migrate_model() that
        preemptively rejects any proxy, swapped out, or unmanaged model.
        

## Operation.reduce {doc}

        Return either a list of operations the actual operation should be
        replaced with or a boolean that indicates whether or not the specified
        operation can be optimized across.
        
