---
style: plain
---

## configuration#call:config.add_subpackage~1 {lead}
submodules with build utilities

## configuration#call:config.add_subpackage~3 {lead}
submodules which do not have their own setup.py
we must manually add sub-submodules & tests

## configuration#call:config.add_subpackage~23 {lead}
submodules which have their own setup.py
leave out "linear_model" and "utils" for now; add them after cblas below

## configuration#call:config.add_extension {lead}
add cython extension module for isotonic regression

## configuration#assign:blas_info {lead}
some libs needs cblas, fortran-compiled BLAS will not be sufficient

## configuration#call:config.add_subpackage~34 {lead}
the following packages depend on cblas, so they have to be build
after the above.

## configuration#call:config.add_subpackage~36 {lead}
add the test directory
