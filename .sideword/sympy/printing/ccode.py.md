---
style: plain
---

## <module> {doc}

C code printer

The C89CodePrinter & C99CodePrinter converts single sympy expressions into
single C expressions, using the functions defined in math.h where possible.

A complete code generator, which uses ccode extensively, can be found in
sympy.utilities.codegen. The codegen module can be used to generate complete
source code files that are compilable without further modifications.




## known_functions_C89 {lead}
dictionary mapping sympy function to (argument_conditions, C_function).
Used in C89CodePrinter._print_Function(self)

## _known_functions_C9X {lead}
move to C99 once CCodePrinter is removed:

## reserved_words {lead}
These are the core reserved words in the C language. Taken from:
http://en.cppreference.com/w/c/keyword

## reserved_words#item:'struct' {trail}
never standardized, we'll leave it here anyway

## get_math_macros {doc}
 Returns a dictionary with math-related macros from math.h/cmath

    Note that these macros are not strictly required by the C/C++-standard.
    For MSVC they are enabled by defining "_USE_MATH_DEFINES" (preferably
    via a compilation flag).

    Returns
    =======

    Dictionary mapping sympy expressions to strings (macro names)

    

## _as_macro_if_defined {doc}
 Decorator for printer methods

    When a Printer's method is decorated using this decorator the expressions printed
    will first be looked for in the attribute ``math_macros``, and if present it will
    print the macro name in ``math_macros`` followed by a type suffix for the type
    ``real``. e.g. printing ``sympy.pi`` would print ``M_PIl`` if real is mapped to float80.

    

## C89CodePrinter {doc}
A printer to convert python expressions to strings of c code

## C89CodePrinter.type_macros {trail}
Macros needed to be defined when using a Type

## C89CodePrinter._ns {trail}
namespace, C++ uses 'std::'

## C89CodePrinter._kf {trail}
known_functions-dict to copy

## C89CodePrinter._get_statement {doc}
 Get code string as a statement - i.e. ending with a semicolon. 

## C89CodePrinter._print_Indexed#assign:offset {lead}
calculate index for 1d array

## C89CodePrinter._print_Piecewise#if:expr.args[-1].cond != True/raise:ValueError {lead}
We need the last conditional to be a True, otherwise the resulting
function may not return a result.

## C89CodePrinter._print_Piecewise#if:expr.has(Assignment)/else/assign:ecpairs {lead}
The piecewise was used in an expression, need to do inline
operators. This has the downside that inline operators will
not work for statements that span multiple lines (Matrix or
Indexed expressions).

## C89CodePrinter._print_Max.inner_print_max {trail}
The more natural abstraction of creating

## C89CodePrinter._print_Max.inner_print_max#if:len(args) == 1 {trail}
and printing smaller Max objects is slow

## C89CodePrinter._print_Max.inner_print_max#if:len(args) == 1/return/arg:args[0] {trail}
when there are many arguments.

## C89CodePrinter._print_Min.inner_print_min {trail}
The more natural abstraction of creating

## C89CodePrinter._print_Min.inner_print_min#if:len(args) == 1 {trail}
and printing smaller Min objects is slow

## C89CodePrinter._print_Min.inner_print_min#if:len(args) == 1/return/arg:args[0] {trail}
when there are many arguments.

## C89CodePrinter.indent_code {doc}
Accepts a string of code or a list of code lines

## C89CodePrinter._print_Declaration#if:val != None {trail}
Must be "!= None", cannot be "is not None"

## C89CodePrinter._print_Element#if:elem.strides == None {trail}
Must be "== None", cannot be "is None"

## C89CodePrinter._print_Element#if:elem.strides == None/if:elem.offset != None {trail}
Must be "!= None", cannot be "is not None"

## C89CodePrinter._print_Element#if:elem.strides == None/else/if:elem.offset != None {trail}
Must be "!= None", cannot be "is not None"

## C89CodePrinter._print_CodeBlock {doc}
 Elements of code blocks printed as statements. 

## _C9XCodePrinter._get_loop_opening_ending {lead}
Move these methods to C99CodePrinter when removing CCodePrinter

## _C9XCodePrinter._get_loop_opening_ending#assign:loopstart {trail}
C99

## _C9XCodePrinter._get_loop_opening_ending#for:i in indices/call:open_lines.append {lead}
C arrays start at 0 and end at dimension-1

## CCodePrinter {doc}

    Deprecated.

    Alias for C89CodePrinter, for backwards compatibility.
    

## CCodePrinter._kf {trail}
known_functions-dict to copy

## C99CodePrinter._kf {trail}
known_functions-dict to copy

## C99CodePrinter._prec_funcs {lead}
functions with versions with 'f' and 'l' suffixes:

## C99CodePrinter._print_math_func#decorator:requires {lead}
tgamma was already covered by 'known_functions' dict

## print_ccode {doc}
Prints C representation of the given expression.
