---
style: plain
---

## _CodegenArrayAbstract.subrank {doc}

        The sum of ``subranks``.
        

## CodegenArrayContraction {doc}

    This class is meant to represent contractions of arrays in a form easily
    processable by the code printers.
    

## CodegenArrayContraction.__new__#if:shape/for:i in contraction_indices {lead}
Check that no contraction happens when the shape is mismatched:

## CodegenArrayContraction.split_multiple_contractions {doc}

        Recognize multiple contractions and attempt at rewriting them as paired-contractions.
        

## CodegenArrayContraction.split_multiple_contractions#assign:subranks {lead}
TODO: unify API

## CodegenArrayContraction.split_multiple_contractions#assign:mapping {lead}
TODO: unify API

## CodegenArrayContraction.split_multiple_contractions#for:indl, links in enumerate(contraction_indices)/assign:current_dimension {lead~1}
Check multiple contractions:

Examples:

* `A_ij b_j0 C_jk` ===> `A*DiagonalizeVector(b)*C`

Care for:
- matrix being diagonalized (i.e. `A_ii`)
- vectors being diagonalized (i.e. `a_i0`)

## CodegenArrayContraction.split_multiple_contractions#for:indl, links in enumerate(contraction_indices)/assign:current_dimension {lead~2}
Also consider the case of diagonal matrices being contracted:

## CodegenArrayContraction.split_multiple_contractions#for:indl, links in enumerate(contraction_indices)/if:len(arg_indices) != len(set(arg_indices))/raise:NotImplementedError {lead}
Maybe trace should be supported?

## CodegenArrayContraction._get_index_shifts#assign:total_rank {lead}
TODO: add API for total rank and cumulative rank:

## CodegenArrayContraction._contraction_tuples_to_contraction_indices#assign:ranks {lead}
TODO: check that `expr` has `.subranks`:

## CodegenArrayTensorProduct {doc}

    Class to represent the tensor product of array-like objects.
    

## CodegenArrayTensorProduct.__new__#assign:contractions {lead}
If there are contraction objects inside, transform the whole
expression into `CodegenArrayContraction`:

## CodegenArrayTensorProduct.__new__#assign:obj {lead}
newargs = [i for i in args if hasattr(i, "shape")]
coeff = reduce(lambda x, y: x*y, [i for i in args if not hasattr(i, "shape")], S.One)
newargs[0] *= coeff

## CodegenArrayElementwiseAdd {doc}

    Class for elementwise array additions.
    

## CodegenArrayPermuteDims.nest_permutation#if:isinstance(expr, CodegenArrayTensorProduct)/assign:subranks {lead}
Check if the permutation keeps the subranks separated:

## CodegenArrayPermuteDims.nest_permutation#if:isinstance(expr, CodegenArrayTensorProduct)/for:i, arg in zip(subranks, expr.args)/if:not all([s0[j+1]-s0[j] == 1 for j in range(len(s0)-1)])/return {lead}
Cross-argument permutations, impossible to nest the object:

## CodegenArrayPermuteDims.nest_permutation#if:isinstance(expr, CodegenArrayTensorProduct)/assign:args {lead}
Read the arguments sorting the according to the keys of the dict:

## CodegenArrayPermuteDims.nest_permutation#if:isinstance(expr, CodegenArrayTensorProduct)/elif:isinstance(expr, CodegenArrayContraction)/assign:cycles {lead}
Invert tree hierarchy: put the contraction above.

## CodegenArrayDiagonal {doc}

    Class to represent the diagonal operator.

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
    

## CodegenArrayDiagonal.__new__#if:shape is None/else/for:i in diagonal_indices {lead}
Check that no diagonalization happens on indices with mismatched
dimensions:

## CodegenArrayDiagonal.__new__#if:shape is None/else/assign:shp1 {lead}
Get new shape:

## CodegenArrayDiagonal._flatten#assign:total_rank {lead}
TODO: add API for total rank and cumulative rank:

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

## parse_indexed_expression#for:i in first_indices/if:i not in indices/call:first_indices.remove/arg:i {post}
raise ValueError("index %s not found or not a free index" % i)

## _RecognizeMatOp {doc}

    Class to help parsing matrix multiplication lines.
    

## _RecognizeMatOp.rank#return {lead}
TODO: check

## _RecognizeMatMulLines {doc}

    This class handles multiple parsed multiplication lines.
    

## _support_function_tp1_recognize#assign:free_indices {lead}
TODO: turn `free_indices` into a list?

## _support_function_tp1_recognize#while:dlinks/if:free_indices/else/assign:first_index {lead}
Maybe a Trace

## _support_function_tp1_recognize#while:dlinks/while:True/assign:current_argind, current_pos {lead}
Get the last element of `link_dict` as the next link. The last
element is the correct start for trace expressions:

## _support_function_tp1_recognize#while:dlinks/while:True/if:current_argind == starting_argind/if:len(matmul_args) > 1 {lead}
This is a trace:

## _support_function_tp1_recognize#if:coeff != 1/call:return_list[0].args.insert {lead}
Let's inject the coefficient:

## recognize_matrix_expression#assign:rec {lead}
TODO: expr has to be a CodegenArray... type

## _recognize_matrix_expression#if:isinstance(expr, CodegenArrayContraction)/assign:expr {lead}
Apply some transformations:
