---
style: numpy
---

## <module> {doc}
Qubits for quantum computing.

Todo:
* Finish implementing measurement logic. This should include POVM.
* Update docstrings.
* Update tests.


## QubitState {lead}
-----------------------------------------------------------------------------
Qubit Classes
-----------------------------------------------------------------------------

## QubitState {doc}
Base class for Qubit and QubitBra.

## QubitState._eval_args#decorator:classmethod {lead}
-------------------------------------------------------------------------
Initialization/creation
-------------------------------------------------------------------------

## QubitState._eval_args#if:len(args) == 1 and isinstance(args[0], QubitState) {lead}
If we are passed a QubitState or subclass, we just take its qubit
values directly.

## QubitState._eval_args#if:len(args) == 1 and isinstance(args[0], string_types) {lead}
Turn strings into tuple of strings

## QubitState._eval_args#for:element in args {lead}
Validate input (must have 0 or 1 input)

## QubitState.dimension#decorator:property {lead}
-------------------------------------------------------------------------
Properties
-------------------------------------------------------------------------

## QubitState.dimension {doc}
The number of Qubits in the state.

## QubitState.qubit_values {doc}
Returns the values of the qubits as a tuple.

## QubitState.__len__ {lead}
-------------------------------------------------------------------------
Special methods
-------------------------------------------------------------------------

## QubitState.flip {lead}
-------------------------------------------------------------------------
Utility methods
-------------------------------------------------------------------------

## QubitState.flip {doc}
Flip the bit(s) given.

## Qubit._represent_ZGate {doc}
Represent this qubits in the computational basis (ZGate).
        

## Qubit._eval_trace#assign:sorted_idx {lead}
sort index list to begin trace from most-significant
qubit

## Qubit._eval_trace#assign:new_mat {lead}
trace out for each of index

## Qubit._eval_trace#for:i in range(len(sorted_idx) - 1, -1, -1)/assign:new_mat {lead}
start from tracing out from leftmost qubit

## Qubit._eval_trace#if:len(sorted_idx) == self.nqubits/return {lead}
in case full trace was requested

## Qubit._reduced_density {doc}
Compute the reduced density matrix by tracing out one qubit.
           The qubit argument should be of type python int, since it is used
           in bit operations
        

## Qubit._reduced_density#assign:new_size {lead}
we expect the old_size to be even

## QubitBra {doc}
A multi-qubit bra in the computational (z) basis.

    We use the normal convention that the least significant qubit is on the
    right, so ``|00001>`` has a 1 in the least significant qubit.

    Parameters
    ==========

    values : list, str
        The qubit values as a list of ints ([0,0,0,1,1,]) or a string ('011').

    See also
    ========

    Qubit: Examples using qubits

    

## IntQubitState {doc}
A base class for qubits that work with binary representations.

## IntQubitState._eval_args#if:len(args) == 1 and isinstance(args[0], QubitState) {lead}
The case of a QubitState instance

## IntQubitState._eval_args#if:len(args) == 1 and isinstance(args[0], QubitState)/elif:not all((isinstance(a, (int, Integer)) for a in args)) {lead}
otherwise, args should be integer

## IntQubitState._eval_args#if:nqubits is not None {lead}
use nqubits if specified

## IntQubitState._eval_args#if:len(args) == 1 and args[0] > 1 {lead}
For a single argument, we construct the binary representation of
that integer with the minimal number of bits.

## IntQubitState._eval_args#if:len(args) == 1 and args[0] > 1/assign:rvalues {lead}
rvalues is the minimum number of bits needed to express the number

## IntQubitState._eval_args#if:len(args) == 1 and args[0] > 1/elif:len(args) == 2 and args[1] > 1 {lead}
For two numbers, the second number is the number of bits
on which it is expressed, so IntQubit(0,5) == |00000>.

## IntQubitState.as_int {doc}
Return the numerical value of the qubit.

## IntQubitBra {doc}
A qubit bra that store integers as binary numbers in qubit values.

## matrix_to_qubit {lead}
-----------------------------------------------------------------------------
Qubit <---> Matrix conversion functions
-----------------------------------------------------------------------------

## matrix_to_qubit#assign:format {lead}
Determine the format based on the type of the input matrix

## matrix_to_qubit#if:matrix.shape[0] == 1 {lead}
Make sure it is of correct dimensions for a Qubit-matrix representation.
This logic should work with sympy, numpy or scipy.sparse matrices.

## matrix_to_qubit#assign:result {lead}
Go through each item in matrix, if element is non-zero, make it into a
Qubit item times the element.

## matrix_to_qubit#for:i in range(mlistlen)/if:element != 0.0/assign:qubit_array {lead}
Form Qubit array; 0 in bit-locations where i is 0, 1 in
bit-locations where i is 1

## matrix_to_qubit#if:isinstance(result, (Mul, Add, Pow)) {lead}
If sympy simplified by pulling out a constant coefficient, undo that.

## matrix_to_density {doc}

    Works by finding the eigenvectors and eigenvalues of the matrix.
    We know we can decompose rho by doing:
    sum(EigenVal*|Eigenvect><Eigenvect|)
    

## qubit_to_matrix {doc}
Converts an Add/Mul of Qubit objects into it's matrix representation

    This function is the inverse of ``matrix_to_qubit`` and is a shorthand
    for ``represent(qubit)``.
    

## measure_all {lead}
-----------------------------------------------------------------------------
Measurement
-----------------------------------------------------------------------------

## measure_all#if:format == 'sympy'/assign:size/arg:m.shape {trail}
Max of shape to account for bra or ket

## measure_partial#if:format == 'sympy'/assign:output {lead}
Form output from function.

## measure_partial#if:format == 'sympy'/for:outcome in possible_outcomes/assign:prob_of_outcome~1 {lead}
Calculate probability of finding the specified bits with
given values.

## measure_partial#if:format == 'sympy'/for:outcome in possible_outcomes/if:prob_of_outcome != 0 {lead}
If the output has a chance, append it to output with found
probability.

## measure_partial_oneshot {doc}
Perform a partial oneshot measurement on the specified qubits.

    A oneshot measurement is equivalent to performing a measurement on a
    quantum system. This type of measurement does not return the probabilities
    like an ensemble measurement does, but rather returns *one* of the
    possible resulting states. The exact state that is returned is determined
    by picking a state randomly according to the ensemble probabilities.

    Parameters
    ----------
    qubits : Qubit
        The qubit to measure.  This can be any Qubit or a linear combination
        of them.
    bits : tuple
        The qubits to measure.
    format : str
        The format of the intermediate matrices to use. Possible values are
        ('sympy','numpy','scipy.sparse'). Currently only 'sympy' is
        implemented.

    Returns
    -------
    result : Qubit
        The qubit that the system collapsed to upon measurement.
    

## measure_partial_oneshot#if:format == 'sympy'/assign:random_number {lead}
Form output from function

## measure_partial_oneshot#if:format == 'sympy'/for:outcome in possible_outcomes/assign:total_prob {lead}
Calculate probability of finding the specified bits
with given values

## _get_possible_outcomes {doc}
Get the possible states that can be produced in a measurement.

    Parameters
    ----------
    m : Matrix
        The matrix representing the state of the system.
    bits : tuple, list
        Which bits will be measured.

    Returns
    -------
    result : list
        The list of possible states which can occur given this measurement.
        These are un-normalized so we can derive the probability of finding
        this state by taking the inner product with itself
    

## _get_possible_outcomes#assign:size {lead}
This is filled with loads of dirty binary tricks...You have been warned

## _get_possible_outcomes#assign:size/arg:m.shape {trail}
Max of shape to account for bra or ket

## _get_possible_outcomes#assign:nqubits/arg:math.log(size, 2) + .1 {trail}
Number of qubits possible

## _get_possible_outcomes#assign:output_matrices {lead}
Make the output states and put in output_matrices, nothing in them now.
Each state will represent a possible outcome of the measurement
Thus, output_matrices[0] is the matrix which we get when all measured
bits return 0. and output_matrices[1] is the matrix for only the 0th
bit being true

## _get_possible_outcomes#assign:bit_masks {lead}
Bitmasks will help sort how to determine possible outcomes.
When the bit mask is and-ed with a matrix-index,
it will determine which state that index belongs to

## _get_possible_outcomes#for:i in range(2**nqubits) {lead}
Make possible outcome states

## _get_possible_outcomes#for:i in range(2**nqubits)/assign:trueness {trail}
This tells us to which output_matrix this value belongs

## _get_possible_outcomes#for:i in range(2**nqubits)/for:j in range(len(bit_masks)) {lead}
Find trueness

## _get_possible_outcomes#for:i in range(2**nqubits)/assign:output_matrices[trueness][i] {lead}
Put the value in the correct output matrix

## measure_all_oneshot {doc}
Perform a oneshot ensemble measurement on all qubits.

    A oneshot measurement is equivalent to performing a measurement on a
    quantum system. This type of measurement does not return the probabilities
    like an ensemble measurement does, but rather returns *one* of the
    possible resulting states. The exact state that is returned is determined
    by picking a state randomly according to the ensemble probabilities.

    Parameters
    ----------
    qubits : Qubit
        The qubit to measure.  This can be any Qubit or a linear combination
        of them.
    format : str
        The format of the intermediate matrices to use. Possible values are
        ('sympy','numpy','scipy.sparse'). Currently only 'sympy' is
        implemented.

    Returns
    -------
    result : Qubit
        The qubit that the system collapsed to upon measurement.
    
