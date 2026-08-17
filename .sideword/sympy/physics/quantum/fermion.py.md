---
style: plain
---

## <module> {doc}
Fermionic quantum operators.

## FermionOp._eval_commutator_FermionOp#if:'independent' in hints and hints['independent']/return {lead}
[c, d] = 0

## FermionOp._eval_anticommutator_FermionOp#if:self.name == other.name/if:not self.is_annihilation and other.is_annihilation {lead}
{a^\dagger, a} = 1

## FermionOp._eval_anticommutator_FermionOp#if:self.name == other.name/elif:'independent' in hints and hints['independent']/return {lead}
{c, d} = 2 * c * d, because [c, d] = 0 for independent operators

## FermionOp._eval_anticommutator_BosonOp#return {lead}
because fermions and bosons commute

## FermionFockKet {doc}
Fock state ket for a fermionic mode.

    Parameters
    ==========

    n : Number
        The Fock state number.

    

## FermionFockBra {doc}
Fock state bra for a fermionic mode.

    Parameters
    ==========

    n : Number
        The Fock state number.

    
