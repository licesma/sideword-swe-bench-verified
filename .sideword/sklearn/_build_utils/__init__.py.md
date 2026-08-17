---
style: plain
---

## <module> {doc}

Utilities useful during the build.


## <module> {lead}
author: Andy Mueller, Gael Varoquaux
license: BSD

## CYTHON_MIN_VERSION {lead}
on conda, this is the latest for python 3.5

## get_blas_info.atlas_not_found#for:x in def_macros/if:x[0] == "NO_ATLAS_INFO"/return {lead}
if x[1] != 1 we should have lapack
how do we do that now?

## get_blas_info.atlas_not_found#for:x in def_macros/if:x[0] == "ATLAS_INFO"/if:"None" in x[1]/return {lead}
this one turned up on FreeBSD

## build_from_c_and_cpp_files {doc}
Modify the extensions to build from the .c and .cpp files.

    This is useful for releases, this way cython is not required to
    run python setup.py install.
    

## maybe_cythonize_extensions {doc}
Tweaks for building extensions between release and development mode.
