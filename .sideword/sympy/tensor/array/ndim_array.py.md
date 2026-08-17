---
style: plain
---

## NDimArray._parse_index#for:i in range(self._rank) {lead}
check if input index can exist in current indexing

## NDimArray._check_symbolic_index#assign:tuple_index {lead}
Check if any index is symbolic:

## NDimArray._handle_ndarray_creation_inputs#if:shape is None/if:iterable is None/elif:isinstance(iterable, SparseNDimArray) {lead}
Construction of a sparse array from a sparse array

## NDimArray._handle_ndarray_creation_inputs#if:shape is None/if:iterable is None/elif:isinstance(iterable, NDimArray) {lead}
Construct N-dim array from another N-dim array:

## NDimArray._handle_ndarray_creation_inputs#if:shape is None/if:iterable is None/elif:isinstance(iterable, Iterable) {lead}
Construct N-dim array from an iterable (numpy arrays included):

## NDimArray._handle_ndarray_creation_inputs#if:shape is None/if:iterable is None/elif:isinstance(iterable, MatrixBase) {lead}
Construct N-dim array from a Matrix:

## NDimArray._eval_derivative#return {lead}
Types are (base: scalar, self: array)

## NDimArray._sympystr.f#return {trail}
+ "\n"*len(shape_left)

## NDimArray._get_slice_data_for_array_assignment#return {lead}
TODO: add checks for dimensions for `value`?
