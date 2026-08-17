---
style: plain
---

## _CodegenArrayAbstract.subrank {doc}

        The sum of ``subranks``.
        

## CodegenArrayContraction {doc}

    This class is meant to represent contractions of arrays in a form easily
    processable by the code printers.
    

## CodegenArrayContraction._validate#for:i in contraction_indices {lead}
Check that no contraction happens when the shape is mismatched:

## CodegenArrayContraction.split_multiple_contractions {doc}

        Recognize multiple contractions and attempt at rewriting them as paired-contractions.
        

## CodegenArrayContraction.split_multiple_contractions#assign:subranks {lead}
TODO: unify API, best location in CodegenArrayTensorProduct

## CodegenArrayContraction.split_multiple_contractions#assign:mapping {lead}
TODO: unify API

## CodegenArrayContraction.split_multiple_contractions#for:indl, links in enumerate(contraction_indices)/assign:current_dimension {lead~1}
Check multiple contractions:

Examples:

* `A_ij b_j0 C_jk` ===> `A*DiagMatrix(b)*C`

Care for:
- matrix being diagonalized (i.e. `A_ii`)
- vectors being diagonalized (i.e. `a_i0`)

## CodegenArrayContraction.split_multiple_contractions#for:indl, links in enumerate(contraction_indices)/assign:current_dimension {lead~2}
Also consider the case of diagonal matrices being contracted:

## CodegenArrayContraction.split_multiple_contractions#for:indl, links in enumerate(contraction_indices)/if:len(arg_indices) != len(set(arg_indices))/raise:NotImplementedError {lead}
Maybe trace should be supported?

## CodegenArrayContraction._get_index_shifts#assign:total_rank {lead}
TODO: add API for total rank and cumulative rank:

## CodegenArrayContraction._handle_nested_diagonal#assign:down_contraction_indices~2 {lead}
Flatten diagonally contracted indices:

## CodegenArrayContraction._contraction_tuples_to_contraction_indices#assign:ranks {lead}
TODO: check that `expr` has `.subranks`:

## CodegenArrayTensorProduct {doc}

    Class to represent the tensor product of array-like objects.
    

## CodegenArrayTensorProduct.__new__#assign:permutation_cycles {lead}
Check if there are nested permutation and lift them up:

## CodegenArrayTensorProduct.__new__#if:any(isinstance(arg, (ZeroArray, ZeroMatrix)) for arg in args) {lead}
If any object is a ZeroArray, return a ZeroArray:

## CodegenArrayTensorProduct.__new__#assign:contractions {lead}
If there are contraction objects inside, transform the whole
expression into `CodegenArrayContraction`:

## CodegenArrayTensorProduct.__new__#assign:obj {lead}
newargs = [i for i in args if hasattr(i, "shape")]
coeff = reduce(lambda x, y: x*y, [i for i in args if not hasattr(i, "shape")], S.One)
newargs[0] *= coeff

## CodegenArrayElementwiseAdd {doc}

    Class for elementwise array additions.
    

## CodegenArrayElementwiseAdd.__new__#assign:args~2 {lead}
Flatten:

## CodegenArrayPermuteDims._sort_components#assign:perm_image_form {lead}
Get the permutation in its image-form:

## CodegenArrayPermuteDims._sort_components#assign:cumul {lead}
Starting index global position for every arg:

## CodegenArrayPermuteDims._sort_components#assign:perm_image_form_in_components {lead}
Split `perm_image_form` into a list of list corresponding to the indices
of every argument:

## CodegenArrayPermuteDims._sort_components#assign:ps {lead}
Create an index, target-position-key array:

## CodegenArrayPermuteDims._sort_components#call:ps.sort {lead}
Sort the array according to the target-position-key:
In this way, we define a canonical way to sort the arguments according
to the permutation.

## CodegenArrayPermuteDims._sort_components#assign:perm_args_image_form {lead}
Read the inverse-permutation (i.e. image-form) of the args:

## CodegenArrayPermuteDims._sort_components#assign:args_sorted {lead}
Apply the args-permutation to the `args`:

## CodegenArrayPermuteDims._sort_components#assign:perm_image_form_sorted_args {lead}
Apply the args-permutation to the array-form of the permutation of the axes (of `expr`):

## CodegenArrayPermuteDims._handle_nested_contraction#assign:permutation_array_blocks_up {lead}
Spread the permutation in its array form across the args in the corresponding
tensor-product arguments with free indices:

## CodegenArrayPermuteDims._handle_nested_contraction#assign:index_blocks {lead}
Get the map of axis repositioning for every argument of tensor-product:

## CodegenArrayPermuteDims._handle_nested_contraction#assign:sorting_keys {lead}
Sorting key is a list of tuple, first element is the index of `args`, second element of
the tuple is the sorting key to sort `args` of the tensor product:

## CodegenArrayPermuteDims._handle_nested_contraction#assign:new_perm_image_form {lead}
Now we can get the permutation acting on the args in its image-form:

## CodegenArrayPermuteDims._handle_nested_contraction#assign:new_index_blocks {lead}
Apply the args-level permutation to various elements:

## CodegenArrayPermuteDims._check_permutation_mapping#assign:args_positions {lead}
TODO: swap args positions in order to simplify the expression:
TODO: this should be in a function

## CodegenArrayPermuteDims._check_permutation_mapping#assign:maps {lead}
Get possible shifts:

## CodegenArrayPermuteDims._check_permutation_mapping#assign:lines {lead}
Find cycles in the map:

## CodegenArrayPermuteDims._check_permutation_mapping#assign:permutation_blocks {lead}
TODO: function in order to permute the args:

## CodegenArrayPermuteDims._check_permutation_mapping#return/item:CodegenArrayTensorProduct(*new_args)/arg:*new_args {trail}
**(-1)

## CodegenArrayPermuteDims._check_if_there_are_closed_cycles#for:i, cycle in enumerate(cyclic_form)/for:j in range(0, len(cumulative_subranks) - 1)/if:cyclic_min[i] >= cumulative_subranks[j] and cyclic_max[i] < cumulative_subranks[j+1]/assign:args[j] {lead}
Found a sinkable cycle.

## CodegenArrayPermuteDims.nest_permutation {doc}

        DEPRECATED.
        

## CodegenArrayPermuteDims._nest_permutation#if:isinstance(expr, CodegenArrayTensorProduct)/elif:isinstance(expr, CodegenArrayContraction)/assign:cycles {lead}
Invert tree hierarchy: put the contraction above.

## CodegenArrayDiagonal {doc}

    Class to represent the diagonal operator.

    Explanation
    ===========

    In a 2-dimensional array it returns the diagonal, this looks like the
    operation:

    `A_{ij} \rightarrow A_{ii}`

    The diagonal over axes 1 and 2 (the second and third) of the tensor product
    of two 2-dimensional arrays `A \otimes B` is

    `\Big[ A_{ab} B_{cd} \Big]_{abcd} \rightarrow \Big[ A_{ai} B_{id} \Big]_{adi}`

    In this last example the array expression has been reduced from
    4-dimensional to 3-dimensional. Notice that no contraction has occurred,
    rather there is a new index `i` for the diagonal, contraction would have
    reduced the array to 2 dimensions.

    Notice that the diagonalized out dimensions are added as new dimensions at
    the end of the indices.
    

## CodegenArrayDiagonal.__new__#if:shape is not None/assign:positions, shape {lead}
Get new shape:

## CodegenArrayDiagonal._validate#assign:shape {lead}
Check that no diagonalization happens on indices with mismatched
dimensions:

## CodegenArrayDiagonal._flatten#assign:total_rank {lead}
TODO: add API for total rank and cumulative rank:

## CodegenArrayDiagonal.transform_to_product#if:isinstance(self.expr, CodegenArrayContraction)/assign:diagonal_down {lead}
invert Diagonal and Contraction:

## CodegenArrayDiagonal.transform_to_product#assign:subranks {lead}
TODO: unify API

## CodegenArrayDiagonal.transform_to_product#assign:mapping {lead}
TODO: unify API

## CodegenArrayDiagonal.transform_to_product#for:indl, links in enumerate(diagonal_indices)/assign:current_dimension {lead}
Also consider the case of diagonal matrices being contracted:

## CodegenArrayDiagonal.transform_to_product#for:indl, links in enumerate(diagonal_indices)/if:len(arg_indices) != len(set(arg_indices))/raise:NotImplementedError {lead}
Maybe trace should be supported?

## CodegenArrayDiagonal.transform_to_product#for:indl, links in enumerate(diagonal_indices)/for:arg_ind, arg_pos in tuple_links {lead}
Check that all args are vectors:

## CodegenArrayDiagonal.transform_to_product#for:indl, links in enumerate(diagonal_indices)/for:arg_ind, newmat in args_updates.items() {lead}
TODO: if count_nondiagonal == 0 then the sub-expression can be recognized as HadamardProduct.

## _get_diagonal_indices#for:i, ind in enumerate(flattened_indices)/if:isinstance(ind, (int, Integer))/continue {lead}
If the indices is a number, there can be no diagonal operation:

## _get_diagonal_indices#assign:ret_indices~1 {lead}
Put the diagonalized indices at the end:

## _codegen_array_parse#if:isinstance(expr, Sum)/assign:shape {lead}
Check dimensional consistency:

## _codegen_array_parse#if:isinstance(expr, Mul)/assign:kronecker_delta_repl {lead}
Check if there are KroneckerDelta objects:

## _codegen_array_parse#if:isinstance(expr, Mul)/for:arg in args/assign:i, j {lead}
Diagonalize two indices:

## _codegen_array_parse#if:isinstance(expr, Mul)/assign:newargs {lead}
Remove KroneckerDelta objects, their relations should be handled by
CodegenArrayDiagonal:

## _codegen_array_parse#if:isinstance(expr, Add)/assign:index0set {lead}
Check if all indices are compatible. Otherwise expand the dimensions:

## _codegen_array_parse#if:isinstance(expr, Add)/for:i in range(1, len(args))/assign:args[i] {lead}
Perform index permutations:

## _support_function_tp1_recognize#assign:free_indices {lead}
TODO: turn `free_indices` into a list?

## _support_function_tp1_recognize#while:free_indices or dlinks/if:free_indices/else/assign:starting_argind {lead}
Maybe a Trace

## _support_function_tp1_recognize#while:free_indices or dlinks/while:True/assign:current_argind, current_pos {lead}
Get the last element of `link_dict` as the next link. The last
element is the correct start for trace expressions:

## _support_function_tp1_recognize#while:free_indices or dlinks/while:True/if:current_argind == starting_argind/if:len(matmul_args) > 1 {lead}
This is a trace:

## _support_function_tp1_recognize#if:coeff != 1/assign:return_list[0] {lead}
Let's inject the coefficient:

## _suppress_trivial_dims_in_tensor_product#assign:mat_11 {lead}
Recognize expressions like [x, y] with shape (k, 1, k, 1) as `x*y.T`.
The matrix expression has to be equivalent to the tensor product of the
matrices, with trivial dimensions (i.e. dim=1) dropped.
That is, add contractions over trivial dimensions:
