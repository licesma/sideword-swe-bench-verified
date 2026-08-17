---
style: plain
---

## <module> {doc}
Base class for all the objects in SymPy

## as_Basic {doc}
Return expr as a Basic instance using strict sympify
    or raise a TypeError; this is just a wrapper to _sympify,
    raising a TypeError instead of a SympifyError.

## Basic.__slots__#item:'_mhash' {trail}
hash value

## Basic.__slots__#item:'_args' {trail}
arguments

## Basic.is_number {lead}
To be overridden with True in the appropriate subclasses

## Basic.__new__#assign:obj._mhash {trail}
will be set by __hash__ method.

## Basic.__new__#assign:obj._args {trail}
all items in args must be Basic objects

## Basic.__reduce_ex__ {doc}
 Pickling support.

## Basic.__hash__#assign:h {lead}
hash cannot be cached using cache_it because infinite recurrence
occurs as hash is needed for setting cache dictionary keys

## Basic._hashable_content {doc}
Return a tuple of information about self that can be used to
        compute the hash. If a class defines additional attributes,
        like ``name`` in Symbol, then this method should be updated
        accordingly to return such relevant attributes.

        Defining more than _hashable_content is necessary if __eq__ has
        been defined by a class. See note about this in Basic.__eq__.

## Basic.compare#if:self is other {lead}
all redefinitions of __cmp__ method should start with the
following lines:

## Basic.compare#assign:st {lead}


## Basic.class_key {doc}
Nice order of classes. 

## Basic.sort_key.inner_key {lead}
XXX: remove this when issue 5169 is fixed

## Basic.__eq__ {doc}
Return a boolean indicating whether a == b on the basis of
        their symbolic trees.

        This is the same as a.compare(b) == 0 but faster.

        Notes
        =====

        If a class that overrides __eq__() needs to retain the
        implementation of __hash__() from a parent class, the
        interpreter must be told this explicitly by setting __hash__ =
        <ParentClass>.__hash__. Otherwise the inheritance of __hash__()
        will be blocked, just as if __hash__ had been explicitly set to
        None.

        References
        ==========

        from http://docs.python.org/dev/reference/datamodel.html#object.__hash__
        

## Basic.__eq__#if:tself is not tother/if:type(tself).__ne__ is not type.__ne__ {lead}
As long as we have the ordering of classes (sympy.core),
comparing types will be slow in Python 2, because it uses
__cmp__. Until we can remove it
(https://github.com/sympy/sympy/issues/4269), we only compare
types in Python 2 directly if they actually have __ne__.

## Basic.__ne__ {doc}
``a != b``  -> Compare two symbolic trees and see whether they are different

        this is the same as:

        ``a.compare(b) != 0``

        but faster
        

## Basic.free_symbols {doc}
Return from the atoms of self those which are free symbols.

        For most expressions, all symbols are free symbols. For some classes
        this is not true. e.g. Integrals use Symbols for the dummy variables
        which are bound variables, so Integral has a method to return all
        symbols except those. Derivative keeps track of symbols with respect
        to which it will perform a derivative; those are
        bound variables, too, so it has its own free_symbols method.

        Any other method that uses bound variables should implement a
        free_symbols method.

## Basic.as_dummy.can#assign:free {lead}
mask free that shadow bound

## Basic.as_dummy.can#assign:x~2 {lead}
replace bound with canonical names

## Basic.as_dummy.can#return {lead}
return after undoing masking

## Basic.canonical_variables#assign:bound {lead}
watch out for free symbol that are not in bound symbols;
those that are in bound symbols are about to get changed

## Basic._recursive_call {doc}
Helper for rcall method.

## Basic._recursive_call#if:callable(expr_to_call) and the_call_method_is_overridden(expr_to_call)/if:isinstance(expr_to_call, Symbol) {trail}
XXX When you call a Symbol it is

## Basic._recursive_call#if:callable(expr_to_call) and the_call_method_is_overridden(expr_to_call)/if:isinstance(expr_to_call, Symbol)/return {trail}
transformed into an UndefFunction

## Basic.is_comparable#assign:n, i {lead}
don't re-eval numbers that are already evaluated since
this will create spurious precision

## Basic.is_comparable#if:i/return {lead}
if _prec = 1 we can't decide and if not,
the answer is False because numbers with
imaginary parts can't be compared
so return False

## Basic._sorted_args {doc}

        The same as ``args``.  Derived classes which don't fix an
        order on their arguments should override this method to
        produce the sorted representation.
        

## Basic.as_content_primitive {doc}
A stub to allow Basic args (like Tuple) to be skipped when computing
        the content and primitive components of an expression.

        See Also
        ========

        sympy.core.expr.Expr.as_content_primitive
        

## Basic.subs#for:i, s in enumerate(sequence)/if:isinstance(s[0], str)/assign:s {lead}
when old is a string we prefer Symbol

## Basic.subs#for:i, s in enumerate(sequence)/try/except:SympifyError/assign:sequence[i] {lead}
if it can't be sympified, skip it

## Basic.subs#for:i, s in enumerate(sequence)/assign:sequence[i] {lead}
skip if there is no change

## Basic.subs#if:unordered/assign:k {lead}
order so more complex items are first and items
of identical complexity are ordered so
f(x) < f(y) < x < y
\___ 2 __/    \_1_/  <- number of nodes

For more complex ordering use an unordered sequence.

## Basic.subs#if:kwargs.pop('simultaneous', False) {trail}
XXX should this be the default for dict subs?

## Basic.subs#if:kwargs.pop('simultaneous', False)/for:old, new in sequence/assign:rv {lead}
using d*m so Subs will be used on dummy variables
in things like Derivative(f(x, y), x) in which x
is both free and bound

## Basic.subs#if:kwargs.pop('simultaneous', False)/assign:reps[m] {trail}
get rid of m

## Basic._subs.fallback {doc}

            Try to replace old with new in any of self's arguments.
            

## Basic._subs.fallback#if:hit/if:hack2 and self.is_Mul and not rv.is_Mul {trail}
2-arg hack

## Basic._eval_subs {doc}
Override this stub if you want to do anything more than
        attempt a replacement of old with new in the arguments of self.

        See also
        ========

        _subs
        

## Basic._xreplace {doc}

        Helper for xreplace. Tracks whether a replacement actually occurred.
        

## Basic._has {doc}
Helper for .has()

## Basic._has_matcher {doc}
Helper for .has()

## Basic.replace#if:isinstance(query, type)/elif:isinstance(query, Basic)/if:isinstance(value, Basic)/elif:callable(value)/if:exact {lead}
match dictionary keys get the trailing underscore stripped
from them and are then passed as keywords to the callable;
if ``exact`` is True, only accept match if there are no null
values amongst those matched.

## Basic.replace.walk {doc}
Apply ``F`` to args and then to result.
            

## Basic.replace.walk#if:args is not None/if:args/if:args != newargs/if:simultaneous/for:i, e in enumerate(args) {lead}
if rv is something that was already
matched (that was changed) then skip
applying F again

## Basic.replace#assign:mapping {trail}
changes that took place

## Basic.find {doc}
Find all subexpressions matching a query. 

## Basic.count {doc}
Count the number of matching subexpressions. 

## Basic.match#assign:canonical {lead}
match non-bound symbols

## Basic.match#if:set(m) - wild {lead}
sanity check

## Basic.match#assign:bwild {lead}
now see if bound symbols were requested

## Basic.match#assign:wpat {lead}
replace free-Wild symbols in pattern with match result
so they will match but not be in the next match

## Basic.match#assign:w {lead}
identify remaining bound wild

## Basic.match#if:w {lead}
add them to m

## Basic.match#return {lead}
done

## Basic.count_ops {doc}
wrapper for count_ops that returns the operation count.

## Basic.simplify {doc}
See the simplify function in sympy.simplify

## Basic.refine {doc}
See the refine function in sympy.assumptions

## Basic._eval_derivative_n_times#import:sympy {lead}
This is the default evaluator for derivatives (as called by `diff`
and `Derivative`), it will attempt a loop to derive the expression
`n` times by calling the corresponding `_eval_derivative` method,
while leaving the derivative unevaluated if `n` is symbolic.  This
method should be overridden if the object has a closed form for its
symbolic n-th derivative.

## Basic.rewrite#if:not args/else/if:isinstance(args[-1], str)/else/assign:clsname {lead}
rewrite arg is usually a class but can also be a
singleton (e.g. GoldenRatio) so we check
__name__ or __class__.__name__

## Basic._exec_constructor_postprocessors#param:cls {post}
WARNING: This API is experimental.

## Basic._exec_constructor_postprocessors#assign:clsname {lead}
This is an experimental API that introduces constructor
postprosessors for SymPy Core elements. If an argument of a SymPy
expression has a `_constructor_postprocessor_mapping` attribute, it will
be interpreted as a dictionary containing lists of postprocessing
functions for matching expression node names.

## Atom {doc}

    A parent class for atomic things. An atom is an expression with no subexpressions.

    Examples
    ========

    Symbol, Number, Rational, Integer, ...
    But not: Add, Mul, Pow, ...
    

## Atom._sorted_args#raise:AttributeError {lead}
this is here as a safeguard against accidentally using _sorted_args
on Atoms -- they cannot be rebuilt as atom.func(*atom._sorted_args)
since there are no args. So the calling routine should be checking
to see that this property is not called for Atoms.

## preorder_traversal._preorder_traversal#if:isinstance(node, Basic)/if:not keys and hasattr(node, '_argset')/assign:args {lead}
LatticeOp keeps args as a set. We should use this if we
don't care about the order, to prevent unnecessary sorting.

## _make_find_query {doc}
Convert the argument of Basic.find() into a callable
