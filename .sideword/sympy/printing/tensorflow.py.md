---
style: plain
---

## TensorflowPrinter {doc}

    Tensorflow printer which handles vectorized piecewise functions,
    logical operators, max/min, and relational operators.
    

## TensorflowPrinter.mapping#key:sympy.MatAdd {lead}
Matrices

## TensorflowPrinter._print_Not {lead}
TODO: a better class structure would avoid this mess:

## TensorflowPrinter._print_Assignment#return {lead}
TODO: is this necessary?

## TensorflowPrinter._print_CodeBlock#assign:ret {lead}
TODO: is this necessary?

## TensorflowPrinter._print_CodegenArrayDiagonal#if:len(diagonal_indices) > 1/raise:NotImplementedError {lead}
TODO: this should be handled in sympy.codegen.array_utils,
possibly by creating the possibility of unfolding the
CodegenArrayDiagonal object into nested ones. Same reasoning for
the array contraction.
