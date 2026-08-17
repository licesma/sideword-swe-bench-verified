---
style: plain
---

## _get_candidate_for_matmul_from_contraction#for:arg_with_ind2 in remaining_args/for:index in scan_indices_int/if:candidate_index != -1 and candidate_index != index/continue {lead}
A candidate index has already been selected, check
repetitions only for that index:

## _get_candidate_for_matmul_from_contraction#for:arg_with_ind2 in remaining_args/for:index in scan_indices_int/if:index in arg_with_ind2.indices/if:set(arg_with_ind2.indices) == {index}/assign:candidate {lead}
Index repeated twice in arg_with_ind2

## _get_candidate_for_matmul_from_contraction#for:arg_with_ind2 in remaining_args/for:index in scan_indices_int/if:index in arg_with_ind2.indices/if:candidate is None/else/assign:candidate {lead}
Index repeated more than twice, break

## _support_function_tp1_recognize#while:True/for:i, arg_with_ind in enumerate(editor.args_with_ind)/if:candidate is not None/if:len(set_indices) == 1 and set_indices != {None}/assign:new_arge.element {lead}
This is a trace:

## _support_function_tp1_recognize#while:True/for:i, arg_with_ind in enumerate(editor.args_with_ind)/if:candidate is not None/break {lead}
TODO: is this break necessary?

## _find_trivial_matrices_rewrite#param:expr {post}
If there are matrices of trivial shape in the tensor product (i.e. shape
(1, 1)), try to check if there is a suitable non-trivial MatMul where the
expression can be inserted.

## _find_trivial_matrices_rewrite#assign:trivial_matrices {lead}
For example, if "a" has shape (1, 1) and "b" has shape (k, 1), the
expressions "_array_tensor_product(a, b*b.T)" can be rewritten as
"b*a*b.T"

## _find_trivial_kronecker_products_broadcast#for:i, arg in enumerate(expr.args)/if:shape == (1, 1) and len(newargs) > 0 and 1 not in get_shape(newargs[-1]) and isinstance(newargs[-1], MatrixExpr) and isinstance(arg, MatrixExpr)/assign:newargs[-1] {lead}
KroneckerProduct object allows the trick of broadcasting:

## _find_trivial_kronecker_products_broadcast#for:i, arg in enumerate(expr.args)/if:shape == (1, 1) and len(newargs) > 0 and 1 not in get_shape(newargs[-1]) and isinstance(newargs[-1], MatrixExpr) and isinstance(arg, MatrixExpr)/elif:1 not in shape and len(newargs) > 0 and get_shape(newargs[-1]) == (1, 1)/assign:newargs[-1] {lead}
Broadcast:

## _~5#if:expr.permutation.array_form == [1, 0]/elif:isinstance(expr.expr, ArrayContraction)/assign:permutation {lead}
TODO: this assumes that all arguments are matrices, it may not be the case:

## _~9#param:expr {post}
Recognize expressions like [x, y] with shape (k, 1, k, 1) as `x*y.T`.
The matrix expression has to be equivalent to the tensor product of the
matrices, with trivial dimensions (i.e. dim=1) dropped.
That is, add contractions over trivial dimensions:

## _~9#for:i, arg in enumerate(expr.args)/if:not isinstance(arg, (MatrixExpr, MatrixCommon))/elif:getattr(arg, "is_Identity", False) and arg.shape == (1, 1)/if:arg.shape == (1, 1)/call:removed.extend {lead}
Ignore identity matrices of shape (1, 1) - they are equivalent to scalar 1.

## _~9#for:i, arg in enumerate(expr.args)/if:not isinstance(arg, (MatrixExpr, MatrixCommon))/elif:arg.shape == (1, 1)/if:len(newargs) == 0 {lead}
Matrix is equivalent to scalar:

## _~11#assign:newexpr {lead}
TODO: check if subremoved should be permuted as well...

## _~12#assign:new_contraction_indices~2 {lead}
Remove possible empty tuples "()":

## _~12#assign:removed2~2 {lead}
Shift removed2:

## _~13#assign:new_diag_indices~2 {lead}
If there are single axes to diagonalize remaining, it means that their
corresponding dimension has been removed, they no longer need diagonalization:

## _~14#if:subexpr.shape == (1, 1)/return {lead}
TODO: move this to ElementwiseApplyFunction

## identify_hadamard_products#for:k, v in map_contr_to_args.items()/if:len(k) == 1 and next(iter(k)) >= 0 and sum([next(iter(k)) in i for i in map_contr_to_args]) == 1/assign:make_trace {lead}
This is a trace: the arguments are fully contracted with only one
index, and the index isn't used anywhere else:

## identify_hadamard_products#for:k, v in map_contr_to_args.items()/if:len(k) == 1 and next(iter(k)) >= 0 and sum([next(iter(k)) in i for i in map_contr_to_args]) == 1/elif:len(k) != 2/continue {lead}
Hadamard product only defined for matrices:

## identify_hadamard_products#for:k, v in map_contr_to_args.items()/if:len(v) == 1/continue {lead}
Hadamard product with a single argument makes no sense:

## identify_hadamard_products#for:k, v in map_contr_to_args.items()/for:ind in k/if:map_ind_to_inds[ind] <= 2/continue {lead}
There is no other contraction, skip:

## identify_hadamard_products#for:k, v in map_contr_to_args.items()/if:all([map_ind_to_inds[j] == len(v) and j >= 0 for j in k]) and all([j >= 0 for j in k]) {lead}
Check if expression is a trace:

## identify_hadamard_products#for:k, v in map_contr_to_args.items()/if:all([map_ind_to_inds[j] == len(v) and j >= 0 for j in k]) and all([j >= 0 for j in k])/assign:make_trace {lead}
This is a trace

## identify_hadamard_products#for:k, v in map_contr_to_args.items()/assign:hp {lead}
This is a Hadamard product:

## identify_removable_identity_matrices#while:flag/for:arg_with_ind in editor.args_with_ind/if:isinstance(arg_with_ind.element, Identity)/if:arg_with_ind.indices == [None, None] {lead}
Candidate for removal:

## identify_removable_identity_matrices#while:flag/for:arg_with_ind in editor.args_with_ind/if:isinstance(arg_with_ind.element, Identity)/if:arg_with_ind.indices == [None, None]/continue {lead}
Free identity matrix, will be cleared by _remove_trivial_dims:

## identify_removable_identity_matrices#while:flag/for:arg_with_ind in editor.args_with_ind/if:isinstance(arg_with_ind.element, Identity)/if:arg_with_ind.indices == [None, None]/elif:None in arg_with_ind.indices/if:counted == 1/call:editor.insert_after {lead}
Identity matrix contracted only on one index with itself,
transform to a OneArray(k) element:

## identify_removable_identity_matrices#while:flag/for:arg_with_ind in editor.args_with_ind/if:isinstance(arg_with_ind.element, Identity)/if:arg_with_ind.indices == [None, None]/elif:None in arg_with_ind.indices/if:counted == 1/elif:counted > 2/continue {lead}
Case counted = 2 is a matrix multiplication by identity matrix, skip it.
Case counted > 2 is a multiple contraction,
this is a case where the contraction becomes a diagonalization if the
identity matrix is dropped.

## identify_removable_identity_matrices#while:flag/for:arg_with_ind in editor.args_with_ind/if:isinstance(arg_with_ind.element, Identity)/if:arg_with_ind.indices == [None, None]/elif:arg_with_ind.indices[0] == arg_with_ind.indices[1]/if:counted > 1/else/pass {lead}
This is a trace, skip it as it will be recognized somewhere else:

## identify_removable_identity_matrices#while:flag/for:arg_with_ind in editor.args_with_ind/if:isinstance(arg_with_ind.element, Identity)/elif:ask(Q.diagonal(arg_with_ind.element))/if:arg_with_ind.indices == [None, None]/elif:arg_with_ind.indices[0] == arg_with_ind.indices[1]/if:counted == 3/assign:ind_new {lead}
A_ai B_bi D_ii ==> A_ai D_ij B_bj

## remove_identity_matrices#for:ind in range(editor.number_of_contraction_indices)/if:number_identity_matrices != len(args) - 1 or number_identity_matrices == 0 {lead}
If the contraction involves a non-identity matrix and multiple identity matrices:

## remove_identity_matrices#for:ind in range(editor.number_of_contraction_indices)/assign:non_identity {lead}
Get the non-identity element:

## remove_identity_matrices#for:ind in range(editor.number_of_contraction_indices)/if:any([None not in i.indices for i in identity_matrices]) {lead}
Check that all identity matrices have at least one free index
(otherwise they would be contractions to some other elements)

## remove_identity_matrices#for:ind in range(editor.number_of_contraction_indices)/for:i in identity_matrices {lead}
Mark the identity matrices for removal:

## remove_identity_matrices#for:ind in range(editor.number_of_contraction_indices)/assign:non_identity.indices {lead}
Remove the indices from the non-identity matrix, as the contraction
no longer exists:

## _combine_removed#assign:removed1 {lead}
Concatenate two axis removal operations as performed by
_remove_trivial_dims,

## _array_contraction_to_diagonal_multiple_identity#for:i in range(editor.number_of_contraction_indices)/assign:flag {lead}
Variable "flag" to control whether to skip this contraction set:

## _array_contraction_to_diagonal_multiple_identity#assign:remap {lead}
Renumber permutation array form in order to deal with deleted positions:
