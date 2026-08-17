---
style: plain
---

## <module> {doc}

Provides functionality for multidimensional usage of scalar-functions.

Read the vectorize docstring for more details.


## apply_on_element {doc}

    Returns a structure with the same dimension as the specified argument,
    where each basic element is replaced by the function f applied on it. All
    other arguments stay the same.
    

## apply_on_element#if:isinstance(n, int) {lead}
Get the specified argument.

## apply_on_element.f_reduced {lead}
Define reduced function that is only dependend of the specified argument.

## apply_on_element#return {lead}
f_reduced will call itself recursively so that in the end f is applied to
all basic elements.

## iter_copy {doc}

    Returns a copy of an iterable object (also copying all embedded iterables).
    

## structure_copy {doc}

    Returns a copy of the given structure (numpy-array, list, iterable, ..).
    

## vectorize.__init__ {doc}

        The given numbers and strings characterize the arguments that will be
        treated as data structures, where the decorated function will be applied
        to every single element.
        If no argument is given, everything is treated multidimensional.
        

## vectorize.__call__ {doc}

        Returns a wrapper for the one-dimensional function that can handle
        multidimensional arguments.
        

## vectorize.__call__.wrapper#if:self.mdargs {lead}
Get arguments that should be treated multidimensional

## vectorize.__call__.wrapper#for:n in mdargs/if:hasattr(entry, "__iter__")/if:is_arg {lead}
Create now a copy of the given array and manipulate then
the entries directly.
