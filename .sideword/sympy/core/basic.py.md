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
        

## Basic.__ne__ {doc}
a != b  -> Compare two symbolic trees and see whether they are different

           this is the same as:

             a.compare(b) != 0

           but faster
        

## Basic.__repr__ {lead}
Note, we always use the default ordering (lex) in __str__ and __repr__,
regardless of the global setting.  See issue 5487.

## Basic.__repr__ {doc}
Method to return the string representation.
        Return the expression as a string.
        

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

## Basic._recursive_call {doc}
Helper for rcall method.
        

## Basic._recursive_call#if:callable(expr_to_call) and the_call_method_is_overridden(expr_to_call)/if:isinstance(expr_to_call, Symbol) {trail}
XXX When you call a Symbol it is

## Basic._recursive_call#if:callable(expr_to_call) and the_call_method_is_overridden(expr_to_call)/if:isinstance(expr_to_call, Symbol)/return {trail}
transformed into an UndefFunction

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
        

## Basic.subs#for:i in range(len(sequence))/for:j, si in enumerate(s)/try/except:SympifyError/if:type(si) is str/else/assign:sequence[i] {lead}
if it can't be sympified, skip it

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

        See also: _subs
        

## Basic._xreplace {doc}

        Helper for xreplace. Tracks whether a replacement actually occurred.
        

## Basic._has {doc}
Helper for .has()

## Basic._has_matcher {doc}
Helper for .has()

## Basic.replace#if:isinstance(query, type)/elif:isinstance(query, Basic)/if:isinstance(value, Basic) {lead}
XXX remove the exact flag and make multi-symbol
patterns use exact=True semantics; to do this the query must
be tested to find out how many Wild symbols are present.
See https://groups.google.com/forum/
?fromgroups=#!topic/sympy/zPzo5FtRiqI
for a method of inspecting a function to know how many
parameters it has.

## Basic.replace#if:isinstance(query, type)/elif:isinstance(query, Basic)/if:isinstance(value, Basic)/elif:callable(value)/if:exact {lead}
match dictionary keys get the trailing underscore stripped
from them and are then passed as keywords to the callable;
if ``exact`` is True, only accept match if there are no null
values amongst those matched.

## Basic.replace#assign:mapping {trail}
changes that took place

## Basic.replace#assign:mask {trail}
the dummies that were used as change placeholders

## Basic.replace.rec_replace#if:result or result == {}/if:new is not None and new != expr/if:simultaneous/assign:com {lead}
don't let this expression be changed during rebuilding

## Basic.replace#if:simultaneous {lead}
restore original expressions for Dummy symbols

## Basic.replace#if:not map/else/if:simultaneous/for:o, n in mask {lead}
restore subexpressions in mapping

## Basic.find {doc}
Find all subexpressions matching a query. 

## Basic.count {doc}
Count the number of matching subexpressions. 

## Basic.count_ops {doc}
wrapper for count_ops that returns the operation count.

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
