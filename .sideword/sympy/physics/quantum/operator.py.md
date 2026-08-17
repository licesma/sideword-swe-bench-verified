---
style: plain
---

## <module> {doc}
Quantum mechanical operators.

TODO:

* Fix early 0 in apply_operators.
* Debug and test apply_operators.
* Get cse working with classes in this file.
* Doctests and documentation of special methods for InnerProduct, Commutator,
  AntiCommutator, represent, apply_operators.


## Operator {lead}
-----------------------------------------------------------------------------
Operators and outer products
-----------------------------------------------------------------------------

## Operator._label_separator {lead}
-------------------------------------------------------------------------
Printing
-------------------------------------------------------------------------

## Operator._eval_commutator {lead}
-------------------------------------------------------------------------
_eval_* methods
-------------------------------------------------------------------------

## Operator._eval_commutator {doc}
Evaluate [self, other] if known, return None if not known.

## Operator._eval_anticommutator {doc}
Evaluate [self, other] if known.

## Operator._apply_operator {lead}
-------------------------------------------------------------------------
Operator application
-------------------------------------------------------------------------

## OuterProduct.__new__#if:isinstance(ket_expr, (KetBase, Mul)) and isinstance(bra_expr, (BraBase, Mul))/assign:obj {lead}
TODO: make sure the hilbert spaces of the bra and ket are
compatible

## OuterProduct.ket {doc}
Return the ket on the left side of the outer product.

## OuterProduct.bra {doc}
Return the bra on the right side of the outer product.

## OuterProduct._eval_trace#param:self {post}
TODO if operands are tensorproducts this may be will be handled
differently.

## DifferentialOperator.free_symbols {doc}

        Return the free symbols of the expression.
        

## DifferentialOperator._print {lead}
-------------------------------------------------------------------------
Printing
-------------------------------------------------------------------------
