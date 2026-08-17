---
style: plain
---

## <module> {doc}
Helpers for OpenMP support during the build.

## <module> {lead}
This code is adapted for a large part from the astropy openmp helpers, which

## get_openmp_flag#if:sys.platform == "win32"/elif:sys.platform == "darwin" and "openmp" in os.getenv("CPPFLAGS", "")/return {lead}
-fopenmp can't be passed as compile flag when using Apple-clang.
OpenMP support has to be enabled during preprocessing.

For example, our macOS wheel build jobs use the following environment
variables to build with Apple-clang and the brew installed "libomp":

export CPPFLAGS="$CPPFLAGS -Xpreprocessor -fopenmp"
export CFLAGS="$CFLAGS -I/usr/local/opt/libomp/include"
export CXXFLAGS="$CXXFLAGS -I/usr/local/opt/libomp/include"
export LDFLAGS="$LDFLAGS -Wl,-rpath,/usr/local/opt/libomp/lib
                         -L/usr/local/opt/libomp/lib -lomp"

## get_openmp_flag#return {lead}
Default flag for GCC and clang:

## check_openmp_support {doc}
Check whether OpenMP test code can be compiled and run

## check_openmp_support#if:"PYODIDE_PACKAGE_ABI" in os.environ/return {lead}
Pyodide doesn't support OpenMP

## check_openmp_support#if:extra_preargs is not None/assign:extra_preargs~2 {lead}
FIXME: temporary fix to link against system libraries on linux
"-Wl,--sysroot=/" should be removed

## check_openmp_support#try/if:output and "nthreads=" in output[0]/elif:"PYTHON_CROSSENV" in os.environ/assign:openmp_supported {lead}
Since we can't run the test program when cross-compiling
assume that openmp is supported if the program can be
compiled.

## check_openmp_support#try/except:Exception/assign:openmp_supported {lead}
We could be more specific and only catch: CompileError, LinkError,
and subprocess.CalledProcessError.
setuptools introduced CompileError and LinkError, but that requires
version 61.1. Even the latest version of Ubuntu (22.04LTS) only
ships with 59.6. So for now we catch all exceptions and reraise a
generic exception with the original error message instead:
