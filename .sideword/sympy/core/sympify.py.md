---
style: plain
---

## <module> {doc}
sympify -- convert objects SymPy internal format

## converter {trail}
See sympify docstring.

## _convert_numpy_types {doc}

    Converts a numpy datatype input to an appropriate sympy type.
    

## _convert_numpy_types#if:not isinstance(a, np.floating)/else/try/assign:a {lead}
E.g. double precision means prec=53 but nmant=52
Leading bit of mantissa is always 1, so is not stored

## sympify#try~1/except:TypeError {trail}
Type of a is unhashable

## sympify#if:cls is None/assign:cls/arg:a {trail}
Probably an old-style class

## sympify#if:type(a).__module__ == 'numpy' {lead}
Support for basic numpy datatypes
Note that this check exists to avoid importing NumPy when not necessary

## sympify#if:_sympy_ is not None/try/except:AttributeError {lead}
XXX: Catches AttributeError: 'SympyConverter' object has no
attribute 'tuple'
This is probably a bug somewhere but for now we catch it here.

## sympify#if:not strict/assign:flat {lead}
Put numpy array conversion _before_ float/int, see
<https://github.com/sympy/sympy/issues/13924>.

## sympify#if:not strict/if:flat is not None/if:shape is not None/return/arg:a.flat {trail}
works with e.g. NumPy arrays

## sympify#if:not isinstance(a, string_types)/for:coerce in (float, int)/try~1/except:AttributeError {lead}
XXX: AttributeError only needed here for Py2

## sympify#if:iterable(a)/try/except:TypeError/pass {lead}
Not all iterables are rebuildable with their type.

## sympify#if:isinstance(a, dict)/try/except:TypeError/pass {lead}
Not all iterables are rebuildable with their type.

## sympify#try~3 {lead}
At this point we were given an arbitrary expression
which does not inherit from Basic and doesn't implement
_sympy_ (which is a canonical and robust way to convert
anything to SymPy expression).

As a last chance, we try to take "a"'s normal form via unicode()
and try to parse it. If it fails, then we have no luck and
return an exception

## kernS#if:'(' in s and not quoted/assign:s~1 {lead}
strip all space from s

## kernS#if:'(' in s and not quoted/assign:s~2 {lead}
now use space to represent a symbol that
will
step 1. turn potential 2-arg Muls into 3-arg versions
1a. *( -> * *(

## kernS#if:'(' in s and not quoted/assign:s~3 {lead}
1b. close up exponentials

## kernS#if:'(' in s and not quoted/assign:target {lead}
2. handle the implied multiplication of a negated
parenthesized expression in two steps
2a:  -(...)  -->  -( *(...)

## kernS#if:'(' in s and not quoted/assign:i {lead}
2b: double the matching closing parenthesis
-( *(...)  -->  -( *(...))

## kernS#if:'(' in s and not quoted/assert:target.endswith('(') {trail}
assumption below

## kernS#if:'(' in s and not quoted/while:True/assign:i {trail}
the first char after 2nd )

## kernS#if:'(' in s and not quoted/if:' ' in s/assign:kern {lead}
get a unique kern

## kernS#for:i in range(2)/try/except:* {trail}
the kern might cause unknown errors, so use bare except

## kernS#for:i in range(2)/try/except:*/if:hit/assign:s {trail}
maybe it didn't like the kern; use un-kerned s

## kernS#for:i in range(2)/try/except:*/assign:expr/arg:s {trail}
let original error raise

## kernS#return {lead}
hope that kern is not there anymore
