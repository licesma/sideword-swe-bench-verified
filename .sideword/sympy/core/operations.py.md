---
style: plain
---

## AssocOp {doc}
 Associative operations, can separate noncommutative and
    commutative parts.

    (a op b) op c == a op (b op c) == a op b op c.

    Base class for Add and Mul.

    This is an abstract base class, concrete derived classes must define
    the attribute `identity`.

    .. deprecated:: 1.7

       Using arguments that aren't subclasses of :class:`~.Expr` in core
       operators (:class:`~.Mul`, :class:`~.Add`, and :class:`~.Pow`) is
       deprecated. See :ref:`non-expr-args-deprecated` for details.

    Parameters
    ==========

    *args :
        Arguments which are operated

    evaluate : bool, optional
        Evaluate the operation. If not passed, refer to ``global_parameters.evaluate``.
    

## AssocOp.__slots__ {lead}
for performance reason, we don't let is_commutative go to assumptions,
and keep it right here

## AssocOp.__new__#if:_sympify {lead}
Allow faster processing by passing ``_sympify=False``, if all arguments
are already sympified.

## AssocOp.__new__#assign:typ {lead}
Disallow non-Expr args in Add/Mul

## AssocOp.__new__#if:typ is not None/for:arg in args {lead}
This should raise TypeError once deprecation period is over:

## AssocOp._from_args {doc}
Create new instance with already-processed args.
        If the args are not in canonical order, then a non-canonical
        result will be returned, so use with caution. The order of
        args may change if the sign of the args is changed.

## AssocOp.flatten {doc}
Return seq so that none of the elements are of type `cls`. This is
        the vanilla routine that will be used if a class derived from AssocOp
        does not define its own flatten routine.

## AssocOp.flatten#assign:new_seq {lead}
apply associativity, no commutativity property is used

## AssocOp.flatten#while:seq/if:o.__class__ is cls {trail}
classes must match exactly

## AssocOp.flatten#return {lead}
c_part, nc_part, order_symbols

## AssocOp._matches_commutative#import:.expr {lead}
make sure expr is Expr if pattern is Expr

## AssocOp._matches_commutative#if:self == expr {lead}
handle simple patterns

## AssocOp._matches_commutative#import:.function~2 {lead}
eliminate exact part from pattern: (2+a+w1+w2).matches(expr) -> (w1+w2).matches(expr-a-2)

## AssocOp._matches_commutative#if:not exact_part/if:self.is_Add/assign:wild_part {lead}
in addition to normal ordered keys, impose
sorting on Muls with leading Number to put
them in order

## AssocOp._matches_commutative#if:not exact_part/else/if:free and (exact.free_symbols - free)/return {lead}
there are symbols in the exact part that are not
in the expr; but if there are no free symbols, let
the matching continue

## AssocOp._matches_commutative#assign:i {lead}
now to real work ;)

## AssocOp._matches_commutative#while:expr not in saw/if:self.is_Add and expr.is_Add/assign:args {lead}
in addition to normal ordered keys, impose
sorting on Muls with leading Number to put
them in order

## AssocOp._matches_commutative#while:expr not in saw/if:i == 0/if:self.is_Mul/if:expr.is_Pow and expr.exp.is_Integer {lead}
make e**i look like Mul

## AssocOp._matches_commutative#while:expr not in saw/if:i == 0/if:self.is_Mul/elif:self.is_Add/assign:c, e {lead}
make i*e look like Add

## AssocOp._matches_commutative#while:expr not in saw/if:i == 0/if:self.is_Mul/elif:self.is_Add/import:sympy.simplify.radsimp {lead}
try collection on non-Wild symbols

## AssocOp._matches_commutative#while:expr not in saw/if:i == 0/break {trail}
if we didn't continue, there is nothing more to do

## AssocOp._has_matcher {doc}
Helper for .has() that checks for containment of
        subexpressions within an expr by using sets of args
        of similar nodes, e.g. x + 1 in x + y + 1 checks
        to see that {x, 1} & {x, y, 1} == {x, 1}
        

## AssocOp._has_matcher._ncsplit#assign:cpart, ncpart {lead}
this is not the same as args_cnc because here
we don't assume expr is a Mul -- hence deal with args --
and always return a set.

## AssocOp._eval_evalf {doc}

        Evaluate the parts of self that are numbers; if the whole thing
        was a number with no functions it would have been evaluated, but
        it wasn't so we must judiciously extract the numbers and reconstruct
        the object. This is *not* simply replacing numbers with evaluated
        numbers. Numbers should be handled in the largest pure-number
        expression as possible. So the code below separates ``self`` into
        number and non-number parts and evaluates the number parts and
        walks the args of the non-number part recursively (doing the same
        thing).
        

## AssocOp._eval_evalf#if:isinstance(self, (Mul, Add))/if:not (tail is self.identity or isinstance(x, AssocOp) and x.is_Function or x is self.identity and isinstance(tail, AssocOp)) {lead}
if x is an AssocOp Function then the _evalf below will
call _eval_evalf (here) so we must break the recursion

## AssocOp._eval_evalf#if:isinstance(self, (Mul, Add))/if:not (tail is self.identity or isinstance(x, AssocOp) and x.is_Function or x is self.identity and isinstance(tail, AssocOp))/assign:x {lead}
here, we have a number so we just call to _evalf with prec;
prec is not the same as n, it is the binary precision so
that's why we don't call to evalf.

## AssocOp._eval_evalf#if:isinstance(self, (Mul, Add))/if:not (tail is self.identity or isinstance(x, AssocOp) and x.is_Function or x is self.identity and isinstance(tail, AssocOp))/for:a in tail_args/assign:newa {lead}
here we call to _eval_evalf since we don't know what we
are dealing with and all other _eval_evalf routines should
be doing the same thing (i.e. taking binary prec and
finding the evalf-able args)

## AssocOp._eval_evalf#assign:args {lead}
this is the same as above, but there were no pure-number args to
deal with

## LatticeOp.__new__#try/assign:_args {lead}
/!\ args is a generator and _new_args_filter
must be careful to handle as such; this
is done so short-circuiting can be done
without having to sympify all values

## LatticeOp.__new__#if:not _args/else/assign:obj {lead}
XXX in almost every other case for __new__, *_args is
passed along, but the expectation here is for _args

## LatticeOp._new_args_filter {doc}
Generator filtering args

## LatticeOp.make_args {doc}

        Return a set of args such that cls(*arg_set) == expr.
        

## AssocOpDispatcher.register_handlerclass {doc}

        Register the handler class for two classes, in both straight and reversed order.

        Paramteters
        ===========

        classes : tuple of two types
            Classes who are compared with each other.

        typ:
            Class which is registered to represent *cls1* and *cls2*.
            Handler method of *self* must be implemented in this class.
        

## AssocOpDispatcher.__call__ {doc}

        Parameters
        ==========

        *args :
            Arguments which are operated
        

## AssocOpDispatcher.__call__#return {lead}
no need to sympify again

## AssocOpDispatcher.dispatch {doc}

        Select the handler class, and return its handler method.
        

## AssocOpDispatcher.dispatch#if:len(handlers) == 1 {lead}
Quick exit for the case where all handlers are same

## AssocOpDispatcher.dispatch#for:i, typ in enumerate(handlers) {lead}
Recursively select with registered binary priority

## AssocOpDispatcher.dispatch#return {lead}
return handler class
