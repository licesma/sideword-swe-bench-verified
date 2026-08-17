---
style: plain
---

## <module> {doc}
Grover's algorithm and helper functions.

Todo:

* W gate construction (or perhaps -W gate based on Mermin's book)
* Generalize the algorithm for an unknown function that returns 1 on multiple
  qubit states, not just one.
* Implement _represent_ZGate in OracleGate


## OracleGate._eval_args#decorator:classmethod {lead}
-------------------------------------------------------------------------
Initialization/creation
-------------------------------------------------------------------------

## OracleGate._eval_args#if:len(args) != 2 {lead}
TODO: args[1] is not a subclass of Basic

## OracleGate._eval_hilbert_space {doc}
This returns the smallest possible Hilbert space.

## OracleGate.search_function#decorator:property {lead}
-------------------------------------------------------------------------
Properties
-------------------------------------------------------------------------

## OracleGate.search_function {doc}
The unknown function that helps find the sought after qubits.

## OracleGate.targets {doc}
A tuple of target qubits.

## OracleGate._apply_operator_Qubit {lead}
-------------------------------------------------------------------------
Apply
-------------------------------------------------------------------------

## OracleGate._apply_operator_Qubit {doc}
Apply this operator to a Qubit subclass.

        Parameters
        ==========

        qubits : Qubit
            The qubit subclass to apply this operator to.

        Returns
        =======

        state : Expr
            The resulting quantum state.
        

## OracleGate._apply_operator_Qubit#if:self.search_function(qubits) {lead}
If function returns 1 on qubits

## OracleGate._apply_operator_Qubit#if:qubits.nqubits != self.nqubits/raise:QuantumError {post}
return the negative of the qubits (flip the sign)

## OracleGate._represent_ZGate {lead}
-------------------------------------------------------------------------
Represent
-------------------------------------------------------------------------

## OracleGate._represent_ZGate {doc}

        Represent the OracleGate in the computational basis.
        

## OracleGate._represent_ZGate#assign:nbasis {trail}
compute it only once

## OracleGate._represent_ZGate#for:i in range(nbasis) {lead}
Flip the sign given the output of the oracle function

## WGate {doc}
General n qubit W Gate in Grover's algorithm.

    The gate performs the operation ``2|phi><phi| - 1`` on some qubits.
    ``|phi> = (tensor product of n Hadamards)*(|0> with n qubits)``

    Parameters
    ==========

    nqubits : int
        The number of qubits to operate on

    

## WGate.targets#decorator:property {lead}
-------------------------------------------------------------------------
Properties
-------------------------------------------------------------------------

## WGate._apply_operator_Qubit {lead}
-------------------------------------------------------------------------
Apply
-------------------------------------------------------------------------

## WGate._apply_operator_Qubit {doc}

        qubits: a set of qubits (Qubit)
        Returns: quantum object (quantum expression - QExpr)
        

## WGate._apply_operator_Qubit#assign:basis_states {lead}
See 'Quantum Computer Science' by David Mermin p.92 -> W|a> result
Return (2/(sqrt(2^n)))|phi> - |a> where |a> is the current basis
state and phi is the superposition of basis states (see function
create_computational_basis above)
