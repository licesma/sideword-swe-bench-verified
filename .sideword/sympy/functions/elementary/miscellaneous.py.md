---
style: plain
---

## _minmax_as_Piecewise#import:sympy.functions.elementary.piecewise {lead}
helper for Min/Max rewrite as Piecewise

## IdentityFunction.__new__#assign:obj {lead}
construct "by hand" to avoid infinite loop

## sqrt {lead}
\##############################################################################
\############################ ROOT and SQUARE ROOT FUNCTION ###################
\##############################################################################

## sqrt#return {lead}
arg = sympify(arg) is handled by Pow

## MinMaxBase {lead}
\##############################################################################
\############################ MINIMUM and MAXIMUM #############################
\##############################################################################

## MinMaxBase.__new__#try {lead}
first standard filter, for cls.zero and cls.identity
also reshape Max(a, Max(b, c)) to Max(a, b, c)

## MinMaxBase.__new__#assign:args~2 {lead~1}
second filter
variant I: remove ones which can be removed
args = cls._collapse_arguments(set(_args), **assumptions)

## MinMaxBase.__new__#assign:args~2 {lead~2}
variant II: find local zeros

## MinMaxBase.__new__#if:not args~2/else/assign:_args {lead}
base creation
XXX should _args be made canonical with sorting?

## MinMaxBase._eval_simplify#assign:cls {lead}
simplify Min(foo, y, Max(foo, x)) to Min(foo, y)
Like And/Or, anything in common between the two
is cause to eliminate the opposite arg.

## MinMaxBase._new_args_filter {doc}

        Generator filtering args.

        first standard filter, for cls.zero and cls.identity.
        Also reshape Max(a, Max(b, c)) to Max(a, b, c),
        and check arguments for comparability
        

## MinMaxBase._new_args_filter#for:arg in arg_sequence/if:(not isinstance(arg, Expr)) or (arg.is_real is False) or (arg is S.ComplexInfinity) {lead}
pre-filter, checking comparability of arguments

## MinMaxBase._find_localzeros {doc}

        Sequentially allocate values to localzeros.

        When a value is identified as being more extreme than another member it
        replaces that member; if this is never true, then the value is simply
        appended to the localzeros.
        

## MinMaxBase._is_connected {doc}

        Check if x and y are connected somehow.
        

## MinMaxBase._is_connected#for:i in range(2)/assign:x {lead}
simplification can be expensive, so be conservative
in what is attempted

## MinMaxBase._eval_derivative#assign:i {lead}
f(x).diff(s) -> x.diff(s) * f.fdiff(1)(s)
