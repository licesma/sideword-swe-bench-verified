---
style: plain
---

## __all__#item:'generate_gate_rules' {lead}
Public interfaces

## __all__#item:'is_scalar_sparse_matrix' {lead}
"Private" functions

## is_scalar_sparse_matrix {doc}
Checks if a given scipy.sparse matrix is a scalar matrix.

    A scalar matrix is such that B = bI, where B is the scalar
    matrix, b is some scalar multiple, and I is the identity
    matrix.  A scalar matrix would have only the element b along
    it's main diagonal and zeroes elsewhere.

    Parameters
    ==========

    circuit : Gate tuple
        Sequence of quantum gates representing a quantum circuit
    nqubits : int
        Number of qubits in the circuit
    identity_only : bool
        Check for only identity matrices
    eps : number
        The tolerance value for zeroing out elements in the matrix.
        Values in the range [-eps, +eps] will be changed to a zero.
    

## is_scalar_sparse_matrix#if:isinstance(matrix, int) {lead}
In some cases, represent returns a 1D scalar value in place
of a multi-dimensional scalar matrix

## is_scalar_sparse_matrix#if:isinstance(matrix, int)/else {lead}
If represent returns a matrix, check if the matrix is diagonal
and if every item along the diagonal is the same

## is_scalar_sparse_matrix#if:isinstance(matrix, int)/else/assign:dense_matrix {lead~1}
Due to floating pointing operations, must zero out
elements that are "very" small in the dense matrix
See parameter for default value.

## is_scalar_sparse_matrix#if:isinstance(matrix, int)/else/assign:dense_matrix {lead~2}
Get the ndarray version of the dense matrix

## is_scalar_sparse_matrix#if:isinstance(matrix, int)/else/assign:bool_real {lead}
Since complex values can't be compared, must split
the matrix into real and imaginary components
Find the real values in between -eps and eps

## is_scalar_sparse_matrix#if:isinstance(matrix, int)/else/assign:bool_imag {lead}
Find the imaginary values between -eps and eps

## is_scalar_sparse_matrix#if:isinstance(matrix, int)/else/assign:corrected_real {lead}
Replaces values between -eps and eps with 0

## is_scalar_sparse_matrix#if:isinstance(matrix, int)/else/assign:corrected_imag~2 {lead}
Convert the matrix with real values into imaginary values

## is_scalar_sparse_matrix#if:isinstance(matrix, int)/else/assign:corrected_dense {lead}
Recombine the real and imaginary components

## is_scalar_sparse_matrix#if:isinstance(matrix, int)/else/assign:row_indices {lead}
Check if it's diagonal

## is_scalar_sparse_matrix#if:isinstance(matrix, int)/else/assign:bool_indices {lead}
Check if the rows indices and columns indices are the same
If they match, then matrix only contains elements along diagonal

## is_scalar_sparse_matrix#if:isinstance(matrix, int)/else/if:first_element == 0.0 + 0.0j {lead}
If the first element is a zero, then can't rescale matrix
and definitely not diagonal

## is_scalar_sparse_matrix#if:isinstance(matrix, int)/else/assign:trace_of_corrected {lead}
The dimensions of the dense matrix should still
be 2^nqubits if there are elements all along the
the main diagonal

## is_scalar_sparse_matrix#if:isinstance(matrix, int)/else/assign:real_is_one {lead}
If only looking for identity matrices
first element must be a 1

## is_scalar_nonsparse_matrix {doc}
Checks if a given circuit, in matrix form, is equivalent to
    a scalar value.

    Parameters
    ==========

    circuit : Gate tuple
        Sequence of quantum gates representing a quantum circuit
    nqubits : int
        Number of qubits in the circuit
    identity_only : bool
        Check for only identity matrices
    eps : number
        This argument is ignored. It is just for signature compatibility with
        is_scalar_sparse_matrix.

    Note: Used in situations when is_scalar_sparse_matrix has bugs
    

## is_scalar_nonsparse_matrix#if:isinstance(matrix, Number) {lead}
In some cases, represent returns a 1D scalar value in place
of a multi-dimensional scalar matrix

## is_scalar_nonsparse_matrix#if:isinstance(matrix, Number)/else {lead}
If represent returns a matrix, check if the matrix is diagonal
and if every item along the diagonal is the same

## is_scalar_nonsparse_matrix#if:isinstance(matrix, Number)/else/assign:matrix_trace {lead}
Added up the diagonal elements

## is_scalar_nonsparse_matrix#if:isinstance(matrix, Number)/else/assign:adjusted_matrix_trace {lead}
Divide the trace by the first element in the matrix
if matrix is not required to be the identity matrix

## is_scalar_nonsparse_matrix#if:isinstance(matrix, Number)/else/return {lead}
The matrix is scalar if it's diagonal and the adjusted trace
value is equal to 2^nqubits

## ll_op#if:len(left) > 0 and ll_gate_is_unitary/assign:new_left {lead}
Get the new left side w/o the leftmost gate

## ll_op#if:len(left) > 0 and ll_gate_is_unitary/assign:new_right {lead}
Add the leftmost gate to the left position on the right side

## ll_op#if:len(left) > 0 and ll_gate_is_unitary/return {lead}
Return the new gate rule

## lr_op#if:len(left) > 0 and lr_gate_is_unitary/assign:new_left {lead}
Get the new left side w/o the rightmost gate

## lr_op#if:len(left) > 0 and lr_gate_is_unitary/assign:new_right {lead}
Add the rightmost gate to the right position on the right side

## lr_op#if:len(left) > 0 and lr_gate_is_unitary/return {lead}
Return the new gate rule

## rl_op#if:len(right) > 0 and rl_gate_is_unitary/assign:new_right {lead}
Get the new right side w/o the leftmost gate

## rl_op#if:len(right) > 0 and rl_gate_is_unitary/assign:new_left {lead}
Add the leftmost gate to the left position on the left side

## rl_op#if:len(right) > 0 and rl_gate_is_unitary/return {lead}
Return the new gate rule

## rr_op#if:len(right) > 0 and rr_gate_is_unitary/assign:new_right {lead}
Get the new right side w/o the rightmost gate

## rr_op#if:len(right) > 0 and rr_gate_is_unitary/assign:new_left {lead}
Add the rightmost gate to the right position on the right side

## rr_op#if:len(right) > 0 and rr_gate_is_unitary/return {lead}
Return the new gate rule

## generate_gate_rules#assign:queue {lead}
Each item in queue is a 3-tuple:
    i)   first item is the left side of an equality
   ii)   second item is the right side of an equality
  iii)   third item is the number of operations performed
The argument, gate_seq, will start on the left side, and
the right side will be empty, implying the presence of an
identity.

## generate_gate_rules#assign:rules {lead}
A set of gate rules

## generate_gate_rules#assign:max_ops {lead}
Maximum number of operations to perform

## generate_gate_rules.process_new_rule#if:new_rule is not None/if:ops + 1 < max_ops {lead}
If haven't reached the max limit on operations

## generate_gate_rules#while:len(queue) > 0/assign:new_rule~1 {lead}
Do a LL

## generate_gate_rules#while:len(queue) > 0/assign:new_rule~2 {lead}
Do a LR

## generate_gate_rules#while:len(queue) > 0/assign:new_rule~3 {lead}
Do a RL

## generate_gate_rules#while:len(queue) > 0/assign:new_rule~4 {lead}
Do a RR

## generate_gate_rules#if:return_as_muls/assign:mul_rules {lead}
Convert each rule as tuples into a rule as muls

## generate_equivalent_ids#assign:eq_ids {lead~1}
Filter through the gate rules and keep the rules
with an empty tuple either on the left or right side

## generate_equivalent_ids#assign:eq_ids {lead~2}
A set of equivalent gate identities

## GateIdentity.__new__#assign:obj {lead}
args should be a tuple - a variable length argument list

## GateIdentity.__str__ {doc}
Returns the string of gates in a tuple.

## is_degenerate#for:an_id in identity_set {lead}
For now, just iteratively go through the set and check if the current
gate_identity is a permutation of an identity in the set

## is_reducible#for:ndx in reversed(range(begin, end)) {lead}
Start from the gate at "end" and go down to almost the gate at "begin"

## is_reducible#for:ndx in reversed(range(begin, end))/if:is_scalar_matrix(current_circuit, nqubits, False) {lead}
If a circuit as a matrix is equivalent to a scalar value

## bfs_identity_search#assign:queue {lead}
Start with an empty sequence (implicitly contains an IdentityGate)

## bfs_identity_search#assign:ids {lead}
Create an empty set of gate identities

## bfs_identity_search#while:len(queue) > 0 {lead}
Begin searching for gate identities in given space.

## bfs_identity_search#while:len(queue) > 0/for:next_gate in gate_list/assign:circuit_reducible {lead}
Determines if a (strict) subcircuit is a scalar matrix

## bfs_identity_search#while:len(queue) > 0/for:next_gate in gate_list/if:is_scalar_matrix(new_circuit, nqubits, id_only) and not is_degenerate(ids, new_circuit) and not circuit_reducible {lead}
In many cases when the matrix is a scalar value,
the evaluated matrix will actually be an integer

## random_identity_search {doc}
Randomly selects numgates from gate_list and checks if it is
    a gate identity.

    If the circuit is a gate identity, the circuit is returned;
    Otherwise, None is returned.
    
