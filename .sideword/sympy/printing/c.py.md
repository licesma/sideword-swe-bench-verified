---
style: plain
---

## <module> {doc}

C code printer

The C89CodePrinter & C99CodePrinter converts single SymPy expressions into
single C expressions, using the functions defined in math.h where possible.

A complete code generator, which uses ccode extensively, can be found in
sympy.utilities.codegen. The codegen module can be used to generate complete
source code files that are compilable without further modifications.




## <module>#import:sympy.printing.codeprinter~2 {lead}
These are defined in the other file so we can avoid importing sympy.codegen
from the top-level 'import sympy'. Export them here as well.

## known_functions_C89 {lead}
dictionary mapping SymPy function to (argument_conditions, C_function).
Used in C89CodePrinter._print_Function(self)

## known_functions_C89#key:sqrt {trail}
To enable automatic rewrites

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

    Dictionary mapping SymPy expressions to strings (macro names)

    

## _as_macro_if_defined {doc}
 Decorator for printer methods

    When a Printer's method is decorated using this decorator the expressions printed
    will first be looked for in the attribute ``math_macros``, and if present it will
    print the macro name in ``math_macros`` followed by a type suffix for the type
    ``real``. e.g. printing ``sympy.pi`` would print ``M_PIl`` if real is mapped to float80.

    

## C89CodePrinter {doc}
A printer to convert Python expressions to strings of C code

## C89CodePrinter.type_macros {lead}
Macros needed to be defined when using a Type

## C89CodePrinter._ns {trail}
namespace, C++ uses 'std::'

## C89CodePrinter._kf {lead}
known_functions-dict to copy

## C89CodePrinter._get_statement {doc}
 Get code string as a statement - i.e. ending with a semicolon. 

## C89CodePrinter._print_Mod#if:num.is_integer and den.is_integer/if:num.is_nonnegative and den.is_nonnegative or num.is_nonpositive and den.is_nonpositive {lead}
% is remainder (same sign as numerator), not modulo (same sign as
denominator), in C. Hence, % only works as modulo if both numbers
have the same sign

## C89CodePrinter._print_Mod#return {lead}
Not guaranteed integer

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

## C99CodePrinter._kf {lead}
known_functions-dict to copy

## C99CodePrinter._prec_funcs {lead}
functions with versions with 'f' and 'l' suffixes:

## C99CodePrinter._print_math_func#decorator:requires {lead}
tgamma was already covered by 'known_functions' dict

## C99CodePrinter._get_loop_opening_ending#assign:loopstart {trail}
C99

## C99CodePrinter._get_loop_opening_ending#for:i in indices/call:open_lines.append {lead}
C arrays start at 0 and end at dimension-1
