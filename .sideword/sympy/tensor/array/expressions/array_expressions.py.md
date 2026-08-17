---
style: plain
---

## ArraySymbol {doc}

    Symbol representing an array expression
    

## ArraySymbol.__new__#assign:shape {lead}
symbol = _sympify(symbol)

## ArrayElement {doc}

    An element of an array.
    

## ZeroArray {doc}

    Symbolic array of zeros. Equivalent to ``ZeroMatrix`` for matrices.
    

## OneArray {doc}

    Symbolic array of ones.
    

## _CodegenArrayAbstract.subrank {doc}

        The sum of ``subranks``.
        

## ArrayTensorProduct {doc}

    Class to represent the tensor product of array-like objects.
    

## ArrayTensorProduct._canonicalize#assign:permutation_cycles {lead}
Check if there are nested permutation and lift them up:

## ArrayTensorProduct._canonicalize#if:any(isinstance(arg, (ZeroArray, ZeroMatrix)) for arg in args) {lead}
If any object is a ZeroArray, return a ZeroArray:

## ArrayTensorProduct._canonicalize#assign:contractions {lead}
If there are contraction objects inside, transform the whole
expression into `ArrayContraction`:

## ArrayAdd {doc}

    Class for elementwise array additions.
    

## ArrayAdd._canonicalize#assign:args~2 {lead}
Flatten:

## PermuteDims._PermuteDims_denestarg_ArrayTensorProduct#assign:perm_image_form {lead}
Get the permutation in its image-form:

## PermuteDims._PermuteDims_denestarg_ArrayTensorProduct#assign:cumul {lead}
Starting index global position for every arg:

## PermuteDims._PermuteDims_denestarg_ArrayTensorProduct#assign:perm_image_form_in_components {lead}
Split `perm_image_form` into a list of list corresponding to the indices
of every argument:

## PermuteDims._PermuteDims_denestarg_ArrayTensorProduct#assign:ps {lead}
Create an index, target-position-key array:

## PermuteDims._PermuteDims_denestarg_ArrayTensorProduct#call:ps.sort {lead}
Sort the array according to the target-position-key:
In this way, we define a canonical way to sort the arguments according
to the permutation.

## PermuteDims._PermuteDims_denestarg_ArrayTensorProduct#assign:perm_args_image_form {lead}
Read the inverse-permutation (i.e. image-form) of the args:

## PermuteDims._PermuteDims_denestarg_ArrayTensorProduct#assign:args_sorted {lead}
Apply the args-permutation to the `args`:

## PermuteDims._PermuteDims_denestarg_ArrayTensorProduct#assign:perm_image_form_sorted_args {lead}
Apply the args-permutation to the array-form of the permutation of the axes (of `expr`):

## PermuteDims._PermuteDims_denestarg_ArrayContraction#assign:permutation_array_blocks_up {lead}
Spread the permutation in its array form across the args in the corresponding
tensor-product arguments with free indices:

## PermuteDims._PermuteDims_denestarg_ArrayContraction#assign:index_blocks {lead}
Get the map of axis repositioning for every argument of tensor-product:

## PermuteDims._PermuteDims_denestarg_ArrayContraction#assign:sorting_keys {lead}
Sorting key is a list of tuple, first element is the index of `args`, second element of
the tuple is the sorting key to sort `args` of the tensor product:

## PermuteDims._PermuteDims_denestarg_ArrayContraction#assign:new_perm_image_form {lead}
Now we can get the permutation acting on the args in its image-form:

## PermuteDims._PermuteDims_denestarg_ArrayContraction#assign:new_index_blocks {lead}
Apply the args-level permutation to various elements:

## PermuteDims._check_permutation_mapping#assign:args_positions {lead}
TODO: swap args positions in order to simplify the expression:
TODO: this should be in a function

## PermuteDims._check_permutation_mapping#assign:maps {lead}
Get possible shifts:

## PermuteDims._check_permutation_mapping#assign:lines {lead}
Find cycles in the map:

## PermuteDims._check_permutation_mapping#assign:permutation_blocks {lead}
TODO: function in order to permute the args:

## PermuteDims._check_permutation_mapping#return/item:_array_tensor_product(*new_args)/arg:*new_args {trail}
**(-1)

## PermuteDims._check_if_there_are_closed_cycles#for:i, cycle in enumerate(cyclic_form)/for:j in range(0, len(cumulative_subranks) - 1)/if:cyclic_min[i] >= cumulative_subranks[j] and cyclic_max[i] < cumulative_subranks[j+1]/assign:args[j] {lead}
Found a sinkable cycle.

## PermuteDims.nest_permutation {doc}

        DEPRECATED.
        

## PermuteDims._nest_permutation#if:isinstance(expr, ArrayTensorProduct)/elif:isinstance(expr, ArrayContraction)/assign:cycles {lead}
Invert tree hierarchy: put the contraction above.

## ArrayDiagonal {doc}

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
    

## ArrayDiagonal.__new__#if:shape is not None/assign:positions, shape {lead}
Get new shape:

## ArrayDiagonal._validate#assign:shape {lead}
Check that no diagonalization happens on indices with mismatched
dimensions:

## ArrayDiagonal._flatten#assign:total_rank {lead}
TODO: add API for total rank and cumulative rank:

## ArrayContraction {doc}

    This class is meant to represent contractions of arrays in a form easily
    processable by the code printers.
    

## ArrayContraction._canonicalize#assign:contraction_indices~2 {lead}
Check single index contractions on 1-dimensional axes:

## ArrayContraction._validate#for:i in contraction_indices {lead}
Check that no contraction happens when the shape is mismatched:

## ArrayContraction.split_multiple_contractions {doc}

        Recognize multiple contractions and attempt at rewriting them as paired-contractions.

        This allows some contractions involving more than two indices to be
        rewritten as multiple contractions involving two indices, thus allowing
        the expression to be rewritten as a matrix multiplication line.

        Examples:

        * `A_ij b_j0 C_jk` ===> `A*DiagMatrix(b)*C`

        Care for:
        - matrix being diagonalized (i.e. `A_ii`)
        - vectors being diagonalized (i.e. `a_i0`)

        Multiple contractions can be split into matrix multiplications if
        not more than two arguments are non-diagonals or non-vectors.
        Vectors get diagonalized while diagonal matrices remain diagonal.
        The non-diagonal matrices can be at the beginning or at the end
        of the final matrix multiplication line.
        

## ArrayContraction.split_multiple_contractions#for:indl, links in enumerate(contraction_indices)/assign:positions {lead~1}
Check multiple contractions:

Examples:

* `A_ij b_j0 C_jk` ===> `A*DiagMatrix(b)*C \otimes OneArray(1)` with permutation (1 2)

Care for:
- matrix being diagonalized (i.e. `A_ii`)
- vectors being diagonalized (i.e. `a_i0`)

## ArrayContraction.split_multiple_contractions#for:indl, links in enumerate(contraction_indices)/assign:positions {lead~2}
Multiple contractions can be split into matrix multiplications if
not more than three arguments are non-diagonals or non-vectors.

Vectors get diagonalized while diagonal matrices remain diagonal.
The non-diagonal matrices can be at the beginning or at the end
of the final matrix multiplication line.

## ArrayContraction.split_multiple_contractions#for:indl, links in enumerate(contraction_indices)/assign:current_dimension {lead}
Also consider the case of diagonal matrices being contracted:

## ArrayContraction.split_multiple_contractions#for:indl, links in enumerate(contraction_indices)/if:len(not_vectors) > 2/continue {lead}
If more than two arguments in the multiple contraction are
non-vectors and non-diagonal matrices, we cannot find a way
to split this contraction into a matrix multiplication line:

## ArrayContraction.split_multiple_contractions#for:indl, links in enumerate(contraction_indices)/for:v, rel_ind in vectors {lead}
Three cases to handle:
- zero non-vectors
- one non-vector
- two non-vectors

## ArrayContraction._get_index_shifts#assign:total_rank {lead}
TODO: add API for total rank and cumulative rank:

## ArrayContraction._ArrayContraction_denest_ArrayDiagonal#assign:down_contraction_indices~2 {lead}
Flatten diagonally contracted indices:

## ArrayContraction._contraction_tuples_to_contraction_indices#assign:ranks {lead}
TODO: check that `expr` has `.subranks`:

## _ArgE {doc}

    The ``_ArgE`` object contains references to the array expression
    (``.element``) and a list containing the information about index
    contractions (``.indices``).

    Index contractions are numbered and contracted indices show the number of
    the contraction. Uncontracted indices have ``None`` value.

    For example:
    ``_ArgE(M, [None, 3])``
    This object means that expression ``M`` is part of an array contraction
    and has two indices, the first is not contracted (value ``None``),
    the second index is contracted to the 4th (i.e. number ``3``) group of the
    array contraction object.
    

## _IndPos {doc}

    Index position, requiring two integers in the constructor:

    - arg: the position of the argument in the tensor product,
    - rel: the relative position of the index inside the argument.
    

## _EditArrayContraction {doc}

    Utility class to help manipulate array contraction objects.

    This class takes as input an ``ArrayContraction`` object and turns it into
    an editable object.

    The field ``args_with_ind`` of this class is a list of ``_ArgE`` objects
    which can be used to easily edit the contraction structure of the
    expression.

    Once editing is finished, the ``ArrayContraction`` object may be recreated
    by calling the ``.to_array_contraction()`` method.
    

## _EditArrayContraction.__init__#for:i, e in enumerate(diagonalized) {lead}
Trick: add diagonalized indices as negative indices into the editor object:

## _EditArrayContraction.to_array_contraction#assign:counter {lead}
Count the ranks of the arguments:

## _EditArrayContraction.to_array_contraction#assign:diag_indices {lead}
Create a collector for the new diagonal indices:

## _EditArrayContraction.to_array_contraction#assign:inv_perm1 {lead}
Construct the inverse permutation:

## _EditArrayContraction.to_array_contraction#assign:done {lead}
Keep track of which diagonal indices have already been processed:

## _EditArrayContraction.to_array_contraction#assign:counter4 {lead}
Counter for the diagonal indices:

## _EditArrayContraction.to_array_contraction#for:arg_with_ind in self.args_with_ind~2/assign:counter2 {lead}
If some diagonalization axes have been removed, they should be
permuted in order to keep the permutation.
Add permutation here

## _EditArrayContraction.to_array_contraction#for:arg_with_ind in self.args_with_ind~2/assign:counter2 {trail}
counter for the indices

## _EditArrayContraction.to_array_contraction#for:arg_with_ind in self.args_with_ind~2/for:i in arg_with_ind.indices/call:diag_indices[-1 - i].append {lead}
Reconstruct the diagonal indices:

## _EditArrayContraction.to_array_contraction#for:arg_with_ind in self.args_with_ind~2/assign:arg_with_ind.indices {lead}
Remove negative indices to restore a proper editor object:

## _EditArrayContraction.to_array_contraction#assign:diag_indices_filtered {lead}
Get the diagonal indices after the detection of HadamardProduct in the expression:

## _EditArrayContraction.count_args_with_index {doc}

        Count the number of arguments that have the given index.
        

## _EditArrayContraction.get_args_with_index {doc}

        Get a list of arguments having the given index.
        

## _EditArrayContraction.get_absolute_free_range {doc}

        Return the range of the free indices of the arg as absolute positions
        among all free indices.
        

## _EditArrayContraction.get_absolute_range {doc}

        Return the absolute range of indices for arg, disregarding dummy
        indices.
        
