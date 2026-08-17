---
style: plain
---

## <module> {doc}

The Matplotlib build options can be modified with a mplsetup.cfg file. See
mplsetup.cfg.template for more information.


## <module>#import:sys {lead}
NOTE: This file must remain Python 2 compatible for the foreseeable future,
to ensure that we error out properly for people with outdated setuptools
and/or pip.

## py_min_version#item:3 {trail}
minimal supported python version

## since_mpl_version#item:3 {trail}
py_min_version is required since this mpl version

## <module>#call:sys.path.append {lead}
sys.path modified to find setupext.py during pyproject.toml builds.

## mpl_packages {lead}
These are the packages in the order we want to display them.

## has_flag {lead}
From https://bugs.python.org/issue26689

## has_flag {doc}
Return whether a flag name is supported on the specified compiler.

## has_flag#with:tempfile.NamedTemporaryFile('w', suffix='.cpp')/try/except:Exception/if:type(exc).__name__ != "CompileError" {lead}
https://github.com/pypa/setuptools/issues/2698

## BuildExtraLibraries.finalize_options#assign:cppflags {lead}
If coverage is enabled then need to keep the .o and .gcno files in a
non-temporary directory otherwise coverage info not collected.

## BuildExtraLibraries.add_optimization_flags {doc}

        Add optional optimization flags to extension.

        This adds flags for LTO and hidden visibility to both compiled
        extensions, and to the environment variables so that vendored libraries
        will also use them. If the compiler does not support these flags, then
        none are added.
        

## BuildExtraLibraries.add_optimization_flags.prepare_flags {doc}

            Prepare *FLAGS from the environment.

            If set, return them, and also check whether LTO is disabled in each
            one, raising an error if Matplotlib config explicitly enabled LTO.
            

## BuildExtraLibraries.add_optimization_flags#assign:_, enable_lto/arg:'CFLAGS' {trail}
Only check lto.

## BuildExtraLibraries.add_optimization_flags#if:ranlib and has_flag(self.compiler, '-flto')/if:isinstance(ranlib, str) {lead}
Needed so FreeType static library doesn't lose its LTO objects.

## BuildExtraLibraries.build_extensions#if:self.compiler.compiler_type == 'msvc' and os.environ.get('MPL_DISABLE_FH4')/for:ext in self.extensions {lead}
Disable FH4 Exception Handling implementation so that we don't
require VCRUNTIME140_1.dll. For more details, see:
https://devblogs.microsoft.com/cppblog/making-cpp-exception-handling-smaller-x64/
https://github.com/joerick/cibuildwheel/issues/423#issuecomment-677763904

## BuildExtraLibraries.build_extension#assign:orig_build_temp {lead}
When C coverage is enabled, the path to the object file is saved.
Since we re-use source files in multiple extensions, libgcov will
complain at runtime that it is trying to save coverage for the same
object file at different timestamps (since each source is compiled
again for each extension). Thus, we need to use unique temporary
build directories to store object files for each extension.

## update_matplotlibrc#assign:template_lines {lead}
If packagers want to change the default backend, insert a `#backend: ...`
line.  Otherwise, use the default `##backend: Agg` which has no effect
even after decommenting, which allows _auto_backend_sentinel to be filled
in at import time.

## update_matplotlibrc#assign:backend_line_idx, {lead}
Also asserts that there is a single such line.

## package_data {trail}
Will be filled below by the various components.

## <module>#if:not (any('--' + opt in sys.argv for opt in Distribution.display_option_names + ['help']) or 'clean' in sys.argv) {lead}
If the user just queries for information, don't bother figuring out which
packages to build or install.

## <module>#if:not (any('--' + opt in sys.argv for opt in Distribution.display_option_names + ['help']) or 'clean' in sys.argv)/call:print_raw~1 {lead}
Go through all of the packages and figure out which ones we are
going to build/install.

## <module>#if:not (any('--' + opt in sys.argv for opt in Distribution.display_option_names + ['help']) or 'clean' in sys.argv)/for:package in good_packages {lead}
Now collect all of the information we need to build all of the packages.

## data {lead}
Extension modules only get added in build_ext, as numpy will have
been installed (as setup_requires) at that point.

## <module>#call:setup {lead}
Finally, pass this all along to setuptools to do the heavy lifting.

## <module>#call:setup/arg:ext_modules {lead}
Dummy extension to trigger build_ext, which will swap it out with
real extensions that can depend on numpy for the build.

## <module>#call:setup/arg:install_requires {lead~1}
When updating the list of dependencies, add an api_changes/development
entry and also update the following places:
- lib/matplotlib/__init__.py (matplotlib._check_versions())
- requirements/testing/minver.txt
- doc/devel/dependencies.rst
- .github/workflows/tests.yml
- environment.yml

## <module>#call:setup/arg:install_requires {lead~2}
Installing from a git checkout that is not producing a wheel.
