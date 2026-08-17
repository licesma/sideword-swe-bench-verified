---
style: plain
---

## <module> {doc}
Helpers for OpenMP support during the build.

## <module> {lead}
This code is adapted for a large part from the astropy openmp helpers, which

## get_openmp_flag#if:sys.platform == "win32" and ('icc' in compiler or 'icl' in compiler)/elif:sys.platform == "darwin" and 'openmp' in os.getenv('CPPFLAGS', '')/return {lead}
-fopenmp can't be passed as compile flag when using Apple-clang.
OpenMP support has to be enabled during preprocessing.

For example, our macOS wheel build jobs use the following environment
variables to build with Apple-clang and the brew installed "libomp":

export CPPFLAGS="$CPPFLAGS -Xpreprocessor -fopenmp"
export CFLAGS="$CFLAGS -I/usr/local/opt/libomp/include"
export CXXFLAGS="$CXXFLAGS -I/usr/local/opt/libomp/include"
export LDFLAGS="$LDFLAGS -L/usr/local/opt/libomp/lib -lomp"
export DYLD_LIBRARY_PATH=/usr/local/opt/libomp/lib

## get_openmp_flag#return {lead}
Default flag for GCC and clang:

## check_openmp_support {doc}
Check whether OpenMP test code can be compiled and run

## check_openmp_support#if:os.getenv('SKLEARN_NO_OPENMP')/return {lead}
Build explicitly without OpenMP support

## check_openmp_support#with:tempfile.TemporaryDirectory()/try/with:open('test_openmp.c', 'w') {lead}
Write test program

## check_openmp_support#with:tempfile.TemporaryDirectory()/try/assign:openmp_flags {lead}
Compile, test program

## check_openmp_support#with:tempfile.TemporaryDirectory()/try/assign:extra_preargs {lead}
Link test program

## check_openmp_support#with:tempfile.TemporaryDirectory()/try/assign:output~1 {lead}
Run test program

## check_openmp_support#with:tempfile.TemporaryDirectory()/try/if:'nthreads=' in output[0] {lead}
Check test program output
