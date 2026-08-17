---
style: plain
---

## NDimArray._parse_index#for:i in range(self._rank) {lead}
check if input index can exist in current indexing

## NDimArray._check_symbolic_index#assign:tuple_index {lead}
Check if any index is symbolic:

## NDimArray._handle_ndarray_creation_inputs#if:shape is None and iterable is None/elif:shape is None and isinstance(iterable, NDimArray)~1 {lead}
Construction from another `NDimArray`:

## NDimArray._handle_ndarray_creation_inputs#if:shape is None and iterable is None/elif:shape is None and isinstance(iterable, collections.Iterable) {lead}
Construct N-dim array from an iterable (numpy arrays included):

## NDimArray._handle_ndarray_creation_inputs#if:shape is None and iterable is None/elif:shape is None and isinstance(iterable, MatrixBase) {lead}
Construct N-dim array from a Matrix:

## NDimArray._handle_ndarray_creation_inputs#if:shape is None and iterable is None/elif:shape is None and isinstance(iterable, NDimArray)~2 {lead}
Construct N-dim array from another N-dim array:

## NDimArray._handle_ndarray_creation_inputs#if:shape is None and iterable is None/elif:shape is not None {lead}
Construct NDimArray(iterable, shape)

## NDimArray.__str__.f#return {trail}
+ "\n"*len(shape_left)
