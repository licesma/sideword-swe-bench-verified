---
style: plain
---

## <module> {doc}
Primitive circuit operations on quantum circuits.

## kmp_table {doc}
Build the 'partial match' table of the Knuth-Morris-Pratt algorithm.

    Note: This is applicable to strings or
    quantum circuits represented as tuples.
    

## kmp_table#assign:pos {lead}
Current position in subcircuit

## kmp_table#assign:cnd {lead}
Beginning position of candidate substring that
may reappear later in word

## kmp_table#assign:table {lead}
The 'partial match' table that helps one determine
the next location to start substring search

## find_subcircuit#assign:pos {lead}
Location in circuit

## find_subcircuit#assign:index {lead}
Location in the subcircuit

## find_subcircuit#assign:table {lead}
'Partial match' table

## replace_subcircuit#assign:loc {lead}
Look for the subcircuit starting at pos

## replace_subcircuit#if:loc > -1 {lead}
If subcircuit was found

## replace_subcircuit#if:loc > -1/assign:left {lead}
Get the gates to the left of subcircuit

## replace_subcircuit#if:loc > -1/assign:right {lead}
Get the gates to the right of subcircuit

## replace_subcircuit#if:loc > -1/assign:circuit {lead}
Recombine the left and right side gates into a circuit

## convert_to_symbolic_indices {doc}
Returns the circuit with symbolic indices and the
    dictionary mapping symbolic indices to real indices.

    The mapping is 1 to 1 and onto (bijective).

    Parameters
    ==========

    seq : tuple, Gate/Integer/tuple or Mul
        A tuple of Gate, Integer, or tuple objects, or a Mul
    start : Symbol
        An optional starting symbolic index
    gen : object
        An optional numbered symbol generator
    qubit_map : dict
        An existing mapping of symbolic indices to real indices

    All symbolic indices have the format 'i#', where # is
    some number >= 0.
    

## convert_to_symbolic_indices#assign:index_gen {lead}
A numbered symbol generator

## convert_to_symbolic_indices#assign:ndx_map~1 {lead}
keys are symbolic indices; values are real indices

## convert_to_symbolic_indices#assign:inv_map {lead}
keys are real indices; keys are symbolic indices

## convert_to_symbolic_indices#for:item in seq/if:isinstance(item, Gate)~1 {lead}
Nested items, so recurse

## convert_to_real_indices#for:item in seq/if:isinstance(item, Gate)~1 {lead}
Nested items, so recurse

## random_reduce {doc}
Shorten the length of a quantum circuit.

    Explanation
    ===========

    random_reduce looks for circuit identities in circuit, randomly chooses
    one to remove, and returns a shorter yet equivalent circuit.  If no
    identities are found, the same circuit is returned.

    Parameters
    ==========

    circuit : Gate tuple of Mul
        A tuple of Gates representing a quantum circuit
    gate_ids : list, GateIdentity
        List of gate identities to find in circuit
    seed : int or list
        seed used for _randrange; to override the random selection, provide a
        list of integers: the elements of gate_ids will be tested in the order
        given by the list

    

## random_reduce#assign:randrange {lead}
Create the random integer generator with the seed

## random_reduce#while:ids {lead}
Look for an identity in the circuit

## random_reduce#while:ids/else/return {lead}
no identity was found

## random_reduce#return {lead}
return circuit with the identity removed

## random_insert {doc}
Insert a circuit into another quantum circuit.

    Explanation
    ===========

    random_insert randomly chooses a location in the circuit to insert
    a randomly selected circuit from amongst the given choices.

    Parameters
    ==========

    circuit : Gate tuple or Mul
        A tuple or Mul of Gates representing a quantum circuit
    choices : list
        Set of circuit choices
    seed : int or list
        seed used for _randrange; to override the random selections, give
        a list two integers, [i, j] where i is the circuit location where
        choice[j] will be inserted.

    Notes
    =====

    Indices for insertion should be [0, n] if n is the length of the
    circuit.
    

## random_insert#assign:randrange {lead}
get the location in the circuit and the element to insert from choices

## flatten_ids {lead}
Flatten the GateIdentity objects (with gate rules) into one single list
