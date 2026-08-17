---
style: plain
---

## configuration#call:config.add_library {lead~1}
Section LibSVM

## configuration#call:config.add_library {lead~2}
we compile both libsvm and libsvm_sparse

## configuration#call:config.add_library/arg:extra_link_args {lead}
Force C++ linking in case gcc is picked up instead
of g++ under windows with some versions of MinGW

## configuration#assign:cblas_libs, blas_info {lead}
liblinear module

## configuration#call:config.add_extension~2 {lead}
extra_compile_args=['-O0 -fno-inline'],

## configuration#assign:libsvm_sparse_sources {lead~1}
end liblinear module

## configuration#assign:libsvm_sparse_sources {lead~2}
this should go *after* libsvm-skl
