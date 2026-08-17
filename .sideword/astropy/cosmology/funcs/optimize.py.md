---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

Convenience functions for `astropy.cosmology`.


## _z_at_scalar_value {doc}

    Find the redshift ``z`` at which ``func(z) = fval``.
    See :func:`astropy.cosmology.funcs.z_at_value`.
    

## _z_at_scalar_value#if:callable(method) {lead}
Assume custom methods support the same options as default; otherwise user
will see warnings.

## _z_at_scalar_value#if:callable(method) {trail}
can skip callables

## _z_at_scalar_value#assign:fval_zmin, fval_zmax {lead}
fval falling inside the interval of bracketing function values does not
guarantee it has a unique solution, but for Standard Cosmological
quantities normally should (being monotonic or having a single extremum).
In these cases keep solver from returning solutions outside of bracket.

## _z_at_scalar_value#if:callable(method) or str(method).lower() not in {"brent", "golden"} {lead}
Construct bounds (Brent and Golden fail if bounds are not None)

## _z_at_scalar_value.f {lead}
Objective function to minimize.
'Brent' and 'Golden' ignore `bounds` but this keeps the domain witihin the bounds.

## _z_at_scalar_value#assign:res {lead}
Perform the minimization

## _z_at_scalar_value#if:not res.success {lead}
Scipy docs state that `OptimizeResult` always has 'status' and 'message'
attributes, but only `_minimize_scalar_bounded()` seems to have really
implemented them.

## z_at_value#assign:fval {lead}
`fval` can be a Quantity, which isn't (yet) compatible w/ `numpy.nditer`
so we strip it of units for broadcasting and restore the units when
passing the elements to `_z_at_scalar_value`.

## z_at_value#assign:unit/arg:fval {trail}
can be unitless

## z_at_value#assign:zmin/arg:zmin {trail}
must be unitless

## z_at_value#if:not isinstance(bracket, np.ndarray) {lead}
bracket must be an object array (assumed to be correct) or a 'scalar'
bracket: 2 or 3 elt sequence

## z_at_value#if:not isinstance(bracket, np.ndarray) {trail}
'scalar' bracket

## z_at_value#if:not isinstance(bracket, np.ndarray)/if:bracket is not None and len(bracket) not in (2, 3)/else {trail}
munge bracket into a 1-elt object array

## z_at_value#with:np.nditer( [fval, zmin, zmax, ztol, maxfun, bracket, None], flags=["refs_ok"], op_flags=[ *[["readonly"]] * 6, ["writeonly", "allocate", "no_subtype"], ], op_dtypes=(*(None,) * 6, fval.dtype), casting="no", ) {lead~1}
make multi-dimensional iterator for all but `method`, `verbose`

## z_at_value#with:np.nditer( [fval, zmin, zmax, ztol, maxfun, bracket, None], flags=["refs_ok"], op_flags=[ *[["readonly"]] * 6, ["writeonly", "allocate", "no_subtype"], ], op_dtypes=(*(None,) * 6, fval.dtype), casting="no", ) {lead~2}
← inputs  output ↓

## z_at_value#with:np.nditer( [fval, zmin, zmax, ztol, maxfun, bracket, None], flags=["refs_ok"], op_flags=[ *[["readonly"]] * 6, ["writeonly", "allocate", "no_subtype"], ], op_dtypes=(*(None,) * 6, fval.dtype), casting="no", )/for:fv, zmn, zmx, zt, mfe, bkt, zs in it {trail}
← eltwise unpack & eval ↓

## z_at_value#with:np.nditer( [fval, zmin, zmax, ztol, maxfun, bracket, None], flags=["refs_ok"], op_flags=[ *[["readonly"]] * 6, ["writeonly", "allocate", "no_subtype"], ], op_dtypes=(*(None,) * 6, fval.dtype), casting="no", )/for:fv, zmn, zmx, zt, mfe, bkt, zs in it/assign:zs[...]/arg:method {lead}
not broadcasted

## z_at_value#with:np.nditer( [fval, zmin, zmax, ztol, maxfun, bracket, None], flags=["refs_ok"], op_flags=[ *[["readonly"]] * 6, ["writeonly", "allocate", "no_subtype"], ], op_dtypes=(*(None,) * 6, fval.dtype), casting="no", )/assign:result {lead}
since bracket is an object array, the output will be too, so it is
cast to the same type as the function value.

## z_at_value#with:np.nditer( [fval, zmin, zmax, ztol, maxfun, bracket, None], flags=["refs_ok"], op_flags=[ *[["readonly"]] * 6, ["writeonly", "allocate", "no_subtype"], ], op_dtypes=(*(None,) * 6, fval.dtype), casting="no", )/assign:result {trail}
zs
