---
style: plain
---

## _getnargs_old#if:evalargspec.varargs/else/assign:evalargs {trail}
subtract 1 for cls

## _getnargs_old#if:evalargspec.varargs/else/if:evalargspec.defaults/return {lead}
if there are default args then they are optional; the
fewest args will occur when all defaults are used and
the most when none are used (i.e. all args are given)

## FunctionClass {doc}

    Base class for function classes. FunctionClass is a subclass of type.

    Use Function('<function name>' [ , signature ]) to create
    undefined function classes.
    

## FunctionClass.__init__#assign:nargs {lead}
honor kwarg value or class-defined value before using
the number of arguments in the eval function (if present)

## FunctionClass.__init__#if:is_sequence(nargs) {lead}
Canonicalize nargs here; change to set in nargs.

## FunctionClass.__signature__ {doc}

        Allow Python 3's inspect.signature to give a useful signature for
        Function subclasses.
        

## FunctionClass.__signature__#try {lead}
Python 3 only, but backports (like the one in IPython) still might
call this.

## FunctionClass.__signature__#return {lead}
TODO: Look at nargs

## FunctionClass.nargs#return {lead}
XXX it would be nice to handle this in __init__ but there are import
problems with trying to import FiniteSet there

## Application {doc}

    Base class for applied functions.

    Instances of Application represent the result of applying an application of
    any type to any object.
    

## Application.__new__#call:options.pop {lead}
WildFunction (and anything else like it) may have nargs defined
and we throw that value away here

## Application.__new__#try {lead}
make nargs uniform here

## Application.__new__#try/if:is_sequence(obj.nargs) {lead}
things passing through here:
 - functions subclassed from Function (e.g. myfunc(1).nargs)
 - functions like cos(1).nargs
 - AppliedUndef with given nargs like Function('f', nargs=1)(1).nargs
Canonicalize nargs here

## Application.__new__#try/except:AttributeError/assign:nargs {lead}
things passing through here:
 - WildFunction('f').nargs
 - AppliedUndef with no nargs like Function('f')(1).nargs

## Application.__new__#try/except:AttributeError/assign:nargs {trail}
note the underscore here

## Application.__new__#assign:obj.nargs {lead}
convert to FiniteSet

## Application.eval {doc}

        Returns a canonical form of cls applied to arguments args.

        The eval() method is called when the class cls is about to be
        instantiated and it should return either some simplified instance
        (possible of some other class), or if the class cls should be
        unmodified, return None.

        Examples of eval() for the function "sign"
        ---------------------------------------------

        @classmethod
        def eval(cls, arg):
            if arg is S.NaN:
                return S.NaN
            if arg is S.Zero: return S.Zero
            if arg.is_positive: return S.One
            if arg.is_negative: return S.NegativeOne
            if isinstance(arg, Mul):
                coeff, terms = arg.as_coeff_Mul(rational=True)
                if coeff is not S.One:
                    return cls(coeff) * cls(terms)

        

## Function.__new__#if:cls is Function {lead}
Handle calls like Function('f')

## Function.__new__#if:n not in cls.nargs/assign:temp {lead}
XXX: exception message must be in exactly this format to
make it work with NumPy's functions like vectorize(). See,
for example, https://github.com/numpy/numpy/issues/1697.
The ideal solution would be just to attach metadata to
the exception and change NumPy to take advantage of this.

## Function._should_evalf {doc}

        Decide if the function should automatically evalf().

        By default (in this implementation), this happens if (and only if) the
        ARG is a floating point number.
        This function is used by __new__.

        Returns the precision to evalf to, or -1 if it shouldn't evalf.
        

## Function.is_commutative {doc}

        Returns whether the functon is commutative.
        

## Function._eval_evalf#assign:fname {lead}
Lookup mpmath function based on name

## Function._eval_evalf#try~2 {lead}
Convert all args to mpf or mpc
Convert the arguments to *higher* precision than requested for the
final result.
XXX + 5 is a guess, it is similar to what is used in evalf.py. Should
    we be more intelligent about it?

## Function._eval_evalf.bad#if:isinstance(m, mpf) {lead}
the precision of an mpf value is the last element
if that is 1 (and m[1] is not 1 which would indicate a
power of 2), then the eval failed; so check that none of
the arguments failed to compute to a finite precision.
Note: An mpc value has two parts, the re and imag tuple;
check each of those parts, too. Anything else is allowed to
pass

## Function._eval_evalf#try~2/if:any(bad(a) for a in args)/raise:ValueError {trail}
one or more args failed to compute with significance

## Function._eval_derivative#assign:i {lead}
f(x).diff(s) -> x.diff(s) * f.fdiff(1)(s)

## Function.as_base_exp {doc}

        Returns the method as the 2-tuple (base, exponent).
        

## Function._eval_aseries {doc}

        Compute an asymptotic expansion around args0, in terms of self.args.
        This function is only used internally by _eval_nseries and should not
        be called directly; derived classes can overwrite this to implement
        asymptotic expansions.
        

## Function._eval_nseries#if:any(t.is_finite is False for t in args0)/assign:a~1 {lead}
XXX could use t.as_leading_term(x) here but it's a little
slower

## Function._eval_nseries#if:any(t.is_finite is False for t in args0)/assign:a~2 {lead}
Careful: the argument goes to oo, but only logarithmically so. We
are supposed to do a power series expansion "around the
logarithmic term". e.g.
     f(1+x+log(x))
    -> f(1+logx) + x*f'(1+logx) + O(x**2)
where 'logx' is given in the argument

## Function._eval_nseries#if:self.func.nargs is S.Naturals0 or (self.func.nargs == FiniteSet(1) and args0[0]) or any(c > 1 for c in self.func.nargs)/if:e == e1/assign:term {lead}
for example when e = sin(x+1) or e = sin(cos(x))
let's try the general algorithm

## Function._eval_nseries#if:self.func.nargs is S.Naturals0 or (self.func.nargs == FiniteSet(1) and args0[0]) or any(c > 1 for c in self.func.nargs)/if:e == e1/for:i in range(n - 1)/if:subs is S.NaN/assign:subs {lead}
try to evaluate a limit if we have to

## Function._eval_nseries#assign:nterms {lead}
try to predict a number of terms needed

## Function.fdiff {doc}

        Returns the first derivative of the function.
        

## Function.fdiff#if:self.args[argindex - 1].is_Symbol/for:i in range(len(self.args))/if:self.args[argindex - 1] in self.args[i].free_symbols {lead}
See issue 8510

## Function.fdiff#assign:arg_dummy {lead}
See issue 4624 and issue 4719 and issue 5600

## Function._eval_as_leading_term {doc}
Stub that should be overridden by new Functions to return
        the first non-zero term in a series if ever an x-dependent
        argument whose leading term vanishes as x -> 0 might be encountered.
        See, for example, cos._eval_as_leading_term.
        

## Function._eval_as_leading_term#if:any(x in a.free_symbols and o.contains(a) for a in args)/raise:NotImplementedError {lead}
Whereas x and any finite number are contained in O(1, x),
expressions like 1/x are not. If any arg simplified to a
vanishing expression as x -> 0 (like x or x**2, but not
3, 1/x, etc...) then the _eval_as_leading_term is needed
to supply the first non-zero term of the series,

e.g. expression    leading term
     ----------    ------------
     cos(1/x)      cos(1/x)
     cos(cos(x))   cos(1)
     cos(x)        1        <- _eval_as_leading_term needed
     sin(x)        x        <- _eval_as_leading_term needed


## Function._sage_#if:func is None {lead}
In the case the function is not known in sage:

## Function._sage_#if:func is None/if:getattr(sympy, fname,None) is None/return {lead}
abstract function

## Function._sage_#if:func is None/if:getattr(sympy, fname,None) is None/else/raise:AttributeError {lead}
the function defined in sympy is not known in sage
this exception is catched in sage

## AppliedUndef {doc}

    Base class for expressions resulting from the application of an undefined
    function.
    

## UndefinedFunction {doc}

    The (meta)class of undefined functions.
    

## UndefinedFunction.__new__#call:__dict__.update~1 {lead}
Allow Function('f', real=True)

## UndefinedFunction.__new__#call:__dict__.update~2 {lead}
You can add other attributes, although they do have to be hashable
(but seriously, if you want to add anything other than assumptions,
just subclass Function)

## UndefinedFunction.__new__#call:__dict__.update~3 {lead}
Save these for __eq__

## UndefinedFunction.__new__#assign:__dict__['__module__'] {trail}
For pickling

## WildFunction.__init__#if:not isinstance(nargs, Set)/if:is_sequence(nargs) {lead}
Canonicalize nargs here.  See also FunctionClass.

## Derivative.__new__#if:not variables {lead}
There are no variables, we differentiate wrt all of the free symbols
in expr.

## Derivative.__new__#assign:variables {lead}
Standardize the variables by sympifying them and making appending a
count of 1 if there is only one variable: diff(e,x)->diff(e,x,1).

## Derivative.__new__#assign:variable_count {lead}
Split the list of variables into a list of the variables we are diff
wrt, where each element of the list has the form (s, count) where
s is the entity to diff wrt and count is the order of the
derivative.

## Derivative.__new__#while:i < len(variables) - 1 {trail}
process up to final Integer

## Derivative.__new__#while:i < len(variables) - 1/if:v._diff_wrt/if:count.is_Integer {lead}
We need to test the more specific case of count being an
Integer first.

## Derivative.__new__#while:i < len(variables) - 1/if:i == iwas {trail}
didn't get an update because of bad input

## Derivative.__new__#if:all_zero {lead}
We make a special case for 0th derivative, because there is no
good way to unambiguously print this.

## Derivative.__new__#assign:evaluate {lead}
Pop evaluate because it is not really an assumption and we will need
to track it carefully below.

## Derivative.__new__#if:evaluate and all(isinstance(sc[0], Symbol) for sc in variable_count) {lead}
Look for a quick exit if there are symbols that don't appear in
expression at all. Note, this cannnot check non-symbols like
functions and Derivatives as those can be created by intermediate
derivatives.

## Derivative.__new__#assign:variablegen {lead}
We make a generator so as to only generate a variable when necessary.
If a high order of derivative is requested and the expr becomes 0
after a few differentiations, then we won't need the other variables.

## Derivative.__new__#if:not (hasattr(expr, '_eval_derivative') and evaluate) and (not isinstance(expr, Derivative)) {lead}
If we can't compute the derivative of expr (but we wanted to) and
expr is itself not a Derivative, finish building an unevaluated
derivative class by calling Expr.__new__.

## Derivative.__new__#if:not (hasattr(expr, '_eval_derivative') and evaluate) and (not isinstance(expr, Derivative))/if:evaluate {lead}
If we wanted to evaluate, we sort the variables into standard
order for later comparisons. This is too aggressive if evaluate
is False, so we don't do it in that case.

## Derivative.__new__#if:not (hasattr(expr, '_eval_derivative') and evaluate) and (not isinstance(expr, Derivative))/if:evaluate/assign:variables {lead}
TODO: check if assumption of discontinuous derivatives exist

## Derivative.__new__#if:not (hasattr(expr, '_eval_derivative') and evaluate) and (not isinstance(expr, Derivative))/assign:obj {lead}
Here we *don't* need to reinject evaluate into assumptions
because we are done with it and it is not an assumption that
Expr knows about.

## Derivative.__new__#assign:unhandled_variables {lead}
Compute the derivative now by repeatedly calling the
_eval_derivative method of expr for each variable. When this method
returns None, the derivative couldn't be computed wrt that variable
and we save the variable for later.

## Derivative.__new__#assign:unhandled_non_symbol {lead}
Once we encouter a non_symbol that is unhandled, we stop taking
derivatives entirely. This is because derivatives wrt functions
don't commute with derivatives wrt symbols and we can't safely
continue.

## Derivative.__new__#assign:nderivs {trail}
how many derivatives were performed

## Derivative.__new__#for:v in variablegen/if:unhandled_non_symbol/else/if:not is_symbol~2/if:obj is not None/if:not old_v.is_symbol and obj.is_Derivative/assign:obj {lead}
Derivative evaluated at a point that is not a
symbol

## Derivative.__new__#if:unhandled_variables/else/if:isinstance(expr, Derivative) {lead}
We got a Derivative at the end of it all, and we rebuild it by
sorting its variables.

## Derivative._eval_derivative#if:v not in self.variables {lead}
If the variable s we are diff wrt is not in self.variables, we
assume that we might be able to take the derivative.

## Derivative._eval_derivative#if:v not in self.variables/return {lead}
The derivative wrt s could have simplified things such that the
derivative wrt things in self.variables can now be done. Thus,
we set evaluate=True to see if there are any other derivatives
that can be done. The most common case is when obj is a simple
number so that the derivative wrt anything else will vanish.

## Derivative._eval_derivative#return {lead}
In this case s was in self.variables so the derivatve wrt s has
already been attempted and was not computed, either because it
couldn't be or evaluate=False originally.

## Derivative.doit_numerically {doc}

        Evaluate the derivative at z numerically.

        When we can represent derivatives at a point, this should be folded
        into the normal evalf. For now, we need a special method.
        

## Derivative._eval_subs#if:old in self.variables and not new._diff_wrt/return {lead}
issue 4719

## Derivative._eval_subs#if:old.is_Derivative and old.expr == self.expr {lead}
If both are Derivatives with the same expr, check if old is
equivalent to self or if old is a subderivative of self.

## Derivative._eval_subs#if:old.is_Derivative and old.expr == self.expr/assign:old_vars {lead}
Check if canonnical order of variables is equal.

## Derivative._eval_subs._subset {lead}
collections.Counter doesn't have __le__

## Lambda.variables {doc}
The variables used in the internal representation of the function

## Lambda.expr {doc}
The return value of the function

## Lambda.__call__#if:n not in self.nargs {trail}
Lambda only ever has 1 value in nargs

## Lambda.__call__#if:n not in self.nargs/assign:temp {lead}
XXX: exception message must be in exactly this format to
make it work with NumPy's functions like vectorize(). See,
for example, https://github.com/numpy/numpy/issues/1697.
The ideal solution would be just to attach metadata to
the exception and change NumPy to take advantage of this.
\# XXX does this apply to Lambda? If not, remove this comment.

## Lambda.is_identity {doc}
Return ``True`` if this ``Lambda`` is an identity function. 

## Subs.__new__#assign:pre {lead}
use symbols with names equal to the point value (with preppended _)
to give a variable-independent expression

## Subs.__new__#while:1/if:any(r in expr.free_symbols and r in variables and Symbol(pre + mystr(point[variables.index(r)])) != r for _, r in reps) {lead}
if any underscore-preppended symbol is already a free symbol
and is a variable with a different point value, then there
is a clash, e.g. _0 clashes in Subs(_0 + _1, (_0, _1), (1, 0))
because the new symbol that would be created is _1 but _1
is already mapped to 0 so __0 and __1 are used for the new
symbols

## Subs.variables {doc}
The variables to be evaluated

## Subs.expr {doc}
The expression on which the substitution operates

## Subs.point {doc}
The values for which the variables are to be substituted

## Subs._eval_nseries#if:x in self.point/assign:apos {lead}
x is the variable being substituted into

## Subs._eval_as_leading_term#if:x in self.variables/return {lead}
if `x` is a dummy variable, it means it won't exist after the
substitution has been performed:

## Subs._eval_as_leading_term#return {lead}
The variable is independent of the substitution:

## expand#assign:hints['power_base'] {lead}
don't modify this; modify the Expr.expand method

## _mexpand {lead}
This is a special application of two hints

## _mexpand#if:expr is None {lead}
expand multinomials and then expand products; this may not always
be sufficient to give a fully expanded expression (see
test_issue_8247_8354 in test_arit)

## expand_mul {lead}
These are simple wrappers around single hints.

## count_ops#if:isinstance(expr, Expr) and not expr.is_Relational/while:args/if:isinstance(a, string_types) {lead}
XXX: This is a hack to support non-Basic args

## count_ops#if:isinstance(expr, Expr) and not expr.is_Relational/while:args/if:a.is_Rational/if:a is not S.One {lead}
-1/3 = NEG + DIV

## count_ops#if:isinstance(expr, Expr) and not expr.is_Relational/while:args/if:a.is_Rational/elif:a.is_Mul/if:n.is_Integer/continue {trail}
won't be -Mul but could be Add

## count_ops#if:isinstance(expr, Expr) and not expr.is_Relational/while:args/if:a.is_Rational/elif:a.is_Mul/if:n.is_Integer/elif:d is not S.One/continue {trail}
could be -Mul

## count_ops#if:isinstance(expr, Expr) and not expr.is_Relational/while:args/if:a.is_Rational/elif:a.is_Add/if:negs == len(aargs) {trail}
-x - y = NEG + SUB

## count_ops#if:isinstance(expr, Expr) and not expr.is_Relational/while:args/if:a.is_Rational/elif:a.is_Add/if:negs == len(aargs)/elif:_coeff_isneg(aargs[0]) {trail}
-x + y = SUB, but already recorded ADD

## count_ops#if:isinstance(expr, Expr) and not expr.is_Relational/while:args/if:a.is_Pow and a.exp is S.NegativeOne/call:args.append/arg:a.base {trail}
won't be -Mul but could be Add

## count_ops#if:isinstance(expr, Expr) and not expr.is_Relational/while:args/if:a.is_Mul or a.is_Pow or a.is_Function or isinstance(a, Derivative) or isinstance(a, Integral)/if:a.is_Mul or isinstance(a, LatticeOp) {lead}
count the args

## count_ops#if:isinstance(expr, Expr) and not expr.is_Relational/else {trail}
it's Basic not isinstance(expr, Expr):

## count_ops#if:isinstance(expr, Expr) and not expr.is_Relational/else/if:not isinstance(expr, Basic)/else/while:args/if:isinstance(a, string_types) {lead}
XXX: This is a hack to support non-Basic args

## nfloat#if:rv.is_Number/elif:rv.is_number/assign:rv {lead}
evalf doesn't always set the precision

## nfloat#if:rv.is_Number/elif:rv.is_number/if:rv.is_Number/else/pass {trail}
pure_complex(rv) is likely True

## nfloat#assign:rv~2 {lead}
watch out for RootOf instances that don't like to have
their exponents replaced with Dummies and also sometimes have
problems with evaluating at low precision (issue 6393)

## nfloat#if:not exponent~2/else/assign:rv {lead}
Pow._eval_evalf special cases Integer exponents so if
exponent is suppose to be handled we have to do so here
