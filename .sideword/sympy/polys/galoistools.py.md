---
style: plain
---

## <module> {doc}
Dense univariate polynomials with coefficients in Galois fields. 

## _gf_pow_pnm1d2 {doc}

    utility function for ``gf_edf_zassenhaus``
    Compute ``f**((p**n - 1) // 2)`` in ``GF(p)[x]/(g)``
    ``f**((p**n - 1) // 2) = (f*f**p*...*f**(p**n - 1))**((p - 1) // 2)``
    

## _gf_trace_map {doc}

    utility for ``gf_edf_shoup``
    

## gf_ddf_shoup#assign:U {lead}
U[i] = x**(p**i)

## gf_ddf_shoup#assign:V {lead}
V[i] = x**(p**(k*(i+1)))

## _factor_methods#key:berlekamp {trail}
``p`` : small

## _factor_methods#key:zassenhaus {trail}
``p`` : medium

## _factor_methods#key:shoup {trail}
``p`` : large
