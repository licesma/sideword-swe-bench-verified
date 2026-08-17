---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## __all__ {trail}
nothing is publicly scoped

## vectorize_redshift_method {doc}
Vectorize a method of redshift(s).

    Parameters
    ----------
    func : callable or None
        method to wrap. If `None` returns a :func:`functools.partial`
        with ``nin`` loaded.
    nin : int
        Number of positional redshift arguments.

    Returns
    -------
    wrapper : callable
        :func:`functools.wraps` of ``func`` where the first ``nin``
        arguments are converted from |Quantity| to :class:`numpy.ndarray`.
    

## vectorize_redshift_method#if:func is None {lead}
allow for pie-syntax & setting nin

## vectorize_redshift_method.wrapper {doc}

        :func:`functools.wraps` of ``func`` where the first ``nin``
        arguments are converted from |Quantity| to `numpy.ndarray` or scalar.
        

## vectorize_redshift_method.wrapper#assign:zs {lead}
process inputs
TODO! quantity-aware vectorization can simplify this.

## vectorize_redshift_method.wrapper#if:all(isinstance(z, (Number, np.generic)) for z in zs) {lead}
scalar inputs

## vectorize_redshift_method.wrapper#return {lead}
non-scalar. use vectorized func

## vectorize_redshift_method#assign:wrapper.__vectorized__/arg:func {trail}
attach vectorized function

## vectorize_redshift_method#assign:wrapper.__vectorized__/arg:func {post}
TODO! use frompyfunc when can solve return type errors

## aszarr {doc}

    Redshift as a `~numbers.Number` or `~numpy.ndarray` / |Quantity| / |Column|.
    Allows for any ndarray ducktype by checking for attribute "shape".
    

## aszarr#if:isinstance(z, (Number, np.generic)) {trail}
scalars

## aszarr#if:isinstance(z, (Number, np.generic))/elif:hasattr(z, "shape") {trail}
ducktypes NumPy array

## aszarr#if:isinstance(z, (Number, np.generic))/elif:hasattr(z, "shape")/if:hasattr(z, "unit") {trail}
Quantity Column

## aszarr#if:isinstance(z, (Number, np.generic))/elif:hasattr(z, "shape")/if:hasattr(z, "unit")/return {trail}
for speed only use enabled equivs

## aszarr#return {lead}
not one of the preferred types: Number / array ducktype
