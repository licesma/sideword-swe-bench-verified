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

## build_from_c_and_cpp_files {doc}
Modify the extensions to build from the .c and .cpp files.

    This is useful for releases, this way cython is not required to
    run python setup.py install.
    

## maybe_cythonize_extensions {doc}
Tweaks for building extensions between release and development mode.

## maybe_cythonize_extensions#if:is_release/else/with:contextlib.suppress(ImportError)/if:LooseVersion(joblib.__version__) > LooseVersion("0.13.0")/assign:n_jobs {lead}
earlier joblib versions don't account for CPU affinity
constraints, and may over-estimate the number of available
CPU particularly in CI (cf loky#114)
