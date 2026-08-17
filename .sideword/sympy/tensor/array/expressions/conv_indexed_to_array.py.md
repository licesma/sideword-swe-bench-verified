---
style: plain
---

## _convert_indexed_to_array#if:isinstance(expr, Sum)/assign:kronecker_indices~1 {lead}
TODO: check that Kronecker delta is only contracted to one other element:

## _convert_indexed_to_array#if:isinstance(expr, Sum)/assign:shape {lead}
Check dimensional consistency:

## _convert_indexed_to_array#if:isinstance(expr, Mul)/assign:kronecker_delta_repl {lead}
Check if there are KroneckerDelta objects:

## _convert_indexed_to_array#if:isinstance(expr, Mul)/for:arg in args/assign:i, j {lead}
Diagonalize two indices:

## _convert_indexed_to_array#if:isinstance(expr, Mul)/assign:newargs {lead}
Remove KroneckerDelta objects, their relations should be handled by
ArrayDiagonal:

## _convert_indexed_to_array#if:isinstance(expr, Add)/assign:index0 {lead}
Check if all indices are compatible. Otherwise expand the dimensions:

## _convert_indexed_to_array#if:isinstance(expr, Add)/for:i, (arg, arg_indices) in enumerate(zip(args, indices))/assign:args[i] {lead}
Perform index permutations:
