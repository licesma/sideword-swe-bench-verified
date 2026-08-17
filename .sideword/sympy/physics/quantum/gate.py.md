---
style: numpy
---

## <module> {doc}
An implementation of gates that act on qubits.

Gates are unitary operators that act on the space of qubits.

Medium Term Todo:

* Optimize Gate._apply_operators_Qubit to remove the creation of many
  intermediate Qubit objects.
* Add commutation relationships to all operators and use this in gate_sort.
* Fix gate_sort and gate_simp.
* Get multi-target UGates plotting properly.
* Get UGate to work with either sympy/numpy matrices and output either
  format. This should also use the matrix slots.


## __all__#item:'CNOT' {lead}
Aliased gate names

## _normalized {lead}
-----------------------------------------------------------------------------
Gate Super-Classes
-----------------------------------------------------------------------------

## normalized {doc}
Set flag controlling normalization of Hadamard gates by `1/\sqrt{2}`.

    This is a global setting that can be used to simplify the look of various
    expressions, by leaving off the leading `1/\sqrt{2}` of the Hadamard gate.

    Parameters
    ----------
    normalize : bool
        Should the Hadamard gate include the `1/\sqrt{2}` normalization factor?
        When True, the Hadamard gate will have the `1/\sqrt{2}`. When False, the
        Hadamard gate will not have this factor.
    

## _validate_targets_controls#for:bit in tandc {lead}
Check for integers

## _validate_targets_controls#if:len(list(set(tandc))) != len(tandc) {lead}
Detect duplicates

## Gate {doc}
Non-controlled unitary gate operator that acts on qubits.

    This is a general abstract gate that needs to be subclassed to do anything
    useful.

    Parameters
    ----------
    label : tuple, int
        A list of the target qubits (as ints) that the gate will apply to.

    Examples
    ========


    

## Gate._eval_args#decorator:classmethod {lead}
-------------------------------------------------------------------------
Initialization/creation
-------------------------------------------------------------------------

## Gate._eval_hilbert_space {doc}
This returns the smallest possible Hilbert space.

## Gate.nqubits#decorator:property {lead}
-------------------------------------------------------------------------
Properties
-------------------------------------------------------------------------

## Gate.nqubits {doc}
The total number of qubits this gate acts on.

        For controlled gate subclasses this includes both target and control
        qubits, so that, for examples the CNOT gate acts on 2 qubits.
        

## Gate.min_qubits {doc}
The minimum number of qubits this gate needs to act on.

## Gate.targets {doc}
A tuple of target qubits.

## Gate.get_target_matrix {lead}
-------------------------------------------------------------------------
Gate methods
-------------------------------------------------------------------------

## Gate.get_target_matrix {doc}
The matrix represenation of the target part of the gate.

        Parameters
        ----------
        format : str
            The format string ('sympy','numpy', etc.)
        

## Gate._apply_operator_IntQubit {lead}
-------------------------------------------------------------------------
Apply
-------------------------------------------------------------------------

## Gate._apply_operator_IntQubit {doc}
Redirect an apply from IntQubit to Qubit

## Gate._apply_operator_Qubit {doc}
Apply this gate to a Qubit.

## Gate._apply_operator_Qubit#if:qubits.nqubits < self.min_qubits {lead}
Check number of qubits this gate acts on.

## Gate._apply_operator_Qubit#if:isinstance(self, CGate) {lead}
If the controls are not met, just return

## Gate._apply_operator_Qubit#assign:column_index {lead}
Find which column of the target matrix this applies to.

## Gate._apply_operator_Qubit#assign:result {lead}
Now apply each column element to the qubit.

## Gate._apply_operator_Qubit#for:index in range(column.rows)/assign:new_qubit {lead}
TODO: This can be optimized to reduce the number of Qubit
creations. We should simply manipulate the raw list of qubit
values and then build the new Qubit object once.
Make a copy of the incoming qubits.

## Gate._apply_operator_Qubit#for:index in range(column.rows)/for:bit, target in enumerate(targets) {lead}
Flip the bits that need to be flipped.

## Gate._apply_operator_Qubit#for:index in range(column.rows)/assign:result {lead}
The value in that row and column times the flipped-bit qubit
is the result for that part.

## Gate._represent_default_basis {lead}
-------------------------------------------------------------------------
Represent
-------------------------------------------------------------------------

## Gate._represent_ZGate#if:nqubits < self.min_qubits {lead}
Make sure we have enough qubits for the gate.

## Gate._sympystr {lead}
-------------------------------------------------------------------------
Print methods
-------------------------------------------------------------------------

## CGate {doc}
A general unitary gate with control qubits.

    A general control gate applies a target gate to a set of targets if all
    of the control qubits have a particular values (set by
    ``CGate.control_value``).

    Parameters
    ----------
    label : tuple
        The label in this case has the form (controls, gate), where controls
        is a tuple/list of control qubits (as ints) and gate is a ``Gate``
        instance that is the target operator.

    Examples
    ========

    

## CGate.control_value {lead}
The values this class controls for.

## CGate._eval_args#decorator:classmethod {lead}
-------------------------------------------------------------------------
Initialization
-------------------------------------------------------------------------

## CGate._eval_args#assign:controls~1 {lead}
_eval_args has the right logic for the controls argument.

## CGate._eval_hilbert_space {doc}
This returns the smallest possible Hilbert space.

## CGate.nqubits#decorator:property {lead}
-------------------------------------------------------------------------
Properties
-------------------------------------------------------------------------

## CGate.nqubits {doc}
The total number of qubits this gate acts on.

        For controlled gate subclasses this includes both target and control
        qubits, so that, for examples the CNOT gate acts on 2 qubits.
        

## CGate.min_qubits {doc}
The minimum number of qubits this gate needs to act on.

## CGate.targets {doc}
A tuple of target qubits.

## CGate.controls {doc}
A tuple of control qubits.

## CGate.gate {doc}
The non-controlled gate that will be applied to the targets.

## CGate.get_target_matrix {lead}
-------------------------------------------------------------------------
Gate methods
-------------------------------------------------------------------------

## CGate.eval_controls {doc}
Return True/False to indicate if the controls are satisfied.

## CGate.decompose {doc}
Decompose the controlled gate into CNOT and single qubits gates.

## CGate._print_label {lead}
-------------------------------------------------------------------------
Print methods
-------------------------------------------------------------------------

## CGate.plot_gate {doc}

        Plot the controlled gate. If *simplify_cgate* is true, simplify
        C-X and C-Z gates into their more familiar forms.
        

## CGate._eval_dagger {lead}
-------------------------------------------------------------------------
Miscellaneous
-------------------------------------------------------------------------

## CGateS {doc}
Version of CGate that allows gate simplifications.
    I.e. cnot looks like an oplus, cphase has dots, etc.
    

## UGate {doc}
General gate specified by a set of targets and a target matrix.

    Parameters
    ----------
    label : tuple
        A tuple of the form (targets, U), where targets is a tuple of the
        target qubits and U is a unitary matrix with dimension of
        len(targets).
    

## UGate._eval_args#decorator:classmethod {lead}
-------------------------------------------------------------------------
Initialization
-------------------------------------------------------------------------

## UGate._eval_args#assign:mat~2 {lead}
make sure this matrix is of a Basic type

## UGate._eval_hilbert_space {doc}
This returns the smallest possible Hilbert space.

## UGate.targets#decorator:property {lead}
-------------------------------------------------------------------------
Properties
-------------------------------------------------------------------------

## UGate.targets {doc}
A tuple of target qubits.

## UGate.get_target_matrix {lead}
-------------------------------------------------------------------------
Gate methods
-------------------------------------------------------------------------

## UGate.get_target_matrix {doc}
The matrix rep. of the target part of the gate.

        Parameters
        ----------
        format : str
            The format string ('sympy','numpy', etc.)
        

## UGate._pretty {lead}
-------------------------------------------------------------------------
Print methods
-------------------------------------------------------------------------

## OneQubitGate {doc}
A single qubit unitary gate base class.

## TwoQubitGate {doc}
A two qubit unitary gate base class.

## IdentityGate {lead}
-----------------------------------------------------------------------------
Single Qubit Gates
-----------------------------------------------------------------------------

## IdentityGate {doc}
The single qubit identity gate.

    Parameters
    ----------
    target : int
        The target qubit this gate will apply to.

    Examples
    ========

    

## XGate {doc}
The single qubit X, or NOT, gate.

    Parameters
    ----------
    target : int
        The target qubit this gate will apply to.

    Examples
    ========

    

## YGate {doc}
The single qubit Y gate.

    Parameters
    ----------
    target : int
        The target qubit this gate will apply to.

    Examples
    ========

    

## ZGate {doc}
The single qubit Z gate.

    Parameters
    ----------
    target : int
        The target qubit this gate will apply to.

    Examples
    ========

    

## PhaseGate {doc}
The single qubit phase, or S, gate.

    This gate rotates the phase of the state by pi/2 if the state is ``|1>`` and
    does nothing if the state is ``|0>``.

    Parameters
    ----------
    target : int
        The target qubit this gate will apply to.

    Examples
    ========

    

## TGate {doc}
The single qubit pi/8 gate.

    This gate rotates the phase of the state by pi/4 if the state is ``|1>`` and
    does nothing if the state is ``|0>``.

    Parameters
    ----------
    target : int
        The target qubit this gate will apply to.

    Examples
    ========

    

## H {lead}
Aliases for gate names.

## CNotGate {lead}
-----------------------------------------------------------------------------
2 Qubit Gates
-----------------------------------------------------------------------------

## CNotGate._eval_args#decorator:classmethod {lead}
-------------------------------------------------------------------------
Initialization
-------------------------------------------------------------------------

## CNotGate._eval_hilbert_space {doc}
This returns the smallest possible Hilbert space.

## CNotGate.min_qubits#decorator:property {lead}
-------------------------------------------------------------------------
Properties
-------------------------------------------------------------------------

## CNotGate.min_qubits {doc}
The minimum number of qubits this gate needs to act on.

## CNotGate.targets {doc}
A tuple of target qubits.

## CNotGate.controls {doc}
A tuple of control qubits.

## CNotGate.gate {doc}
The non-controlled gate that will be applied to the targets.

## CNotGate._print_label {lead~1}
-------------------------------------------------------------------------
Properties
-------------------------------------------------------------------------

## CNotGate._print_label {lead~2}
The default printing of Gate works better than those of CGate, so we
go around the overridden methods in CGate.

## CNotGate._eval_commutator_ZGate {lead}
-------------------------------------------------------------------------
Commutator/AntiCommutator
-------------------------------------------------------------------------

## CNotGate._eval_commutator_ZGate {doc}
[CNOT(i, j), Z(i)] == 0.

## CNotGate._eval_commutator_TGate {doc}
[CNOT(i, j), T(i)] == 0.

## CNotGate._eval_commutator_PhaseGate {doc}
[CNOT(i, j), S(i)] == 0.

## CNotGate._eval_commutator_XGate {doc}
[CNOT(i, j), X(j)] == 0.

## CNotGate._eval_commutator_CNotGate {doc}
[CNOT(i, j), CNOT(i,k)] == 0.

## SwapGate {doc}
Two qubit SWAP gate.

    This gate swap the values of the two qubits.

    Parameters
    ----------
    label : tuple
        A tuple of the form (target1, target2).

    Examples
    ========

    

## SwapGate.decompose {doc}
Decompose the SWAP gate into CNOT gates.

## SwapGate._represent_ZGate {doc}
Represent the SWAP gate in the computational basis.

        The following representation is used to compute this:

        SWAP = |1><1|x|1><1| + |0><0|x|0><0| + |1><0|x|0><1| + |0><1|x|1><0|
        

## CNOT {lead}
Aliases for gate names.

## represent_zbasis {lead}
-----------------------------------------------------------------------------
Represent
-----------------------------------------------------------------------------

## represent_zbasis {doc}
Represent a gate with controls, targets and target_matrix.

    This function does the low-level work of representing gates as matrices
    in the standard computational basis (ZGate). Currently, we support two
    main cases:

    1. One target qubit and no control qubits.
    2. One target qubits and multiple control qubits.

    For the base of multiple controls, we use the following expression [1]:

    1_{2**n} + (|1><1|)^{(n-1)} x (target-matrix - 1_{2})

    Parameters
    ----------
    controls : list, tuple
        A sequence of control qubits.
    targets : list, tuple
        A sequence of target qubits.
    target_matrix : sympy.Matrix, numpy.matrix, scipy.sparse
        The matrix form of the transformation to be performed on the target
        qubits.  The format of this matrix must match that passed into
        the `format` argument.
    nqubits : int
        The total number of qubits used for the representation.
    format : str
        The format of the final matrix ('sympy', 'numpy', 'scipy.sparse').

    Examples
    ========

    References
    ----------
    [1] http://www.johnlapeyre.com/qinf/qinf_html/node6.html.
    

## represent_zbasis#assign:op11 {lead}
This checks for the format as well.

## represent_zbasis#if:len(controls) == 0 and len(targets) == 1 {lead}
Plain single qubit case

## represent_zbasis#if:len(controls) == 0 and len(targets) == 1/if:bit != nqubits - 1 {lead}
Fill product with [I1,Gate,I2] such that the unitaries,
I, cause the gate to be applied to the correct Qubit

## represent_zbasis#if:len(controls) == 0 and len(targets) == 1/elif:len(targets) == 1 and len(controls) >= 1 {lead}
Single target, multiple controls.

## represent_zbasis#if:len(controls) == 0 and len(targets) == 1/elif:len(targets) == 1 and len(controls) >= 1/assign:product2 {lead}
Build the non-trivial part.

## represent_zbasis#if:len(controls) == 0 and len(targets) == 1/else {lead}
Multi-target, multi-control is not yet implemented.

## gate_simp {lead}
-----------------------------------------------------------------------------
Gate manipulation functions.
-----------------------------------------------------------------------------

## gate_simp {doc}
Simplifies gates symbolically

    It first sorts gates using gate_sort. It then applies basic
    simplification rules to the circuit, e.g., XGate**2 = Identity
    

## gate_simp#assign:circuit {lead}
Bubble sort out gates that commute.

## gate_simp#if:isinstance(circuit, Add) {lead}
Do simplifications by subing a simplification into the first element
which can be simplified. We recursively call gate_simp with new circuit
as input more simplifications exist.

## gate_simp#for:i in range(len(circuit_args)) {lead}
Iterate through each element in circuit, simplify if possible.

## gate_simp#for:i in range(len(circuit_args))/if:isinstance(circuit_args[i], Pow) {lead}
H,X,Y or Z squared is 1.
T**2 = S, S**2 = Z

## gate_simp#for:i in range(len(circuit_args))/if:isinstance(circuit_args[i], Pow)/if:isinstance(circuit_args[i].base, (HadamardGate, XGate, YGate, ZGate)) and isinstance(circuit_args[i].exp, Number)/assign:newargs {lead}
Build a new circuit taking replacing the
H,X,Y,Z squared with one.

## gate_simp#for:i in range(len(circuit_args))/if:isinstance(circuit_args[i], Pow)/if:isinstance(circuit_args[i].base, (HadamardGate, XGate, YGate, ZGate)) and isinstance(circuit_args[i].exp, Number)/assign:circuit {lead}
Recursively simplify the new circuit.

## gate_simp#for:i in range(len(circuit_args))/if:isinstance(circuit_args[i], Pow)/if:isinstance(circuit_args[i].base, (HadamardGate, XGate, YGate, ZGate)) and isinstance(circuit_args[i].exp, Number)/elif:isinstance(circuit_args[i].base, PhaseGate)/assign:newargs~1 {lead}
Build a new circuit taking old circuit but splicing
in simplification.

## gate_simp#for:i in range(len(circuit_args))/if:isinstance(circuit_args[i], Pow)/if:isinstance(circuit_args[i].base, (HadamardGate, XGate, YGate, ZGate)) and isinstance(circuit_args[i].exp, Number)/elif:isinstance(circuit_args[i].base, PhaseGate)/assign:newargs~2 {lead}
Replace PhaseGate**2 with ZGate.

## gate_simp#for:i in range(len(circuit_args))/if:isinstance(circuit_args[i], Pow)/if:isinstance(circuit_args[i].base, (HadamardGate, XGate, YGate, ZGate)) and isinstance(circuit_args[i].exp, Number)/elif:isinstance(circuit_args[i].base, PhaseGate)/assign:newargs~3 {lead}
Append the last elements.

## gate_simp#for:i in range(len(circuit_args))/if:isinstance(circuit_args[i], Pow)/if:isinstance(circuit_args[i].base, (HadamardGate, XGate, YGate, ZGate)) and isinstance(circuit_args[i].exp, Number)/elif:isinstance(circuit_args[i].base, PhaseGate)/assign:circuit {lead}
Recursively simplify the new circuit.

## gate_simp#for:i in range(len(circuit_args))/if:isinstance(circuit_args[i], Pow)/if:isinstance(circuit_args[i].base, (HadamardGate, XGate, YGate, ZGate)) and isinstance(circuit_args[i].exp, Number)/elif:isinstance(circuit_args[i].base, TGate)/assign:newargs~1 {lead}
Build a new circuit taking all the old elements.

## gate_simp#for:i in range(len(circuit_args))/if:isinstance(circuit_args[i], Pow)/if:isinstance(circuit_args[i].base, (HadamardGate, XGate, YGate, ZGate)) and isinstance(circuit_args[i].exp, Number)/elif:isinstance(circuit_args[i].base, TGate)/assign:newargs~2 {lead}
Put an Phasegate in place of any TGate**2.

## gate_simp#for:i in range(len(circuit_args))/if:isinstance(circuit_args[i], Pow)/if:isinstance(circuit_args[i].base, (HadamardGate, XGate, YGate, ZGate)) and isinstance(circuit_args[i].exp, Number)/elif:isinstance(circuit_args[i].base, TGate)/assign:newargs~3 {lead}
Append the last elements.

## gate_simp#for:i in range(len(circuit_args))/if:isinstance(circuit_args[i], Pow)/if:isinstance(circuit_args[i].base, (HadamardGate, XGate, YGate, ZGate)) and isinstance(circuit_args[i].exp, Number)/elif:isinstance(circuit_args[i].base, TGate)/assign:circuit {lead}
Recursively simplify the new circuit.

## gate_sort {doc}
Sorts the gates while keeping track of commutation relations

    This function uses a bubble sort to rearrange the order of gate
    application. Keeps track of Quantum computations special commutation
    relations (e.g. things that apply to the same Qubit do not commute with
    each other)

    circuit is the Mul of gates that are to be sorted.
    

## gate_sort#if:isinstance(circuit, Add) {lead}
Make sure we have an Add or Mul.

## gate_sort#while:changes/for:i in range(len(circ_array) - 1)/if:isinstance(circ_array[i], (Gate, Pow)) and isinstance(circ_array[i + 1], (Gate, Pow)) {lead}
Go through each element and switch ones that are in wrong order

## gate_sort#while:changes/for:i in range(len(circ_array) - 1)/if:isinstance(circ_array[i], (Gate, Pow)) and isinstance(circ_array[i + 1], (Gate, Pow))/assign:first_base, first_exp {lead}
If we have a Pow object, look at only the base

## gate_sort#while:changes/for:i in range(len(circ_array) - 1)/if:isinstance(circ_array[i], (Gate, Pow)) and isinstance(circ_array[i + 1], (Gate, Pow))/if:first_base.compare(second_base) > 0 {lead}
Use SymPy's hash based sorting. This is not mathematical
sorting, but is rather based on comparing hashes of objects.
See Basic.compare for details.

## random_circuit {lead}
-----------------------------------------------------------------------------
Utility functions
-----------------------------------------------------------------------------

## random_circuit {doc}
Return a random circuit of ngates and nqubits.

    This uses an equally weighted sample of (X, Y, Z, S, T, H, CNOT, SWAP)
    gates.

    Parameters
    ----------
    ngates : int
        The number of gates in the circuit.
    nqubits : int
        The number of qubits in the circuit.
    gate_space : tuple
        A tuple of the gate classes that will be used in the circuit.
        Repeating gate classes multiple times in this tuple will increase
        the frequency they appear in the random circuit.
    

## zx_basis_transform {doc}
Transformation matrix from Z to X basis.

## zy_basis_transform {doc}
Transformation matrix from Z to Y basis.
