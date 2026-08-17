---
style: plain
---

## BadSignatureError {doc}
Raised when a Lambda is created with an invalid signature

## BadArgumentsError {doc}
Raised when a Lambda is called with an incorrect number of arguments

## arity {lead}
Python 3 version that does not raise a Deprecation warning

## arity#assign:no, yes {lead}
how many have no default and how many have a default value

## FunctionClass {doc}

    Base class for function classes. FunctionClass is a subclass of type.

    Use Function('<function name>' [ , signature ]) to create
    undefined function classes.
    

## FunctionClass.__init__#assign:nargs {lead}
honor kwarg value or class-defined value before using
the number of arguments in the eval function (if present)

## FunctionClass.__init__#if:is_sequence(nargs) {lead}
Canonicalize nargs here; change to set in nargs.

## FunctionClass.__init__#if:len(args) == 3 {lead}
When __init__ is called from UndefinedFunction it is called with
just one arg but when it is called from subclassing Function it is
called with the usual (name, bases, namespace) type() signature.

## FunctionClass.__signature__ {doc}

        Allow Python 3's inspect.signature to give a useful signature for
        Function subclasses.
        

## FunctionClass.__signature__#try {lead}
Python 3 only, but backports (like the one in IPython) still might
call this.

## FunctionClass.__signature__#return {lead}
TODO: Look at nargs

## FunctionClass.xreplace#return {lead}
Function needs args so we define a property that returns
a function that takes args...and then use that function
to return the right value

## FunctionClass.nargs#return {lead}
XXX it would be nice to handle this in __init__ but there are import
problems with trying to import FiniteSet there

## FunctionClass._valid_nargs {doc}
 Return True if the specified interger is a valid number of arguments

        The number of arguments n is guaranteed to be an integer and positive

        

## Application {doc}

    Base class for applied functions.

    Explanation
    ===========

    Instances of Application represent the result of applying an application of
    any type to any object.
    

## Application.__new__#call:options.pop {lead}
WildFunction (and anything else like it) may have nargs defined
and we throw that value away here

## Application.__new__#assign:sentinel {lead}
make nargs uniform here

## Application.__new__#if:objnargs is not sentinel/if:is_sequence(objnargs) {lead}
things passing through here:
 - functions subclassed from Function (e.g. myfunc(1).nargs)
 - functions like cos(1).nargs
 - AppliedUndef with given nargs like Function('f', nargs=1)(1).nargs
Canonicalize nargs here

## Application.__new__#if:objnargs is not sentinel/else/assign:nargs {lead}
things passing through here:
 - WildFunction('f').nargs
 - AppliedUndef with no nargs like Function('f')(1).nargs

## Application.__new__#if:objnargs is not sentinel/else/assign:nargs {trail}
note the underscore here

## Application.__new__#assign:obj.nargs {lead}
convert to FiniteSet

## Application.eval {doc}

        Returns a canonical form of cls applied to arguments args.

        Explanation
        ===========

        The eval() method is called when the class cls is about to be
        instantiated and it should return either some simplified instance
        (possible of some other class), or if the class cls should be
        unmodified, return None.

        Examples of eval() for the function "sign"
        ---------------------------------------------

        .. code-block:: python

            @classmethod
            def eval(cls, arg):
                if arg is S.NaN:
                    return S.NaN
                if arg.is_zero: return S.Zero
                if arg.is_positive: return S.One
                if arg.is_negative: return S.NegativeOne
                if isinstance(arg, Mul):
                    coeff, terms = arg.as_coeff_Mul(rational=True)
                    if coeff is not S.One:
                        return cls(coeff) * cls(terms)

        

## Function.__new__#if:cls is Function {lead}
Handle calls like Function('f')

## Function.__new__#if:not cls._valid_nargs(n)/assign:temp {lead}
XXX: exception message must be in exactly this format to
make it work with NumPy's functions like vectorize(). See,
for example, https://github.com/numpy/numpy/issues/1697.
The ideal solution would be just to attach metadata to
the exception and change NumPy to take advantage of this.

## Function._should_evalf {doc}

        Decide if the function should automatically evalf().

        Explanation
        ===========

        By default (in this implementation), this happens if (and only if) the
        ARG is a floating point number (including complex numbers).
        This function is used by __new__.

        Returns the precision to evalf to, or -1 if it should not evalf.
        

## Function._should_evalf#return {lead}
the elements of m are of type Number, so have a _prec

## Function._eval_evalf._get_mpmath_func {doc}
Lookup mpmath function based on name

## Function._eval_evalf._get_mpmath_func#if:isinstance(self, AppliedUndef)/return {lead}
Shouldn't lookup in mpmath but might have ._imp_

## Function._eval_evalf#if:func is None {lead}
Fall-back evaluation

## Function._eval_evalf#try {lead}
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

## Function._eval_evalf#try/if:any(bad(a) for a in args)/raise:ValueError {trail}
one or more args failed to compute with significance

## Function._eval_derivative#assign:i {lead}
f(x).diff(s) -> x.diff(s) * f.fdiff(1)(s)

## Function.is_singular {doc}

        Tests whether the argument is an essential singularity
        or a branch point, or the functions is non-holomorphic.
        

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

## Function._eval_nseries#if:self.func.nargs is S.Naturals0 or (self.func.nargs == FiniteSet(1) and args0[0]) or any(c > 1 for c in self.func.nargs)/if:e == e1/if:len(e.args) == 1 {lead}
for example when e = sin(x+1) or e = sin(cos(x))
let's try the general algorithm

## Function._eval_nseries#if:self.func.nargs is S.Naturals0 or (self.func.nargs == FiniteSet(1) and args0[0]) or any(c > 1 for c in self.func.nargs)/if:e == e1/if:len(e.args) == 1/assign:e {lead}
issue 14411

## Function._eval_nseries#if:self.func.nargs is S.Naturals0 or (self.func.nargs == FiniteSet(1) and args0[0]) or any(c > 1 for c in self.func.nargs)/if:e == e1/for:i in range(1, n)/if:subs is S.NaN/assign:subs {lead}
try to evaluate a limit if we have to

## Function._eval_nseries#assign:nterms {lead}
try to predict a number of terms needed

## Function.fdiff {doc}

        Returns the first derivative of the function.
        

## Function.fdiff#if:A._diff_wrt/for:i, v in enumerate(self.args)/if:i != ix and A in v.free_symbols/break {lead}
it can't be in any other argument's free symbols
issue 8510

## Function.fdiff#assign:D {lead}
See issue 4624 and issue 4719, 5600 and 8510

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


## AppliedUndef {doc}

    Base class for expressions resulting from the application of an undefined
    function.
    

## UndefSageHelper {doc}

    Helper to facilitate Sage conversion.
    

## UndefinedFunction {doc}

    The (meta)class of undefined functions.
    

## UndefinedFunction.__new__#assign:assumptions, kwargs {lead}
Allow Function('f', real=True)
and/or Function(Symbol('f', real=True))

## UndefinedFunction.__new__#call:__dict__.update~1 {lead}
put the `is_*` for into __dict__

## UndefinedFunction.__new__#call:__dict__.update~2 {lead}
You can add other attributes, although they do have to be hashable
(but seriously, if you want to add anything other than assumptions,
just subclass Function)

## UndefinedFunction.__new__#call:kwargs.update {lead}
add back the sanitized assumptions without the is_ prefix

## UndefinedFunction.__new__#call:__dict__.update~3 {lead}
Save these for __eq__

## UndefinedFunction.__new__#assign:__dict__['__module__'] {lead}
do this for pickling

## WildFunction {lead}
XXX: The type: ignore on WildFunction is because mypy complains:

sympy/core/function.py:939: error: Cannot determine type of 'sort_key' in
base class 'Expr'

Somehow this is because of the @cacheit decorator but it is not clear how to
fix it.

## WildFunction.include {lead}
XXX: What is this class attribute used for?

## WildFunction.__init__#if:not isinstance(nargs, Set)/if:is_sequence(nargs) {lead}
Canonicalize nargs here.  See also FunctionClass.

## Derivative.__new__#if:not variables {lead}
determine value for variables if it wasn't given

## Derivative.__new__#assign:variable_count~1 {lead}
Split the list of variables into a list of the variables we are diff
wrt, where each element of the list has the form (s, count) where
s is the entity to diff wrt and count is the order of the
derivative.

## Derivative.__new__#for:i, v in enumerate(variables)/if:isinstance(v, array_likes)/if:len(v) == 0/continue {lead}
Ignore empty tuples: Derivative(expr, ... , (), ... )

## Derivative.__new__#for:i, v in enumerate(variables)/if:isinstance(v, array_likes)/if:isinstance(v[0], array_likes)/if:len(v) == 1 {lead}
Derive by array: Derivative(expr, ... , [[x, y, z]], ... )

## Derivative.__new__#assign:merged {lead}
light evaluation of contiguous, identical
items: (x, 1), (x, 1) -> (x, 2)

## Derivative.__new__#for:v, c in variable_count {lead}
sanity check of variables of differentation; we waited
until the counts were computed since some variables may
have been removed because the count was 0

## Derivative.__new__#for:v, c in variable_count/if:not v._diff_wrt {lead}
v must have _diff_wrt True

## Derivative.__new__#for:v, c in variable_count/if:not v._diff_wrt/assign:__ {trail}
filler to make error message neater

## Derivative.__new__#if:len(variable_count) == 0 {lead}
We make a special case for 0th derivative, because there is no
good way to unambiguously print this.

## Derivative.__new__#if:evaluate/assign:zero {lead}
Look for a quick exit if there are symbols that don't appear in
expression at all. Note, this cannot check non-symbols like
Derivatives as those can be created by intermediate
derivatives.

## Derivative.__new__#if:evaluate/for:v, c in variable_count/if:c.is_positive and vfree/if:isinstance(v, AppliedUndef)/assign:D {lead}
these match exactly since
x.diff(f(x)) == g(x).diff(f(x)) == 0
and are not created by differentiation

## Derivative.__new__#if:evaluate/for:v, c in variable_count/if:c.is_positive and vfree/if:isinstance(v, AppliedUndef)/else/if:not free & vfree/assign:zero {lead}
e.g. v is IndexedBase or Matrix

## Derivative.__new__#if:evaluate/assign:variable_count~2 {lead}
make the order of symbols canonical
TODO: check if assumption of discontinuous derivatives exist

## Derivative.__new__#if:isinstance(expr, Derivative) {lead}
denest

## Derivative.__new__#if:not evaluate or not hasattr(expr, '_eval_derivative') {lead}
we return here if evaluate is False or if there is no
_eval_derivative method

## Derivative.__new__#if:not evaluate or not hasattr(expr, '_eval_derivative')/if:evaluate and variable_count == [(expr, 1)] and expr.is_scalar {lead}
return an unevaluated Derivative

## Derivative.__new__#if:not evaluate or not hasattr(expr, '_eval_derivative')/if:evaluate and variable_count == [(expr, 1)] and expr.is_scalar/return {lead}
special hack providing evaluation for classes
that have defined is_scalar=True but have no
_eval_derivative defined

## Derivative.__new__#assign:nderivs {lead}
evaluate the derivative by calling _eval_derivative method
of expr for each variable
-------------------------------------------------------------

## Derivative.__new__#assign:nderivs {trail}
how many derivatives were performed

## Derivative.__new__#for:i, (v, count) in enumerate(variable_count)/if:not is_symbol/assign:clashing {lead}
Derivatives and UndefinedFunctions are independent
of all others

## Derivative.__new__#for:i, (v, count) in enumerate(variable_count)/if:not is_symbol/if:v not in expr.free_symbols and not clashing/return/arg:v {trail}
expr's version of 0

## Derivative.__new__#for:i, (v, count) in enumerate(variable_count)/if:not is_symbol/if:not old_v.is_scalar and not hasattr( old_v, '_eval_derivative')/assign:expr {lead}
special hack providing evaluation for classes
that have defined is_scalar=True but have no
_eval_derivative defined

## Derivative.__new__#for:i, (v, count) in enumerate(variable_count)/if:old_v is not None/if:obj is not None/assign:obj {lead}
remove the dummy that was used

## Derivative.__new__#for:i, (v, count) in enumerate(variable_count)/if:old_v is not None/assign:expr {lead}
restore expr

## Derivative.__new__#for:i, (v, count) in enumerate(variable_count)/if:obj is None/assign:unhandled {lead}
we've already checked for quick-exit conditions
that give 0 so the remaining variables
are contained in the expression but the expression
did not compute a derivative so we stop taking
derivatives

## Derivative.__new__#assign:expr~2 {lead}
what we have so far can be made canonical

## Derivative._sort_variable_count._block#if:d == v {lead}
return True if v should not come before d else False

## Derivative._sort_variable_count._block#if:isinstance(d, Derivative)/if:any(_block(k, v, wrt=True) for k in d._wrt_variables) {lead}
a derivative blocks if any of it's variables contain
v; the wrt flag will return True for an exact match
and will cause an AppliedUndef to block if v is in
the arguments

## Derivative._sort_variable_count#assign:O {lead}
this is the default ordering to use in case of ties

## Derivative._sort_variable_count#assign:merged {lead}
merge counts of contiguously identical items

## Derivative._eval_derivative#if:v not in self._wrt_variables {lead}
If v (the variable of differentiation) is not in
self.variables, we might be able to take the derivative.

## Derivative._eval_derivative#if:v not in self._wrt_variables/return {lead}
dedv (d(self.expr)/dv) could have simplified things such that the
derivative wrt things in self.variables can now be done. Thus,
we set evaluate=True to see if there are any other derivatives
that can be done. The most common case is when dedv is a simple
number so that the derivative wrt anything else will vanish.

## Derivative._eval_derivative#assign:variable_count {lead}
In this case v was in self.variables so the derivative wrt v has
already been attempted and was not computed, either because it
couldn't be or evaluate=False originally.

## Derivative.doit_numerically {doc}

        Evaluate the derivative at z numerically.

        When we can represent derivatives at a point, this should be folded
        into the normal evalf. For now, we need a special method.
        

## Derivative._wrt_variables#return {lead}
return the variables of differentiation without
respect to the type of count (int or symbolic)

## Derivative.variables#assign:rv {lead}
TODO: deprecate?  YES, make this 'enumerated_variables' and
      name _wrt_variables as variables
TODO: support for `d^n`?

## Derivative.free_symbols#for:_, count in self.variable_count {lead}
Add symbolic counts to free_symbols

## Derivative._eval_subs#if:old in self._wrt_variables {lead}
The substitution (old, new) cannot be done inside
Derivative(expr, vars) for a variety of reasons
as handled below.

## Derivative._eval_subs#if:old in self._wrt_variables/assign:expr {lead}
first handle the counts

## Derivative._eval_subs#if:old in self._wrt_variables/if:not getattr(new, '_diff_wrt', False) {lead}
quick exit case

## Derivative._eval_subs#if:old in self._wrt_variables/if:not getattr(new, '_diff_wrt', False)/if:isinstance(old, Symbol) {lead}
case (0): new is not a valid variable of
differentiation

## Derivative._eval_subs#if:old in self._wrt_variables/if:not getattr(new, '_diff_wrt', False)/if:isinstance(old, Symbol)/return {lead}
don't introduce a new symbol if the old will do

## Derivative._eval_subs#if:old.is_Derivative and old.expr == self.expr {lead}
If both are Derivatives with the same expr, check if old is
equivalent to self or if old is a subderivative of self.

## Derivative._eval_subs._subset {lead}
collections.Counter doesn't have __le__

## Derivative._eval_subs#if:args[0] == old/return {lead}
complete replacement of self.expr
we already checked that the new is valid so we know
it won't be a problem should it appear in variables

## Derivative._eval_subs#if:newargs[0] != args[0]/assign:syms {lead}
case (1) can't change expr by introducing something that is in
the _wrt_variables if it was already in the expr
e.g.
for Derivative(f(x, g(y)), y), x cannot be replaced with
anything that has y in it; for f(g(x), g(y)).diff(g(y))
g(x) cannot be replaced with anything that has g(y)

## Derivative._eval_subs#if:any(i != j for i, j in viter) {trail}
a wrt-variable change

## Derivative._eval_subs#if:any(i != j for i, j in viter)/for:a in _atomic(self.expr, recursive=True) {lead}
case (2) can't change vars by introducing a variable
that is contained in expr, e.g.
for Derivative(f(z, g(h(x), y)), y), y cannot be changed to
x, h(x), or g(h(x), y)

## Derivative._eval_subs#if:any(i != j for i, j in viter)/assign:vc {lead}
more arg-wise checks

## Derivative._eval_subs#if:any(i != j for i, j in viter)/for:i, (vi, ci) in enumerate(vc)/if:not vi._diff_wrt/assign:xi {lead}
case (3) invalid differentiation expression so
create a replacement dummy

## Derivative._eval_subs#if:any(i != j for i, j in viter)/for:i, (vi, ci) in enumerate(vc)/if:not vi._diff_wrt/assign:newe {lead}
replace the old valid variable with the dummy
in the expression

## Derivative._eval_subs#if:any(i != j for i, j in viter)/for:i, (vi, ci) in enumerate(vc)/if:not vi._diff_wrt/assign:vc[i] {lead}
and replace the bad variable with the dummy

## Derivative._eval_subs#if:any(i != j for i, j in viter)/for:i, (vi, ci) in enumerate(vc)/if:not vi._diff_wrt/call:subs.append {lead}
and record the dummy with the new (invalid)
differentiation expression

## Derivative._eval_subs#if:any(i != j for i, j in viter)/if:subs/assign:newe {lead}
handle any residual substitution in the expression

## Derivative._eval_subs#if:any(i != j for i, j in viter)/if:subs/return {lead}
return the Subs-wrapped derivative

## Derivative._eval_subs#return {lead}
everything was ok

## Derivative._dispatch_eval_derivative_n_times#return {lead}
Evaluate the derivative `n` times.  If
`_eval_derivative_n_times` is not overridden by the current
object, the default in `Basic` will call a loop over
`_eval_derivative`:

## Lambda._check_signature#call:rcheck {lead}
Recurse through the signature:

## Lambda.signature {doc}
The expected form of the arguments to be unpacked into variables

## Lambda.expr {doc}
The return value of the function

## Lambda.variables {doc}
The variables used in the internal representation of the function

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

## Subs.__new__#if:isinstance(expr, Subs) {lead}
denest

## Subs.__new__#assign:pre {lead}
use symbols with names equal to the point value (with prepended _)
to give a variable-independent expression

## Subs.__new__#while:1/if:any(r in expr.free_symbols and r in variables and Symbol(pre + mystr(point[variables.index(r)])) != r for _, r in reps) {lead}
if any underscore-prepended symbol is already a free symbol
and is a variable with a different point value, then there
is a clash, e.g. _0 clashes in Subs(_0 + _1, (_0, _1), (1, 0))
because the new symbol that would be created is _1 but _1
is already mapped to 0 so __0 and __1 are used for the new
symbols

## Subs.doit#for:i, (vi, pi) in enumerate(zip(v, p)) {lead}
remove self mappings

## Subs.doit#if:isinstance(e, Derivative)/assign:undone {lead}
apply functions first, e.g. f -> cos

## Subs.doit#if:isinstance(e, Derivative)/if:isinstance(e, Derivative)/assign:undone2 {lead}
do Subs that aren't related to differentiation

## Subs.doit#if:isinstance(e, Derivative)/if:isinstance(e, Derivative)/assign:wrt {lead}
differentiate wrt variables that are present

## Subs.doit#if:isinstance(e, Derivative)/if:isinstance(e, Derivative)/assign:rv {lead}
inject remaining subs

## Subs.doit#if:isinstance(e, Derivative)/if:isinstance(e, Derivative)/for:vc in wrt {lead}
do remaining differentiation *in order given*

## Subs.doit#if:isinstance(e, Derivative)/if:isinstance(e, Derivative)/else/assign:rv {lead}
inject remaining subs

## Subs.variables {doc}
The variables to be evaluated

## Subs.expr {doc}
The expression on which the substitution operates

## Subs.point {doc}
The values for which the variables are to be substituted

## Subs.expr_free_symbols#with:ignore_warnings(SymPyDeprecationWarning) {lead}
Don't show the warning twice from the recursive call

## Subs._eval_subs#assign:pt~1 {lead}
Subs doit will do the variables in order; the semantics
of subs for Subs is have the following invariant for
Subs object foo:
   foo.doit().subs(reps) == foo.subs(reps).doit()

## Subs._eval_subs#if:old in self.variables/if:_atomic(new) == {new} and not any( i.has(new) for i in self.args)/return {lead}
the substitution is neutral

## Subs._eval_subs#if:old in self.variables/assign:i {lead}
any occurrence of old before this point will get
handled by replacements from here on

## Subs._eval_derivative#assign:f {lead}
Apply the chain rule of the derivative on the substitution variables:

## Subs._eval_derivative#assign:efree {lead}
these are all the free symbols in the expr

## Subs._eval_derivative#assign:compound {lead}
some symbols like IndexedBase include themselves and args
as free symbols

## Subs._eval_derivative#assign:dums {lead}
hide them and see what independent free symbols remain

## Subs._eval_derivative#assign:free~1 {lead}
include the compound symbols

## Subs._eval_derivative#assign:free~2 {lead}
remove the variables already handled

## Subs._eval_derivative#assign:free~3 {lead}
add back any free symbols of remaining compound symbols

## Subs._eval_derivative#if:free & s.free_symbols {lead}
if symbols of s are in free then there is more to do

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

## count_ops#if:isinstance(expr, Expr) and not expr.is_Relational/while:args/if:a.is_Rational {lead}
if the following fails because the object is
not Basic type, then the object should be fixed
since it is the intention that all args of Basic
should themselves be Basic

## count_ops#if:isinstance(expr, Expr) and not expr.is_Relational/while:args/if:a.is_Rational/if:a is not S.One {lead}
-1/3 = NEG + DIV

## count_ops#if:isinstance(expr, Expr) and not expr.is_Relational/while:args/if:a.is_Rational/elif:a.is_Mul or a.is_MatMul/if:n.is_Integer/continue {trail}
won't be -Mul but could be Add

## count_ops#if:isinstance(expr, Expr) and not expr.is_Relational/while:args/if:a.is_Rational/elif:a.is_Mul or a.is_MatMul/if:n.is_Integer/elif:d is not S.One/continue {trail}
could be -Mul

## count_ops#if:isinstance(expr, Expr) and not expr.is_Relational/while:args/if:a.is_Rational/elif:a.is_Add or a.is_MatAdd/if:negs == len(aargs) {trail}
-x - y = NEG + SUB

## count_ops#if:isinstance(expr, Expr) and not expr.is_Relational/while:args/if:a.is_Rational/elif:a.is_Add or a.is_MatAdd/if:negs == len(aargs)/elif:_coeff_isneg(aargs[0]) {trail}
-x + y = SUB, but already recorded ADD

## count_ops#if:isinstance(expr, Expr) and not expr.is_Relational/while:args/if:a.is_Pow and a.exp is S.NegativeOne/call:args.append/arg:a.base {trail}
won't be -Mul but could be Add

## count_ops#if:isinstance(expr, Expr) and not expr.is_Relational/while:args/if:a.is_Mul or isinstance(a, LatticeOp)/call:ops.append {lead}
count the args

## count_ops#if:isinstance(expr, Expr) and not expr.is_Relational/while:args/if:a.is_Mul or isinstance(a, LatticeOp)/elif:a.args and ( a.is_Pow or a.is_Function or isinstance(a, Derivative) or isinstance(a, Integral) or isinstance(a, Sum))/if:isinstance(a.func, UndefinedFunction) {lead}
if it's not in the list above we don't
consider a.func something to count, e.g.
Tuple, MatrixSymbol, etc...

## count_ops#if:isinstance(expr, Expr) and not expr.is_Relational/else {trail}
it's Basic not isinstance(expr, Expr):

## nfloat#if:iterable(expr, exclude=str) {lead}
handling of iterable containers

## nfloat#if:rv.is_Number/elif:rv.is_number/assign:rv {lead}
evalf doesn't always set the precision

## nfloat#if:rv.is_Number/elif:rv.is_number/if:rv.is_Number/else/pass {trail}
pure_complex(rv) is likely True

## nfloat#import:sympy.polys.rootoftools {lead}
watch out for RootOf instances that don't like to have
their exponents replaced with Dummies and also sometimes have
problems with evaluating at low precision (issue 6393)

## nfloat#if:not exponent~2/else/assign:rv {lead}
Pow._eval_evalf special cases Integer exponents so if
exponent is suppose to be handled we have to do so here
