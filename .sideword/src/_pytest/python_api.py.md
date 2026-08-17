---
style: plain
---

## ApproxBase {lead}
builtin pytest.approx helper

## ApproxBase {doc}
Provide shared utilities for making approximate comparisons between
    numbers or sequences of numbers.

## ApproxBase.__array_ufunc__ {lead}
Tell numpy to use our `__eq__` operator instead of its.

## ApproxBase.__hash__ {lead}
Ignore type because of https://github.com/python/mypy/issues/4266.

## ApproxBase._yield_comparisons {doc}
Yield all the pairs of numbers to be compared.

        This is used to implement the `__eq__` method.
        

## ApproxBase._check_type {doc}
Raise a TypeError if the expected value is not a valid type.

## ApproxBase._check_type {post}
This is only a concern if the expected value is a sequence.  In every
other case, the approx() function ensures that the expected value has
a numeric type.  For this reason, the default is to do nothing.  The
classes that deal with sequences should reimplement this method to
raise if there are any non-numeric elements in the sequence.

## _recursive_sequence_map {doc}
Recursively map a function over a sequence of arbitrary depth

## ApproxNumpy {doc}
Perform approximate comparisons where the expected value is numpy array.

## ApproxNumpy._repr_compare.get_value_from_nested_list {doc}

            Helper function to get the value out of a nested list, given an n-dimensional index.
            This mimics numpy's indexing, but for raw nested python lists.
            

## ApproxNumpy.__eq__#if:not np.isscalar(actual) {lead}
self.expected is supposed to always be an array here.

## ApproxNumpy._yield_comparisons#if:np.isscalar(actual) {lead}
`actual` can either be a numpy array or a scalar, it is treated in
`__eq__` before being passed to `ApproxBase.__eq__`, which is the
only method that calls this one.

## ApproxMapping {doc}
Perform approximate comparisons where the expected value is a mapping
    with numeric values (the keys can be anything).

## ApproxSequenceLike {doc}
Perform approximate comparisons where the expected value is a sequence of numbers.

## ApproxScalar {doc}
Perform approximate comparisons where the expected value is a single number.

## ApproxScalar.DEFAULT_ABSOLUTE_TOLERANCE {lead}
Using Real should be better than this Union, but not possible yet:
https://github.com/python/typeshed/pull/3108

## ApproxScalar.__repr__ {doc}
Return a string communicating both the expected value and the
        tolerance for the comparison being made.

        For example, ``1.0 ± 1e-6``, ``(3+4j) ± 5e-6 ∠ ±180°``.
        

## ApproxScalar.__repr__#if:(not isinstance(self.expected, (Complex, Decimal))) or math.isinf( abs(self.expected) ) {lead}
Don't show a tolerance for values that aren't compared using
tolerances, i.e. non-numerics and infinities. Need to call abs to
handle complex numbers, e.g. (inf + 1j).

## ApproxScalar.__repr__#try {lead}
If a sensible tolerance can't be calculated, self.tolerance will
raise a ValueError.  In this case, display '???'.

## ApproxScalar.__eq__ {doc}
Return whether the given value is equal to the expected value
        within the pre-specified tolerance.

## ApproxScalar.__eq__#if:asarray is not None/return {lead}
Call ``__eq__()`` manually to prevent infinite-recursion with
numpy<1.13.  See #3748.

## ApproxScalar.__eq__#if:actual == self.expected {lead}
Short-circuit exact equality.

## ApproxScalar.__eq__#if:not ( isinstance(self.expected, (Complex, Decimal)) and isinstance(actual, (Complex, Decimal)) ) {lead}
If either type is non-numeric, fall back to strict equality.
NB: we need Complex, rather than just Number, to ensure that __abs__,
__sub__, and __float__ are defined.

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

## ApproxScalar.__eq__#assign:result {lead}
Return true if the two numbers are within the tolerance.

## ApproxScalar.__hash__ {lead}
Ignore type because of https://github.com/python/mypy/issues/4266.

## ApproxScalar.tolerance {doc}
Return the tolerance for the comparison.

        This could be either an absolute tolerance or a relative tolerance,
        depending on what the user specified or which would be larger.
        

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
Perform approximate comparisons where the expected value is a Decimal.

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

## approx#if:isinstance(expected, Decimal)/elif:hasattr(expected, "__getitem__") and isinstance(expected, Sized) and not isinstance(expected, STRING_TYPES)/assign:cls {lead}
Type ignored because the error is wrong -- not unreachable.

## approx#if:isinstance(expected, Decimal)/elif:isinstance(expected, Collection) and not isinstance(expected, STRING_TYPES)/assign:msg {lead}
Type ignored because the error is wrong -- not unreachable.

## _is_numpy_array {doc}

    Return true if the given object is implicitly convertible to ndarray,
    and numpy is already imported.
    

## _as_numpy_array {doc}

    Return an ndarray if the given object is implicitly convertible to ndarray,
    and numpy is already imported, otherwise None.
    

## _as_numpy_array#if:np is not None/if:np.isscalar(obj) {lead}
avoid infinite recursion on numpy scalars, which have __array__

## E {lead}
builtin pytest.raises helper

## raises~3#if:not args/else/try/except:expected_exception/assert:e.__traceback__ is not None {lead}
We just caught the exception - there is a traceback.

## <module>#assign:raises.Exception {lead}
This doesn't work with mypy for now. Use fail.Exception instead.

## RaisesContext.__exit__#assign:exc_info {lead}
Cast to narrow the exception type now that it's verified.
