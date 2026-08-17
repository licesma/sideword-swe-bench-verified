---
style: plain
---

## _minmax_as_Piecewise#import:sympy.functions.elementary.piecewise {lead}
helper for Min/Max rewrite as Piecewise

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

## MinMaxBase.__new__#if:evaluate~1 {lead}
first standard filter, for cls.zero and cls.identity
also reshape Max(a, Max(b, c)) to Max(a, b, c)

## MinMaxBase.__new__#if:evaluate~2/assign:args~1 {lead}
remove redundant args that are easily identified

## MinMaxBase.__new__#if:evaluate~2/assign:args~2 {lead}
find local zeros

## MinMaxBase.__new__#assign:_args {lead}
base creation

## MinMaxBase._collapse_arguments#if:args[0].is_number {lead}
find global comparable max of Max and min of Min if a new
value is being introduced in these args at position 0 of
the ordered args

## MinMaxBase._collapse_arguments#if:args[0].is_number/if:cls == Min~1 {lead}
at the point when this function is called from __new__,
there may be more than one numeric arg present since
local zeros have not been handled yet, so look through
more than the first arg

## MinMaxBase._collapse_arguments#if:args[0].is_number/if:T is not None/for:i in range(len(args)) {lead}
remove numerical redundancy

## MinMaxBase._collapse_arguments.do {lead}
remove redundant symbolic args

## MinMaxBase._collapse_arguments.factor_minmax {lead}
factor out common elements as for
Min(Max(x, y), Max(x, z)) -> Max(x, Min(y, z))
and vice versa when swapping Min/Max -- do this only for the
easy case where all functions contain something in common;
trying to find some optimal subset of args to modify takes
too long

## MinMaxBase._collapse_arguments.factor_minmax#assign:arg_sets {lead}
Min(Max(x, y, z), Max(x, y, u, v)) -> {x,y}, ({z}, {u,v})

## MinMaxBase._collapse_arguments.factor_minmax#if:all(arg_sets_diff) {lead}
If any set is empty after removing common then all can be
discarded e.g. Min(Max(a, b, c), Max(a, b)) -> Max(a, b)

## MinMaxBase._new_args_filter {doc}

        Generator filtering args.

        first standard filter, for cls.zero and cls.identity.
        Also reshape Max(a, Max(b, c)) to Max(a, b, c),
        and check arguments for comparability
        

## MinMaxBase._new_args_filter#for:arg in arg_sequence/if:not isinstance(arg, Expr) or arg.is_extended_real is False or ( arg.is_number and not arg.is_comparable) {lead}
pre-filter, checking comparability of arguments

## MinMaxBase._find_localzeros {doc}

        Sequentially allocate values to localzeros.

        When a value is identified as being more extreme than another member it
        replaces that member; if this is never true, then the value is simply
        appended to the localzeros.
        

## MinMaxBase._is_connected {doc}

        Check if x and y are connected somehow.
        

## MinMaxBase._is_connected#for:i in range(2)/for:op in "><"/for:j in range(2)/try/except:TypeError/return {trail}
non-real arg

## MinMaxBase._is_connected#for:i in range(2)/for:op in "><"/assign:x, y/item:y {trail}
run next pass with reversed order relative to start

## MinMaxBase._is_connected#for:i in range(2)/assign:x {lead}
simplification can be expensive, so be conservative
in what is attempted

## MinMaxBase._eval_derivative#assign:i {lead}
f(x).diff(s) -> x.diff(s) * f.fdiff(1)(s)

## Rem.eval.doit {doc}
 the function remainder if both p,q are numbers
                and q is not zero
            
