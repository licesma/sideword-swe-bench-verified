---
style: plain
---

## <module> {lead}

Copyright (C) 2007-2009 Cournapeau David <cournape@gmail.com>
              2010 Fabian Pedregosa <fabian.pedregosa@inria.fr>
License: 3-clause BSD

## <module>#try/except:ImportError/import:__builtin__ {lead}
Python 2 compat: just to be able to declare that Python >=3.8 is needed.

## <module>#assign:builtins.__SKLEARN_SETUP__ {lead}
This is a bit (!) hackish: we are setting a global variable so that the main
sklearn __init__ can detect if it is being loaded by the setup routine, to
avoid attempting to load components that aren't built yet.
TODO: can this be simplified or removed since the switch to setuptools
away from numpy.distutils?

## <module>#import:sklearn {lead}
We can actually import a restricted version of sklearn that
does not need the compiled code

## DEFINE_MACRO_NUMPY_C_API {lead}
See: https://numpy.org/doc/stable/reference/c-api/deprecations.html

## USE_NEWEST_NUMPY_C_API {lead}
XXX: add new extensions to this list when they
are not using the old NumPy C API (i.e. version 1.7)
TODO: when Cython>=3.0 is used, make sure all Cython extensions
use the newest NumPy C API by `#defining` `NPY_NO_DEPRECATED_API` to be
`NPY_1_7_API_VERSION`, and remove this list.

## CleanCommand {lead}
Custom clean command to remove build artifacts

## CleanCommand.run#assign:cwd {lead}
Remove c files if we are not within a sdist package

## build_ext_subclass {lead}
Custom build_ext command to set OpenMP compile flags depending on os and
compiler. Also makes it possible to set the parallelism level via
and environment variable (useful for the wheel building CI).
build_ext has to be imported after setuptools

## build_ext_subclass.finalize_options#call:build_ext.finalize_options/arg:self {post}
Do not override self.parallel if already defined by
command-line flag (--parallel or -j)

## build_ext_subclass.run#call:self.run_command {lead}
Specifying `build_clib` allows running `python setup.py develop`
fully from a fresh clone.

## check_package_status {doc}

    Returns a dictionary containing a boolean specifying whether given package
    is up-to-date, along with the version string (empty string if
    not installed).
    

## extension_config#key:svm/item:{ "sources": ["_newrand.pyx"], "include_np": True, "include_dirs": [join("src", "newrand")], "language": "c++", "extra_compile_args": ["-std=c++11"], }/key:extra_compile_args {lead}
Use C++11 random number generator fix

## libraries {lead}
Paths in `libraries` must be relative to the root directory because `libraries` is
passed directly to `setup`

## libraries#item:( "libsvm-skl", { "sources": [ join("sklearn", "svm", "src", "libsvm", "libsvm_template.cpp"), ], "depends": [ join("sklearn", "svm", "src", "libsvm", "svm.cpp"), join("sklearn", "svm", "src", "libsvm", "svm.h"), join("sklearn", "svm", "src", "newrand", "newrand.h"), ], "extra_compiler_args": ["-std=c++11"], "extra_link_args": ["-lstdc++"], }, )/item:{ "sources": [ join("sklearn", "svm", "src", "libsvm", "libsvm_template.cpp"), ], "depends": [ join("sklearn", "svm", "src", "libsvm", "svm.cpp"), join("sklearn", "svm", "src", "libsvm", "svm.h"), join("sklearn", "svm", "src", "newrand", "newrand.h"), ], "extra_compiler_args": ["-std=c++11"], "extra_link_args": ["-lstdc++"], }/key:extra_compiler_args {lead}
Use C++11 to use the random number generator fix

## libraries#item:( "liblinear-skl", { "sources": [ join("sklearn", "svm", "src", "liblinear", "linear.cpp"), join("sklearn", "svm", "src", "liblinear", "tron.cpp"), ], "depends": [ join("sklearn", "svm", "src", "liblinear", "linear.h"), join("sklearn", "svm", "src", "liblinear", "tron.h"), join("sklearn", "svm", "src", "newrand", "newrand.h"), ], "extra_compiler_args": ["-std=c++11"], "extra_link_args": ["-lstdc++"], }, )/item:{ "sources": [ join("sklearn", "svm", "src", "liblinear", "linear.cpp"), join("sklearn", "svm", "src", "liblinear", "tron.cpp"), ], "depends": [ join("sklearn", "svm", "src", "liblinear", "linear.h"), join("sklearn", "svm", "src", "liblinear", "tron.h"), join("sklearn", "svm", "src", "newrand", "newrand.h"), ], "extra_compiler_args": ["-std=c++11"], "extra_link_args": ["-lstdc++"], }/key:extra_compiler_args {lead}
Use C++11 to use the random number generator fix

## configure_extension_modules#if:"sdist" in sys.argv or "--help" in sys.argv {lead}
Skip cythonization as we do not want to include the generated
C/C++ files in the release tarballs as they are not necessarily
forward compatible with future versions of Python for instance.

## configure_extension_modules#if:os.name == "posix"~2/if:build_with_debug_symbols/else/call:default_extra_compile_args.append {lead}
Setting -g0 will strip symbols, reducing the binary size of extensions

## configure_extension_modules#for:submodule, extensions in extension_config.items()/for:extension in extensions/assign:tempita_sources {lead}
Generate files with Tempita

## configure_extension_modules#for:submodule, extensions in extension_config.items()/for:extension in extensions/for:source in extension["sources"]/call:tempita_sources.append {lead}
`source` is a Tempita file

## configure_extension_modules#for:submodule, extensions in extension_config.items()/for:extension in extensions/for:source in extension["sources"]/if:os.path.splitext(new_source_path)[-1] == ".pxd" {lead}
Do not include pxd files that were generated by tempita

## configure_extension_modules#for:submodule, extensions in extension_config.items()/for:extension in extensions/assign:source_name {lead}
By convention, our extensions always use the name of the first source

## configure_extension_modules#for:submodule, extensions in extension_config.items()/for:extension in extensions/assign:include_dirs {lead}
Make paths start from the root directory

## setup_package#assign:metadata/arg:zip_safe {trail}
the package can run out of an .egg file
