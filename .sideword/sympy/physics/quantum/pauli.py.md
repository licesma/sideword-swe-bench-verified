---
style: plain
---

## <module> {doc}
Pauli operators and states

## SigmaOpBase {doc}
Pauli sigma operator, base class

## SigmaZKet {doc}
Ket for a two-level system quantum system.

    Parameters
    ==========

    n : Number
        The state number (0 or 1).

    

## SigmaZBra {doc}
Bra for a two-level quantum system.

    Parameters
    ==========

    n : Number
        The state number (0 or 1).

    

## _qsimplify_pauli_product {doc}

    Internal helper function for simplifying products of Pauli operators.
    

## _qsimplify_pauli_product#if:a.name != b.name/if:a.name < b.name {lead}
Pauli matrices with different labels commute; sort by name

## _qsimplify_pauli_product#if:a.name != b.name/elif:isinstance(a, SigmaMinus)/if:isinstance(b, SigmaZ)/return {lead}
(SigmaX(a.name) - I * SigmaY(a.name))/2

## _qsimplify_pauli_product#if:a.name != b.name/elif:isinstance(a, SigmaPlus)/if:isinstance(b, SigmaZ)/return {lead}
-(SigmaX(a.name) + I * SigmaY(a.name))/2
