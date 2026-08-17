---
style: plain
---

## <module> {doc}
sympify -- convert objects SymPy internal format

## converter {trail}
See sympify docstring.

## _convert_numpy_types {doc}

    Converts a numpy datatype input to an appropriate sympy type.
    

## sympify#try~1/except:TypeError {trail}
Type of a is unhashable

## sympify#try~2/except:AttributeError {trail}
a is probably an old-style class object

## sympify#if:type(a).__module__ == 'numpy' {lead}
Support for basic numpy datatypes
Note that this check exists to avoid importing NumPy when not necessary

## sympify#try~5/return/arg:a.flat {trail}
works with e.g. NumPy arrays

## sympify#if:iterable(a)/try/except:TypeError/pass {lead}
Not all iterables are rebuildable with their type.

## sympify#if:isinstance(a, dict)/try/except:TypeError/pass {lead}
Not all iterables are rebuildable with their type.

## sympify#try~6 {lead}
At this point we were given an arbitrary expression
which does not inherit from Basic and doesn't implement
_sympy_ (which is a canonical and robust way to convert
anything to SymPy expression).

As a last chance, we try to take "a"'s normal form via unicode()
and try to parse it. If it fails, then we have no luck and
return an exception

## kernS#if:'(' in s/assign:s~1 {lead}
digits*( -> digits*kern*(

## kernS#if:'(' in s/assign:kern2 {lead}
negated parenthetical

## kernS#if:'(' in s/assign:target {lead}
step 1:  -(...)  -->  kern-kern*(...)

## kernS#if:'(' in s/assign:i {lead}
step 2: double the matching closing parenthesis
kern-kern*(...)  -->  kern-kern*(...)kern2

## kernS#if:'(' in s/assign:s~3 {lead}
step 3: put in the parentheses
kern-kern*(...)kern2  -->  (-kern*(...))

## kernS#for:i in range(2)/try/except:* {trail}
the kern might cause unknown errors, so use bare except

## kernS#for:i in range(2)/try/except:*/if:hit/assign:s {trail}
maybe it didn't like the kern; use un-kerned s

## kernS#for:i in range(2)/try/except:*/assign:expr/arg:s {trail}
let original error raise

## kernS#return {lead}
hope that kern is not there anymore
