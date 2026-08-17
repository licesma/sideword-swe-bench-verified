---
style: plain
---

## <module> {doc}

Utilities useful during the build.


## <module> {lead}
author: Andy Mueller, Gael Varoquaux
license: BSD

## _check_cython_version#try/except:ModuleNotFoundError/raise:ModuleNotFoundError {lead}
Re-raise with more informative error message instead:

## cythonize_extensions {doc}
Check that a recent Cython is available and cythonize extensions

## cythonize_extensions#call:basic_check_build {lead}
Fast fail before cythonization if compiler fails compiling basic test
code even without OpenMP

## cythonize_extensions#assign:sklearn._OPENMP_SUPPORTED {lead}
check simple compilation with OpenMP. If it fails scikit-learn will be
built without OpenMP and the test test_openmp_supported in the test suite
will fail.
`check_openmp_support` compiles a small test program to see if the
compilers are properly configured to build with OpenMP. This is expensive
and we only want to call this function once.
The result of this check is cached as a private attribute on the sklearn
module (only at build-time) to be used twice:
- First to set the value of SKLEARN_OPENMP_PARALLELISM_ENABLED, the
  cython build-time variable passed to the cythonize() call.
- Then in the build_ext subclass defined in the top-level setup.py file
  to actually build the compiled extensions with OpenMP flags if needed.

## cythonize_extensions#assign:cython_enable_debug_directives {lead}
Additional checks for Cython

## cythonize_extensions#if:parse(Cython.__version__) > parse("3.0.0a11") {lead~1}
TODO: once Cython 3 is released and we require Cython>=3 we should get
rid of the `legacy_implicit_noexcept` directive.
This should mostly consist in:

  - ensuring nogil is at the end of function signature,
  e.g. replace "nogil except -1" by "except -1 nogil".

  - "noexcept"-qualifying Cython and externalized C interfaces
  which aren't raising nor propagating exceptions.

## cythonize_extensions#if:parse(Cython.__version__) > parse("3.0.0a11") {lead~2}

See: https://github.com/cython/cython/issues/5088 for more details

## gen_from_templates {doc}
Generate cython files from a list of templates

## gen_from_templates#import:Cython {lead}
Lazy import because cython is not a runtime dependency.

## gen_from_templates#for:template in templates/if:not ( os.path.exists(outfile) and os.stat(template).st_mtime < os.stat(outfile).st_mtime ) {lead}
if the template is not updated, no need to output the cython file
