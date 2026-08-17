---
style: plain
---

## <module> {doc}
Bosonic quantum operators.

## BosonOp._eval_commutator_BosonOp#if:self.name == other.name/if:not self.is_annihilation and other.is_annihilation {lead}
[a^\dagger, a] = -1

## BosonOp._eval_commutator_BosonOp#if:self.name == other.name/elif:'independent' in hints and hints['independent']/return {lead}
[a, b] = 0

## BosonOp._eval_anticommutator_BosonOp#if:'independent' in hints and hints['independent']/return {lead}
{a, b} = 2 * a * b, because [a, b] = 0

## BosonFockKet {doc}
Fock state ket for a bosonic mode.

    Parameters
    ==========

    n : Number
        The Fock state number.

    

## BosonFockBra {doc}
Fock state bra for a bosonic mode.

    Parameters
    ==========

    n : Number
        The Fock state number.

    

## BosonCoherentKet {doc}
Coherent state ket for a bosonic mode.

    Parameters
    ==========

    alpha : Number, Symbol
        The complex amplitude of the coherent state.

    

## BosonCoherentBra {doc}
Coherent state bra for a bosonic mode.

    Parameters
    ==========

    alpha : Number, Symbol
        The complex amplitude of the coherent state.

    
