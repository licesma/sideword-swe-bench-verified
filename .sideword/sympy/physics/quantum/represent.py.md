---
style: plain
---

## <module> {doc}
Logic for representing operators in state in various bases.

TODO:

* Get represent working with continuous hilbert spaces.
* Document default basis functionality.


## _sympy_to_scalar {lead}
-----------------------------------------------------------------------------
Represent
-----------------------------------------------------------------------------

## _sympy_to_scalar {doc}
Convert from a SymPy scalar to a Python scalar.

## represent#if:isinstance(expr, QExpr) and not isinstance(expr, OuterProduct)/try/except:NotImplementedError/assign:options['replace_none'] {lead}
If no _represent_FOO method exists, map to the
appropriate basis state and try
the other methods of representation

## represent#if:isinstance(expr, QExpr) and not isinstance(expr, OuterProduct)/elif:isinstance(expr, Add)/for:args in expr.args[1:]/assign:result {lead}
scipy.sparse doesn't support += so we use plain = here.

## represent#if:isinstance(expr, QExpr) and not isinstance(expr, OuterProduct)/elif:isinstance(expr, Pow)/if:format == 'scipy.sparse' and exp < 0 {lead}
scipy.sparse doesn't support negative exponents
and warns when inverting a matrix in csr format.

## represent#if:isinstance(expr, QExpr) and not isinstance(expr, OuterProduct)/elif:not isinstance(expr, (Mul, OuterProduct))/if:format in ('numpy', 'scipy.sparse') {lead}
For numpy and scipy.sparse, we can only handle numerical prefactors.

## represent#for:arg in reversed(expr.args[:-1])/if:format == 'numpy' and isinstance(next_arg, np.ndarray)/assign:result {lead}
Must use np.matmult to "matrix multiply" two np.ndarray

## represent#assign:result~2 {lead}
All three matrix formats create 1 by 1 matrices when inner products of
vectors are taken. In these cases, we simply return a scalar.

## integrate_result#for:coord in coords/if:coord in result.free_symbols/assign:basis_op {lead}
TODO: Add support for sets of operators

## _make_default#try {lead}
XXX: Catching TypeError like this is a bad way of distinguishing
instances from classes. The logic using this function should be
rewritten somehow.
