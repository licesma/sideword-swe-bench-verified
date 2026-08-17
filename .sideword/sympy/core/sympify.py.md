---
style: plain
---

## <module> {doc}
sympify -- convert objects SymPy internal format

## _sympy_converter {lead}
holds the conversions defined in SymPy itself, i.e. non-user defined conversions

## _external_converter {lead}
alias for clearer use in the library

## _is_numpy_instance {doc}

    Checks if an object is an instance of a type from the numpy module.
    

## _is_numpy_instance#return {lead}
This check avoids unnecessarily importing NumPy.  We check the whole
__mro__ in case any base type is a numpy type.

## _convert_numpy_types {doc}

    Converts a numpy datatype input to an appropriate SymPy type.
    

## _convert_numpy_types#if:not isinstance(a, np.floating)/else/try/assign:a {lead}
E.g. double precision means prec=53 but nmant=52
Leading bit of mantissa is always 1, so is not stored

## sympify#assign:is_sympy {lead}
XXX: If a is a Basic subclass rather than instance (e.g. sin rather than
sin(x)) then a.__sympy__ will be the property. Only on the instance will
a.__sympy__ give the *value* of the property (True). Since sympify(sin)
was used for a long time we allow it to pass. However if strict=True as
is the case in internal calls to _sympify then we only allow
is_sympy=True.

https://github.com/sympy/sympy/issues/20124

## sympify#for:superclass in getmro(cls) {lead}
Check if there exists a converter for any of the types in the mro

## sympify#for:superclass in getmro(cls)/assign:conv {lead}
First check for user defined converters

## sympify#for:superclass in getmro(cls)/if:conv is None/assign:conv {lead}
if none exists, check for SymPy defined converters

## sympify#if:_is_numpy_instance(a) {lead}
Support for basic numpy datatypes

## sympify#if:_sympy_ is not None/try/except:AttributeError {lead}
XXX: Catches AttributeError: 'SymPyConverter' object has no
attribute 'tuple'
This is probably a bug somewhere but for now we catch it here.

## sympify#if:not strict/assign:flat {lead}
Put numpy array conversion _before_ float/int, see
<https://github.com/sympy/sympy/issues/13924>.

## sympify#if:not strict/if:flat is not None/if:shape is not None/return/arg:a.flat {trail}
works with e.g. NumPy arrays

## sympify#if:not isinstance(a, str)~1/if:_is_numpy_instance(a)/if:isinstance(a, np.ndarray)/if:a.ndim == 0 {lead}
Scalar arrays (those with zero dimensions) have sympify
called on the scalar element.

## sympify#if:not isinstance(a, str)~1/if:_is_numpy_instance(a)/else/for:coerce in (float, int) {lead}
float and int can coerce size-one numpy arrays to their lone
element.  See issue https://github.com/numpy/numpy/issues/10404.

## sympify#if:iterable(a)/try/except:TypeError/pass {lead}
Not all iterables are rebuildable with their type.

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

## kernS#for:i in range(2)/try/except:TypeError {trail}
the kern might cause unknown errors...

## kernS#for:i in range(2)/try/except:TypeError/if:hit/assign:s {trail}
maybe it didn't like the kern; use un-kerned s

## kernS#for:i in range(2)/try/except:TypeError/assign:expr/arg:s {trail}
let original error raise

## kernS#return {lead}
hope that kern is not there anymore

## <module>#import:.basic {lead}
Avoid circular import
