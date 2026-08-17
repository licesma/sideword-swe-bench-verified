---
style: plain
---

## CodeWrapper {doc}
Base Class for code wrappers

## CodeWrapper.__init__ {doc}

        generator -- the code generator to use
        

## CodeWrapper.wrap_code#try/finally/if:not self.filepath/try/except:OSError/pass {lead}
Could be some issues on Windows

## DummyWrapper {doc}
Class used for testing independent of backends 

## DummyWrapper._generate_code#with:open('%s.py' % self.module_name, 'w')/assign:args {lead}
convert OutputArguments to return value like f2py

## CythonCodeWrapper {doc}
Wrapper that uses Cython

## CythonCodeWrapper.__init__ {doc}
Instantiates a Cython code wrapper.

        The following optional parameters get passed to ``distutils.Extension``
        for building the Python extension module. Read its documentation to
        learn more.

        Parameters
        ==========
        include_dirs : [list of strings]
            A list of directories to search for C/C++ header files (in Unix
            form for portability).
        library_dirs : [list of strings]
            A list of directories to search for C/C++ libraries at link time.
        libraries : [list of strings]
            A list of library names (not filenames or paths) to link against.
        extra_compile_args : [list of strings]
            Any extra platform- and compiler-specific information to use when
            compiling the source files in 'sources'.  For platforms and
            compilers where "command line" makes sense, this is typically a
            list of command-line arguments, but for other platforms it could be
            anything. Note that the attribute ``std_compile_flag`` will be
            appended to this list.
        extra_link_args : [list of strings]
            Any extra platform- and compiler-specific information to use when
            linking object files together to create the extension (or to create
            a new static Python interpreter). Similar interpretation as for
            'extra_compile_args'.
        cythonize_options : [dictionary]
            Keyword arguments passed on to cythonize.

        

## CythonCodeWrapper._prepare_files#assign:pyxfilename {lead}
NOTE : build_dir is used for testing purposes.

## CythonCodeWrapper._prepare_files#with:open(os.path.join(build_dir, pyxfilename), 'w') {lead}
pyx

## CythonCodeWrapper._prepare_files#assign:ext_args {lead}
setup.py

## CythonCodeWrapper.dump_pyx {doc}
Write a Cython file with Python wrappers

        This file contains all the definitions of the routines in c code and
        refers to the header file.

        Arguments
        ---------
        routines
            List of Routine instances
        f
            File-like object to write the file to
        prefix
            The filename prefix, used to refer to the proper header file.
            Only the basename of the prefix is used.
        

## CythonCodeWrapper.dump_pyx#for:routine in routines/call:headers.append {lead}
C Function Header Import

## CythonCodeWrapper.dump_pyx#for:routine in routines/assign:py_rets, py_args, py_loc, py_inf {lead}
Partition the C function arguments into categories

## CythonCodeWrapper.dump_pyx#for:routine in routines/assign:name {lead}
Function prototype

## CythonCodeWrapper.dump_pyx#for:routine in routines/assign:local_decs {lead}
Local Declarations

## CythonCodeWrapper.dump_pyx#for:routine in routines/assign:args_c {lead}
Function Body

## CythonCodeWrapper.dump_pyx#if:self._need_numpy {lead}
Write text to file

## CythonCodeWrapper.dump_pyx#if:self._need_numpy/call:f.write {lead}
Only import numpy if required

## CythonCodeWrapper._partition_args {doc}
Group function arguments into categories.

## CythonCodeWrapper._partition_args#for:arg in args~1/if:isinstance(arg, (InputArgument, InOutArgument)) and arg.dimensions {lead}
Find arguments that are array dimensions. These can be inferred
locally in the Cython code.

## CythonCodeWrapper._partition_args#assign:py_args~2 {lead}
Filter inferred arguments from py_args

## F2PyCodeWrapper {doc}
Wrapper that uses f2py

## _lang_lookup {lead}
Here we define a lookup of backends -> tuples of languages. For now, each
tuple is of length 1, but if a backend supports more than one language,
the most preferable language is listed first.

## _lang_lookup#key:DUMMY/item:'F95' {trail}
Dummy here just for testing

## _infer_language {doc}
For a given backend, return the top choice of language

## _validate_backend_language {doc}
Throws error if backend and language are incompatible

## autowrap#if:iterable(helpers) and len(helpers) != 0 and iterable(helpers[0]) {lead}
two cases 1) helpers is an iterable of 3-tuples and 2) helpers is a
3-tuple

## autowrap#try/except:CodeGenArgumentListError/assign:new_args {lead}
if all missing arguments are for pure output, we simply attach them
at the end and try again, because the wrappers will silently convert
them to return values anyway.

## _ufunc_top {lead}
\################################################################
                          UFUNCIFY                            #
\################################################################

## UfuncifyCodeWrapper {doc}
Wrapper for Ufuncify

## UfuncifyCodeWrapper.wrap_code#assign:helpers {lead}
This routine overrides CodeWrapper because we can't assume funcname == routines[0].name
Therefore we have to break the CodeWrapper private API.
There isn't an obvious way to extend multi-expr support to
the other autowrap backends, so we limit this change to ufuncify.

## UfuncifyCodeWrapper.wrap_code#assign:funcname {lead}
We just need a consistent name

## UfuncifyCodeWrapper.wrap_code#try/finally/if:not self.filepath/try/except:OSError/pass {lead}
Could be some issues on Windows

## UfuncifyCodeWrapper._prepare_files#assign:codefilename {lead}
C

## UfuncifyCodeWrapper._prepare_files#with:open('setup.py', 'w') {lead}
setup.py

## UfuncifyCodeWrapper.dump_c {doc}
Write a C file with Python wrappers

        This file contains all the definitions of the routines in c code.

        Arguments
        ---------
        routines
            List of Routine instances
        f
            File-like object to write the file to
        prefix
            The filename prefix, used to name the imported module.
        funcname
            Name of the main function to be returned.
        

## UfuncifyCodeWrapper.dump_c#assign:r_index {lead}
Partition the C function arguments into categories
Here we assume all routines accept the same arguments

## UfuncifyCodeWrapper.dump_c#assign:form~1 {lead}
Declare Args

## UfuncifyCodeWrapper.dump_c#assign:form~2 {lead}
Declare Steps

## UfuncifyCodeWrapper.dump_c#assign:form~3 {lead}
Call Args

## UfuncifyCodeWrapper.dump_c#assign:form~4 {lead}
Step Increments

## UfuncifyCodeWrapper.dump_c#assign:n_types {lead}
Types

## UfuncifyCodeWrapper.dump_c#assign:docstring {lead}
Docstring

## UfuncifyCodeWrapper.dump_c#call:function_creation.append {lead}
Function Creation

## UfuncifyCodeWrapper.dump_c#assign:init_form {lead}
Ufunc initialization

## UfuncifyCodeWrapper._partition_args {doc}
Group function arguments into categories.

## ufuncify#if:backend.upper() == 'NUMPY'/assign:maxargs {lead}
maxargs is set by numpy compile-time constant NPY_MAXARGS
If a future version of numpy modifies or removes this restriction
this variable should be changed or removed

## ufuncify#if:backend.upper() == 'NUMPY'/else/assign:y {lead}
Dummies are used for all added expressions to prevent name clashes
within the original expression.

## ufuncify#if:backend.upper() == 'NUMPY'/else/assign:indexed_args {lead}
For each of the args create an indexed version.

## ufuncify#if:backend.upper() == 'NUMPY'/else/assign:args {lead}
Order the arguments (out, args, dim)
