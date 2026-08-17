---
style: plain
---

## _cmp_raises_type_error {doc}
__cmp__ implementation which raises TypeError. Used
    by Approx base classes to implement only == and != and raise a
    TypeError for other comparisons.

    Needed in Python 2 only, Python 3 all it takes is not implementing the
    other operators at all.
    

## ApproxBase {lead}
builtin pytest.approx helper

## ApproxBase {doc}

    Provide shared utilities for making approximate comparisons between numbers
    or sequences of numbers.
    

## ApproxBase.__array_ufunc__ {lead}
Tell numpy to use our `__eq__` operator instead of its.

## ApproxBase._yield_comparisons {doc}

        Yield all the pairs of numbers to be compared.  This is used to
        implement the `__eq__` method.
        

## ApproxBase._check_type {doc}

        Raise a TypeError if the expected value is not a valid type.
        

## ApproxBase._check_type#pass {lead}
This is only a concern if the expected value is a sequence.  In every
other case, the approx() function ensures that the expected value has
a numeric type.  For this reason, the default is to do nothing.  The
classes that deal with sequences should reimplement this method to
raise if there are any non-numeric elements in the sequence.

## ApproxNumpy {doc}

    Perform approximate comparisons where the expected value is numpy array.
    

## ApproxNumpy.__eq__#if:not np.isscalar(actual) {lead}
self.expected is supposed to always be an array here

## ApproxNumpy._yield_comparisons#if:np.isscalar(actual) {lead}
`actual` can either be a numpy array or a scalar, it is treated in
`__eq__` before being passed to `ApproxBase.__eq__`, which is the
only method that calls this one.

## ApproxMapping {doc}

    Perform approximate comparisons where the expected value is a mapping with
    numeric values (the keys can be anything).
    

## ApproxSequencelike {doc}

    Perform approximate comparisons where the expected value is a sequence of
    numbers.
    

## ApproxScalar {doc}

    Perform approximate comparisons where the expected value is a single number.
    

## ApproxScalar.__repr__ {doc}

        Return a string communicating both the expected value and the tolerance
        for the comparison being made, e.g. '1.0 +- 1e-6'.  Use the unicode
        plus/minus symbol if this is python3 (it's too hard to get right for
        python2).
        

## ApproxScalar.__repr__#if:math.isinf(self.expected) {lead}
Infinities aren't compared using tolerances, so don't show a
tolerance.

## ApproxScalar.__repr__#try {lead}
If a sensible tolerance can't be calculated, self.tolerance will
raise a ValueError.  In this case, display '???'.

## ApproxScalar.__eq__ {doc}

        Return true if the given value is equal to the expected value within
        the pre-specified tolerance.
        

## ApproxScalar.__eq__#if:_is_numpy_array(actual)/return {lead}
Call ``__eq__()`` manually to prevent infinite-recursion with
numpy<1.13.  See #3748.

## ApproxScalar.__eq__#if:actual == self.expected {lead}
Short-circuit exact equality.

## ApproxScalar.__eq__#if:math.isnan(abs(self.expected)) {lead}
Allow the user to control whether NaNs are considered equal to each
other or not.  The abs() calls are for compatibility with complex
numbers.

## ApproxScalar.__eq__#if:math.isinf(abs(self.expected)) {lead}
Infinity shouldn't be approximately equal to anything but itself, but
if there's a relative tolerance, it will be infinite and infinity
will seem approximately equal to everything.  The equal-to-itself
case would have been short circuited above, so here we can just
return false if the expected value is infinite.  The abs() call is
for compatibility with complex numbers.

## ApproxScalar.__eq__#return {lead}
Return true if the two numbers are within the tolerance.

## ApproxScalar.tolerance {doc}

        Return the tolerance for the comparison.  This could be either an
        absolute tolerance or a relative tolerance, depending on what the user
        specified or which would be larger.
        

## ApproxScalar.tolerance#assign:absolute_tolerance {lead}
Figure out what the absolute tolerance should be.  ``self.abs`` is
either None or a value specified by the user.

## ApproxScalar.tolerance#if:self.rel is None {lead}
If the user specified an absolute tolerance but not a relative one,
just return the absolute tolerance.

## ApproxScalar.tolerance#assign:relative_tolerance {lead}
Figure out what the relative tolerance should be.  ``self.rel`` is
either None or a value specified by the user.  This is done after
we've made sure the user didn't ask for an absolute tolerance only,
because we don't want to raise errors about the relative tolerance if
we aren't even going to use it.

## ApproxScalar.tolerance#return {lead}
Return the larger of the relative and absolute tolerances.

## ApproxDecimal {doc}

    Perform approximate comparisons where the expected value is a decimal.
    

## approx#assign:__tracebackhide__ {lead}
Delegate the comparison to a class that knows how to deal with the type
of the expected value (e.g. int, float, list, dict, numpy.array, etc).

The primary responsibility of these classes is to implement ``__eq__()``
and ``__repr__()``.  The former is used to actually check if some
"actual" value is equivalent to the given expected value within the
allowed tolerance.  The latter is used to show the user the expected
value and tolerance, in the case that a test failed.

The actual logic for making approximate comparisons can be found in
ApproxScalar, which is used to compare individual numbers.  All of the
other Approx classes eventually delegate to this class.  The ApproxBase
class provides some convenient methods and overloads, but isn't really
essential.

## _is_numpy_array {doc}

    Return true if the given object is a numpy array.  Make a special effort to
    avoid importing numpy unless it's really necessary.
    

## raises {lead}
builtin pytest.raises helper

## raises#if:not args/elif:isinstance(args[0], str)/try {lead}
print "raises frame scope: %r" % frame.f_locals

## raises#if:not args/elif:isinstance(args[0], str)/try/call:exec/arg:code {post}
XXX didn't mean f_globals == f_locals something special?
    this is destroyed here ...
