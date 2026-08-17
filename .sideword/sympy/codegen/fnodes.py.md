---
style: plain
---

## <module> {doc}

AST nodes specific to Fortran.

The functions defined in this module allows the user to express functions such as ``dsign``
as a SymPy function for symbolic manipulation.


## elemental#arg:'elemental' {trail}
(all elemental procedures are also pure)

## Extent.__new__#if:len(args) == 2/elif:len(args) == 0 or (len(args) == 1 and args[0] in (':', None))/return/arg:cls {trail}
assumed shape

## assumed_extent {trail}
or Extent(':'), Extent(None)

## reshape {doc}
 Creates an AST node for a function call to Fortran's "reshape(...)"

    Parameters
    ==========

    source : Symbol or String
    shape : ArrayExpr

    

## isign {doc}
 Fortran sign intrinsic for integer arguments. 

## dsign {doc}
 Fortran sign intrinsic for double precision arguments. 

## cmplx {doc}
 Fortran complex conversion function. 

## cmplx.nargs {trail}
may be extended to (2, 3) at a later point

## kind {doc}
 Fortran kind function. 

## merge {doc}
 Fortran merge function 

## literal_sp {doc}
 Fortran single precision real literal 

## literal_dp {doc}
 Fortran double precision real literal 
