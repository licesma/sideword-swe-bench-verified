---
style: plain
---

## NDimArray._parse_index#for:i in range(self._rank) {lead}
check if input index can exist in current indexing

## NDimArray._check_symbolic_index#assign:tuple_index {lead}
Check if any index is symbolic:

## NDimArray._handle_ndarray_creation_inputs#if:shape is None and iterable is None/elif:shape is None and isinstance(iterable, NDimArray)~1 {lead}
Construction from another `NDimArray`:

## NDimArray._handle_ndarray_creation_inputs#if:shape is None and iterable is None/elif:shape is None and isinstance(iterable, Iterable) {lead}
Construct N-dim array from an iterable (numpy arrays included):

## NDimArray._handle_ndarray_creation_inputs#if:shape is None and iterable is None/elif:shape is None and isinstance(iterable, MatrixBase) {lead}
Construct N-dim array from a Matrix:

## NDimArray._handle_ndarray_creation_inputs#if:shape is None and iterable is None/elif:shape is None and isinstance(iterable, NDimArray)~2 {lead}
Construct N-dim array from another N-dim array:

## NDimArray._handle_ndarray_creation_inputs#if:shape is None and iterable is None/elif:shape is not None {lead}
Construct NDimArray(iterable, shape)

## NDimArray._visit_eval_derivative_scalar#return {lead}
Types are (base: scalar, self: array)

## NDimArray._visit_eval_derivative_array#import:sympy {lead}
Types are (base: array/matrix, self: array)

## NDimArray.__str__.f#return {trail}
+ "\n"*len(shape_left)

## NDimArray._repr_latex_ {lead}
We don't define _repr_png_ here because it would add a large amount of
data to any notebook containing SymPy expressions, without adding
anything useful to the notebook. It can still enabled manually, e.g.,
for the qtconsole, with init_printing().

## NDimArray._repr_latex_ {doc}

        IPython/Jupyter LaTeX printing

        To change the behavior of this (e.g., pass in some settings to LaTeX),
        use init_printing(). init_printing() will also enable LaTeX printing
        for built in numeric types like ints and container types that contain
        SymPy objects, like lists and dictionaries of expressions.
        

## NDimArray._get_slice_data_for_array_assignment#return {lead}
TODO: add checks for dimensions for `value`?
