---
style: plain
---

## <module>#import:numpy {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}
Quantity helpers for the scipy.special ufuncs.

Available ufuncs in this module are at
https://docs.scipy.org/doc/scipy/reference/special.html


## dimensionless_to_dimensionless_sps_ufuncs {lead}
ufuncs that require dimensionless input and give dimensionless output.

## degree_to_dimensionless_sps_ufuncs {lead}
ufuncs that require input in degrees and give dimensionless output.

## two_arg_dimensionless_sps_ufuncs {lead}
ufuncs that require 2 dimensionless inputs and give dimensionless output.
note: 'jv' and 'jn' are aliases in some scipy versions, which will
cause the same key to be written twice, but since both are handled by the
same helper there is no harm done.

## <module>#assign:scipy_special_ufuncs~4 {lead}
ufuncs handled as special cases

## get_scipy_special_helpers#for:name in dimensionless_to_dimensionless_sps_ufuncs/assign:ufunc {lead}
In SCIPY_LT_1_5, erfinv and erfcinv are not ufuncs.

## get_scipy_special_helpers#assign:SCIPY_HELPERS[sps.cbrt] {lead}
ufuncs handled as special cases
