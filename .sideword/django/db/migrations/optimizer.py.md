---
style: plain
---

## MigrationOptimizer {doc}

    Power the optimization process, where you provide a list of Operations
    and you are returned a list of equal or shorter length - operations
    are merged into one if possible.

    For example, a CreateModel and an AddField can be optimized into a
    new CreateModel, and CreateModel and DeleteModel can be optimized into
    nothing.
    

## MigrationOptimizer.optimize {doc}

        Main optimization entry point. Pass in a list of Operation instances,
        get out a new list of Operation instances.

        Unfortunately, due to the scope of the optimization (two combinable
        operations might be separated by several hundred others), this can't be
        done as a peephole optimization with checks/output implemented on
        the Operations themselves; instead, the optimizer looks at each
        individual operation and scans forwards in the list to see if there
        are any matches, stopping at boundaries - operations which can't
        be optimized over (RunSQL, operations on the same field/model, etc.)

        The inner loop is run until the starting list is the same as the result
        list, and then the result is returned. This means that operation
        optimization must be stable and always return an equal or shorter list.
        

## MigrationOptimizer.optimize#if:app_label is None {lead}
Internal tracking variable for test assertions about # of loops

## MigrationOptimizer.optimize_inner {doc}
Inner optimization loop.

## MigrationOptimizer.optimize_inner#for:i, operation in enumerate(operations)/assign:right {trail}
Should we reduce on the right or on the left.

## MigrationOptimizer.optimize_inner#for:i, operation in enumerate(operations)/for:j, other in enumerate(operations[i + 1:]) {lead}
Compare it to each operation after it

## MigrationOptimizer.optimize_inner#for:i, operation in enumerate(operations)/for:j, other in enumerate(operations[i + 1:])/if:isinstance(result, list)/if:right/elif:all(op.reduce(other, app_label) is True for op in in_between)/call:new_operations.extend~1 {lead}
Perform a left reduction if all of the in-between
operations can optimize through other.

## MigrationOptimizer.optimize_inner#for:i, operation in enumerate(operations)/for:j, other in enumerate(operations[i + 1:])/if:isinstance(result, list)/if:right/else/call:new_operations.append {lead}
Otherwise keep trying.

## MigrationOptimizer.optimize_inner#for:i, operation in enumerate(operations)/for:j, other in enumerate(operations[i + 1:])/if:isinstance(result, list)/elif:not result/assign:right {lead}
Can't perform a right reduction.
