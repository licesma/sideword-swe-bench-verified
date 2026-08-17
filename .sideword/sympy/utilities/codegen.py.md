---
style: plain
---

## <module> {doc}

module for generating C, C++, Fortran77, Fortran90, Julia, Rust
and Octave/Matlab routines that evaluate sympy expressions.
This module is work in progress.
Only the milestones with a '+' character in the list below have been completed.

--- How is sympy.utilities.codegen different from sympy.printing.ccode? ---

We considered the idea to extend the printing routines for sympy functions in
such a way that it prints complete compilable code, but this leads to a few
unsurmountable issues that can only be tackled with dedicated code generator:

- For C, one needs both a code and a header file, while the printing routines
  generate just one string. This code generator can be extended to support
  .pyf files for f2py.

- SymPy functions are not concerned with programming-technical issues, such
  as input, output and input-output arguments. Other examples are contiguous
  or non-contiguous arrays, including headers of other libraries such as gsl
  or others.

- It is highly interesting to evaluate several sympy functions in one C
  routine, eventually sharing common intermediate results with the help
  of the cse routine. This is more than just printing.

- From the programming perspective, expressions with constants should be
  evaluated in the code generator as much as possible. This is different
  for printing.

--- Basic assumptions ---

* A generic Routine data structure describes the routine that must be
  translated into C/Fortran/... code. This data structure covers all
  features present in one or more of the supported languages.

* Descendants from the CodeGen class transform multiple Routine instances
  into compilable code. Each derived class translates into a specific
  language.

* In many cases, one wants a simple workflow. The friendly functions in the
  last part are a simple api on top of the Routine/CodeGen stuff. They are
  easier to use, but are less powerful.

--- Milestones ---

+ First working version with scalar input arguments, generating C code,
  tests
+ Friendly functions that are easier to use than the rigorous
  Routine/CodeGen workflow.
+ Integer and Real numbers as input and output
+ Output arguments
+ InputOutput arguments
+ Sort input/output arguments properly
+ Contiguous array arguments (numpy matrices)
+ Also generate .pyf code for f2py (in autowrap module)
+ Isolate constants and evaluate them beforehand in double precision
+ Fortran 90
+ Octave/Matlab

- Common Subexpression Elimination
- User defined comments in the generated code
- Optional extra include lines for libraries/objects that can eval special
  functions
- Test other C compilers and libraries: gcc, tcc, libtcc, gcc+gsl, ...
- Contiguous array arguments (sympy matrices)
- Non-contiguous array arguments (sympy matrices)
- ccode must raise an error when it encounters something that can not be
  translated into c. ccode(integrate(sin(x)/x, x)) does not make sense.
- Complex numbers as input and output
- A default complex datatype
- Include extra information in the header: date, user, hostname, sha1
  hash, ...
- Fortran 77
- C++
- Python
- Julia
- Rust
- ...



## __all__#item:"Routine" {lead}
description of routines

## __all__#item:"CodeGen" {lead}
routines -> code

## __all__#item:"codegen" {lead}
friendly functions

## Routine {lead}

Description of routines


## Routine {doc}
Generic description of evaluation routine for set of expressions.

    A CodeGen class can translate instances of this class into code in a
    particular language.  The routine specification covers all the features
    present in these languages.  The CodeGen part must raise an exception
    when certain features are not present in the target language.  For
    example, multiple return values are possible in Python, but not in C or
    Fortran.  Another example: Fortran and Python support complex numbers,
    while C does not.

    

## Routine.__init__ {doc}
Initialize a Routine instance.

        Parameters
        ==========

        name : string
            Name of the routine.

        arguments : list of Arguments
            These are things that appear in arguments of a routine, often
            appearing on the right-hand side of a function call.  These are
            commonly InputArguments but in some languages, they can also be
            OutputArguments or InOutArguments (e.g., pass-by-reference in C
            code).

        results : list of Results
            These are the return values of the routine, often appearing on
            the left-hand side of a function call.  The difference between
            Results and OutputArguments and when you should use each is
            language-specific.

        local_vars : list of Results
            These are variables that will be defined at the beginning of the
            function.

        global_vars : list of Symbols
            Variables which will not be passed into the function.

        

## Routine.__init__#assign:input_symbols {lead}
extract all input symbols and all symbols appearing in an expression

## Routine.__init__#assign:notcovered {lead}
Check that all symbols in the expressions are covered by
InputArguments/InOutArguments---subset because user could
specify additional (unused) InputArguments or local_vars.

## Routine.variables {doc}
Returns a set of all variables possibly used in the routine.

        For routines with unnamed return values, the dummies that may or
        may not be used will be included in the set.

        

## Routine.result_variables {doc}
Returns a list of OutputArgument, InOutArgument and Result.

        If return values are present, they are at the end ot the list.
        

## DataType {doc}
Holds strings for a certain datatype in different languages.

## default_datatypes#key:complex/arg:"double" {trail}
FIXME:

## default_datatypes {lead}
complex is only supported in fortran, python, julia, and octave.
So to not break c or rust code generation, we stick with double or
float, respecitvely (but actually should raise an exception for
explicitly complex variables (x.is_complex==True))

## get_default_datatype {doc}
Derives an appropriate datatype based on the expression.

## get_default_datatype#if:expr.is_integer/elif:isinstance(expr, MatrixBase)/assign:dt {lead}
check all entries

## Variable {doc}
Represents a typed variable.

## Variable.__init__ {doc}
Return a new variable.

        Parameters
        ==========

        name : Symbol or MatrixSymbol

        datatype : optional
            When not given, the data type will be guessed based on the
            assumptions on the symbol argument.

        dimension : sequence containing tupes, optional
            If present, the argument is interpreted as an array, where this
            sequence of tuples specifies (lower, upper) bounds for each
            index of the array.

        precision : int, optional
            Controls the precision of floating point constants.

        

## Argument {doc}
An abstract Argument data structure: a name and a data type.

    This structure is refined in the descendants below.

    

## ResultBase {doc}
Base class for all "outgoing" information from a routine.

    Objects of this class stores a sympy expression, and a sympy object
    representing a result variable that will be used in the generated code
    only if necessary.

    

## OutputArgument {doc}
OutputArgument are always initialized in the routine.

## OutputArgument.__init__ {doc}
Return a new variable.

        Parameters
        ==========

        name : Symbol, MatrixSymbol
            The name of this variable.  When used for code generation, this
            might appear, for example, in the prototype of function in the
            argument list.

        result_var : Symbol, Indexed
            Something that can be used to assign a value to this variable.
            Typically the same as `name` but for Indexed this should be e.g.,
            "y[i]" whereas `name` should be the Symbol "y".

        expr : object
            The expression that should be output, typically a SymPy
            expression.

        datatype : optional
            When not given, the data type will be guessed based on the
            assumptions on the symbol argument.

        dimension : sequence containing tupes, optional
            If present, the argument is interpreted as an array, where this
            sequence of tuples specifies (lower, upper) bounds for each
            index of the array.

        precision : int, optional
            Controls the precision of floating point constants.

        

## InOutArgument {doc}
InOutArgument are never initialized in the routine.

## Result {doc}
An expression for a return value.

    The name result is used to avoid conflicts with the reserved word
    "return" in the python language.  It is also shorter than ReturnValue.

    These may or may not need a name in the destination (e.g., "return(x*y)"
    might return a value without ever naming it).

    

## Result.__init__ {doc}
Initialize a return value.

        Parameters
        ==========

        expr : SymPy expression

        name : Symbol, MatrixSymbol, optional
            The name of this return variable.  When used for code generation,
            this might appear, for example, in the prototype of function in a
            list of return values.  A dummy name is generated if omitted.

        result_var : Symbol, Indexed, optional
            Something that can be used to assign a value to this variable.
            Typically the same as `name` but for Indexed this should be e.g.,
            "y[i]" whereas `name` should be the Symbol "y".  Defaults to
            `name` if omitted.

        datatype : optional
            When not given, the data type will be guessed based on the
            assumptions on the expr argument.

        dimension : sequence containing tupes, optional
            If present, this variable is interpreted as an array,
            where this sequence of tuples specifies (lower, upper)
            bounds for each index of the array.

        precision : int, optional
            Controls the precision of floating point constants.

        

## Result.__init__#if:not isinstance(expr, (Basic, MatrixBase)) {lead}
Basic because it is the base class for all types of expressions

## Result.__init__#if:datatype is None/assign:datatype {lead}
try to infer data type from the expression

## CodeGen {lead}

Transformation of routine objects into code


## CodeGen {doc}
Abstract class for the code generators.

## CodeGen.printer {trail}
will be set to an instance of a CodePrinter subclass

## CodeGen._get_symbol {doc}
Returns the symbol as fcode prints it.

## CodeGen.__init__ {doc}
Initialize a code generator.

        Derived classes will offer more options that affect the generated
        code.

        

## CodeGen.routine {doc}
Creates an Routine object that is appropriate for this language.

        This implementation is appropriate for at least C/Fortran.  Subclasses
        can override this if necessary.

        Here, we assume at most one return value (the l-value) which must be
        scalar.  Additional outputs are OutputArguments (e.g., pointers on
        right-hand-side or pass-by-reference).  Matrices are always returned
        via OutputArguments.  If ``argument_sequence`` is None, arguments will
        be ordered alphabetically, but with all InputArguments first, and then
        OutputArgument and InOutArguments.

        

## CodeGen.routine#if:self.cse~1/if:is_sequence(expr) and not isinstance(expr, (MatrixBase, MatrixExpr))/assign:rhs {lead}
create a list of right hand sides and simplify them

## CodeGen.routine#if:self.cse~1/if:is_sequence(expr) and not isinstance(expr, (MatrixBase, MatrixExpr))/assign:expr {lead}
pack the simplified expressions back up with their left hand sides

## CodeGen.routine#if:self.cse~1/if:is_sequence(expr) and not isinstance(expr, (MatrixBase, MatrixExpr))/else/if:isinstance(expr, Equality)/assign:common, simplified/arg:expr.rhs {trail}
, ignore=in_out_args)

## CodeGen.routine#if:self.cse~2/else/assign:local_vars {lead}
local variables for indexed expressions

## CodeGen.routine#assign:global_vars {lead}
global variables

## CodeGen.routine#assign:symbols~1 {lead}
symbols that should be arguments

## CodeGen.routine#assign:return_val {lead}
Decide whether to use output argument or return value

## CodeGen.routine#for:expr in expressions/if:isinstance(expr, Equality)/if:symbol not in local_vars {lead}
remove duplicate arguments when they are not local variables

## CodeGen.routine#for:expr in expressions/if:isinstance(expr, Equality)/if:symbol not in local_vars/call:symbols.remove {lead}
avoid duplicate arguments

## CodeGen.routine#for:expr in expressions/if:isinstance(expr, Equality)/elif:isinstance(expr, (ImmutableMatrix, MatrixSlice))/assign:out_arg {lead}
Create a "dummy" MatrixSymbol to use as the Output arg

## CodeGen.routine.dimensions {lead~1}
setup input argument list

## CodeGen.routine.dimensions {lead~2}
helper to get dimensions for data for array-like args

## CodeGen.routine#if:argument_sequence is not None/assign:new_sequence {lead}
if the user has supplied IndexedBase instances, we'll accept that

## CodeGen.routine#if:argument_sequence is not None/assign:name_arg_dict {lead}
create redundant arguments to produce the requested sequence

## CodeGen.write {doc}
Writes all the source code files for the given routines.

        The generated source is returned as a list of (filename, contents)
        tuples, or is written to files (see below).  Each filename consists
        of the given prefix, appended with an appropriate extension.

        Parameters
        ==========

        routines : list
            A list of Routine instances to be written

        prefix : string
            The prefix for the output files

        to_files : bool, optional
            When True, the output is written to files.  Otherwise, a list
            of (filename, contents) tuples is returned.  [default: False]

        header : bool, optional
            When True, a header comment is included on top of each source
            file. [default: True]

        empty : bool, optional
            When True, empty lines are included to structure the source
            files. [default: True]

        

## CodeGen.dump_code {doc}
Write the code by calling language specific methods.

        The generated file contains all the definitions of the routines in
        low-level code and refers to the header file if appropriate.

        Parameters
        ==========

        routines : list
            A list of Routine instances.

        f : file-like
            Where to write the file.

        prefix : string
            The filename prefix, used to refer to the proper header file.
            Only the basename of the prefix is used.

        header : bool, optional
            When True, a header comment is included on top of each source
            file.  [default : True]

        empty : bool, optional
            When True, empty lines are included to structure the source
            files.  [default : True]

        

## CCodeGen {doc}
Generator for C code.

    The .write() method inherited from CodeGen will output a code file and
    an interface file, <prefix>.c and <prefix>.h respectively.

    

## CCodeGen._get_header {doc}
Writes a common header for the generated files.

## CCodeGen.get_prototype {doc}
Returns a string for the function prototype of the routine.

        If the routine has multiple result objects, an CodeGenError is
        raised.

        See: https://en.wikipedia.org/wiki/Function_prototype

        

## CCodeGen._declare_arguments#return {lead}
arguments are declared in prototype

## CCodeGen._declare_globals#return {lead}
global variables are not explicitly declared within C functions

## CCodeGen._declare_locals#assign:dereference {lead}
Compose a list of symbols to be dereferenced in the function
body. These are the arguments that were passed by a reference
pointer, excluding arrays.

## CCodeGen._declare_locals#for:result in routine.local_vars/if:not isinstance(result, Result) {lead}
local variables that are simple symbols such as those used as indices into
for loops are defined declared elsewhere.

## CCodeGen._call_printer#assign:dereference {lead}
Compose a list of symbols to be dereferenced in the function
body. These are the arguments that were passed by a reference
pointer, excluding arrays.

## CCodeGen.dump_h {doc}
Writes the C header file.

        This file contains all the function declarations.

        Parameters
        ==========

        routines : list
            A list of Routine instances.

        f : file-like
            Where to write the file.

        prefix : string
            The filename prefix, used to construct the include guards.
            Only the basename of the prefix is used.

        header : bool, optional
            When True, a header comment is included on top of each source
            file.  [default : True]

        empty : bool, optional
            When True, empty lines are included to structure the source
            files.  [default : True]

        

## CCodeGen.dump_h#if:empty~1 {lead}
include guards

## CCodeGen.dump_h#for:routine in routines {lead}
declaration of the function prototypes

## CCodeGen.dump_h#if:empty~3 {lead}
end if include guards

## CCodeGen.dump_fns {lead}
This list of dump functions is used by CodeGen.write to know which dump
functions it has to call.

## FCodeGen {doc}
Generator for Fortran 95 code

    The .write() method inherited from CodeGen will output a code file and
    an interface file, <prefix>.f90 and <prefix>.h respectively.

    

## FCodeGen._get_header {doc}
Writes a common header for the generated files.

## FCodeGen._get_routine_opening {doc}
Returns the opening statements of the fortran routine.

## FCodeGen._get_routine_opening#assign:call_sig~2 {lead}
Fortran 95 requires all lines be less than 132 characters, so wrap
this line before appending.

## FCodeGen._declare_arguments#assign:code_list {lead}
argument type declarations

## FCodeGen._declare_arguments#for:arg in routine.arguments/if:arg.dimensions/assign:dimstr {lead}
fortran arrays start at 1

## FCodeGen._declare_arguments#call:code_list.extend~1 {lead}
scalars first, because they can be used in array declarations

## FCodeGen._declare_globals#return {lead}
Global variables not explicitly declared within Fortran 90 functions.
Note: a future F77 mode may need to generate "common" blocks.

## FCodeGen._get_routine_ending {doc}
Returns the closing statements of the fortran routine.

## FCodeGen.get_interface {doc}
Returns a string for the function interface.

        The routine should have a single result object, which can be None.
        If the routine has multiple result objects, a CodeGenError is
        raised.

        See: https://en.wikipedia.org/wiki/Function_prototype

        

## FCodeGen.dump_f95#for:r in routines {lead}
check that symbols are unique with ignorecase

## FCodeGen.dump_h {doc}
Writes the interface to a header file.

        This file contains all the function declarations.

        Parameters
        ==========

        routines : list
            A list of Routine instances.

        f : file-like
            Where to write the file.

        prefix : string
            The filename prefix.

        header : bool, optional
            When True, a header comment is included on top of each source
            file.  [default : True]

        empty : bool, optional
            When True, empty lines are included to structure the source
            files.  [default : True]

        

## FCodeGen.dump_h#for:routine in routines {lead}
declaration of the function prototypes

## FCodeGen.dump_fns {lead}
This list of dump functions is used by CodeGen.write to know which dump
functions it has to call.

## JuliaCodeGen {doc}
Generator for Julia code.

    The .write() method inherited from CodeGen will output a code file
    <prefix>.jl.

    

## JuliaCodeGen.routine {doc}
Specialized Routine creation for Julia.

## JuliaCodeGen.routine#assign:local_vars {lead}
local variables

## JuliaCodeGen.routine#assign:global_vars {lead}
global variables

## JuliaCodeGen.routine#assign:old_symbols {lead}
symbols that should be arguments

## JuliaCodeGen.routine#assign:return_vals {lead}
Julia supports multiple return values

## JuliaCodeGen.routine#for:(i, expr) in enumerate(expressions)/if:isinstance(expr, Equality)/if:not expr.has(symbol)/call:symbols.remove {lead}
this is a pure output: remove from the symbols list, so
it doesn't become an input.

## JuliaCodeGen.routine#for:(i, expr) in enumerate(expressions)/if:isinstance(expr, Equality)/else/call:return_vals.append {lead}
we have no name for this output

## JuliaCodeGen.routine#call:output_args.sort {lead}
setup input argument list

## JuliaCodeGen.routine#if:argument_sequence is not None/assign:new_sequence {lead}
if the user has supplied IndexedBase instances, we'll accept that

## JuliaCodeGen.routine#if:argument_sequence is not None/assign:name_arg_dict {lead}
create redundant arguments to produce the requested sequence

## JuliaCodeGen._get_header {doc}
Writes a common header for the generated files.

## JuliaCodeGen._get_routine_opening {doc}
Returns the opening statements of the routine.

## JuliaCodeGen._get_routine_opening#assign:args~1 {lead}
Inputs

## JuliaCodeGen._get_routine_ending#for:result in routine.results/if:isinstance(result, Result)/assign:s {lead}
Note: name not result_var; want `y` not `y[i]` for Indexed

## JuliaCodeGen._indent_code#assign:p {lead}
Note that indenting seems to happen twice, first
statement-by-statement by JuliaPrinter then again here.

## JuliaCodeGen.dump_fns {lead}
This list of dump functions is used by CodeGen.write to know which dump
functions it has to call.

## OctaveCodeGen {doc}
Generator for Octave code.

    The .write() method inherited from CodeGen will output a code file
    <prefix>.m.

    Octave .m files usually contain one function.  That function name should
    match the filename (``prefix``).  If you pass multiple ``name_expr`` pairs,
    the latter ones are presumed to be private functions accessed by the
    primary function.

    You should only pass inputs to ``argument_sequence``: outputs are ordered
    according to their order in ``name_expr``.

    

## OctaveCodeGen.routine {doc}
Specialized Routine creation for Octave.

## OctaveCodeGen.routine#if:is_sequence(expr) and not isinstance(expr, (MatrixBase, MatrixExpr)) {lead}
FIXME: this is probably general enough for other high-level
languages, perhaps its the C/Fortran one that is specialized!

## OctaveCodeGen.routine#assign:local_vars {lead}
local variables

## OctaveCodeGen.routine#assign:global_vars {lead}
global variables

## OctaveCodeGen.routine#assign:old_symbols {lead}
symbols that should be arguments

## OctaveCodeGen.routine#assign:return_vals {lead}
Octave supports multiple return values

## OctaveCodeGen.routine#for:(i, expr) in enumerate(expressions)/if:isinstance(expr, Equality)/if:not expr.has(symbol)/call:symbols.remove {lead}
this is a pure output: remove from the symbols list, so
it doesn't become an input.

## OctaveCodeGen.routine#for:(i, expr) in enumerate(expressions)/if:isinstance(expr, Equality)/else/call:return_vals.append {lead}
we have no name for this output

## OctaveCodeGen.routine#assign:arg_list {lead}
setup input argument list

## OctaveCodeGen.routine#if:argument_sequence is not None/assign:new_sequence {lead}
if the user has supplied IndexedBase instances, we'll accept that

## OctaveCodeGen.routine#if:argument_sequence is not None/assign:name_arg_dict {lead}
create redundant arguments to produce the requested sequence

## OctaveCodeGen._get_header {doc}
Writes a common header for the generated files.

## OctaveCodeGen._get_routine_opening {doc}
Returns the opening statements of the routine.

## OctaveCodeGen._get_routine_opening#assign:outs {lead}
Outputs

## OctaveCodeGen._get_routine_opening#for:i, result in enumerate(routine.results)/if:isinstance(result, Result)/assign:s {lead}
Note: name not result_var; want `y` not `y(i)` for Indexed

## OctaveCodeGen._get_routine_opening#assign:args~1 {lead}
Inputs

## OctaveCodeGen.dump_m#param:self {post}
Note used to call self.dump_code() but we need more control for header

## OctaveCodeGen.dump_fns {lead}
This list of dump functions is used by CodeGen.write to know which dump
functions it has to call.

## RustCodeGen {doc}
Generator for Rust code.

    The .write() method inherited from CodeGen will output a code file
    <prefix>.rs

    

## RustCodeGen.routine {doc}
Specialized Routine creation for Rust.

## RustCodeGen.routine#assign:local_vars {lead}
local variables

## RustCodeGen.routine#assign:global_vars {lead}
global variables

## RustCodeGen.routine#assign:symbols {lead}
symbols that should be arguments

## RustCodeGen.routine#assign:return_vals {lead}
Rust supports multiple return values

## RustCodeGen.routine#for:(i, expr) in enumerate(expressions)/if:isinstance(expr, Equality)/if:not expr.has(symbol)/call:symbols.remove {lead}
this is a pure output: remove from the symbols list, so
it doesn't become an input.

## RustCodeGen.routine#for:(i, expr) in enumerate(expressions)/if:isinstance(expr, Equality)/else/call:return_vals.append {lead}
we have no name for this output

## RustCodeGen.routine#call:output_args.sort {lead}
setup input argument list

## RustCodeGen.routine#if:argument_sequence is not None/assign:new_sequence {lead}
if the user has supplied IndexedBase instances, we'll accept that

## RustCodeGen.routine#if:argument_sequence is not None/assign:name_arg_dict {lead}
create redundant arguments to produce the requested sequence

## RustCodeGen._get_header {doc}
Writes a common header for the generated files.

## RustCodeGen.get_prototype {doc}
Returns a string for the function prototype of the routine.

        If the routine has multiple result objects, an CodeGenError is
        raised.

        See: https://en.wikipedia.org/wiki/Function_prototype

        

## RustCodeGen._preprocessor_statements#return {lead}
code_lines.append("use std::f64::consts::*;\n")

## RustCodeGen._declare_arguments#return {lead}
arguments are declared in prototype

## RustCodeGen._declare_globals#return {lead}
global variables are not explicitly declared within C functions

## RustCodeGen._declare_locals#return {lead}
loop variables are declared in loop statement

## RustCodeGen._call_printer#assign:dereference {lead}
Compose a list of symbols to be dereferenced in the function
body. These are the arguments that were passed by a reference
pointer, excluding arrays.

## RustCodeGen.dump_fns {lead}
This list of dump functions is used by CodeGen.write to know which dump
functions it has to call.

## codegen {lead}

Friendly functions


## codegen#if:language is None {lead}
Initialize the code generator.

## codegen#if:isinstance(name_expr[0], str)/assign:name_expr {lead}
single tuple is given, turn it into a singleton list with a tuple.

## codegen#assign:routines {lead}
Construct Routines appropriate for this code_gen from (name, expr) pairs.

## codegen#return {lead}
Write the code.

## make_routine#assign:code_gen {lead}
initialize a new code generator
