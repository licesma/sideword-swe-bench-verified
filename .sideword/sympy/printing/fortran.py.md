---
style: plain
---

## <module> {doc}

Fortran code printer

The FCodePrinter converts single sympy expressions into single Fortran
expressions, using the functions defined in the Fortran 77 standard where
possible. Some useful pointers to Fortran can be found on wikipedia:

https://en.wikipedia.org/wiki/Fortran

Most of the code below is based on the "Professional Programmer\'s Guide to
Fortran77" by Clive G. Page:

http://www.star.le.ac.uk/~cgp/prof77.html

Fortran is a case-insensitive language. This might cause trouble because
SymPy is case sensitive. So, fcode adds underscores to variable names when
it is necessary to make them different for Fortran.


## <module>#import:sympy.printing.codeprinter~2 {lead}
These are defined in the other file so we can avoid importing sympy.codegen
from the top-level 'import sympy'. Export them here as well.

## FCodePrinter {doc}
A printer to convert sympy expressions to strings of Fortran code

## FCodePrinter.type_mappings#key:float32 {trail}
real(kind(0.e0))

## FCodePrinter.type_mappings#key:float64 {trail}
real(kind(0.d0))

## FCodePrinter.type_mappings#key:float80 {trail}
real(kind(????))

## FCodePrinter.mangled_symbols {trail}
Dict showing mapping of all words

## FCodePrinter.__init__#assign:standards {lead}
leading columns depend on fixed or free format

## FCodePrinter.module_uses#arg:set {trail}
e.g.: use iso_c_binding, only: c_int

## FCodePrinter._print_NumberSymbol#call:self._number_symbols.add {lead}
A Number symbol that is not implemented here or with _printmethod
is registered and evaluated

## FCodePrinter._get_loop_opening_ending#for:i in indices/assign:var, start, stop {lead}
fortran arrays start at 1 and end at dimension

## FCodePrinter._print_Piecewise#if:expr.args[-1].cond != True/raise:ValueError {lead}
We need the last conditional to be a True, otherwise the resulting
function may not return a result.

## FCodePrinter._print_Piecewise#if:expr.has(Assignment)/elif:self._settings["standard"] >= 95/assign:pattern {lead}
Only supported in F95 and newer:
The piecewise was used in an expression, need to do inline
operators. This has the downside that inline operators will
not work for statements that span multiple lines (Matrix or
Indexed expressions).

## FCodePrinter._print_Piecewise#if:expr.has(Assignment)/else/raise:NotImplementedError {lead}
`merge` is not supported prior to F95

## FCodePrinter._print_Add#assign:pure_real {lead}
purpose: print complex numbers nicely in Fortran.
collect the purely real and purely imaginary parts:

## FCodePrinter._print_Function#assign:prec {lead}
All constant function args are evaluated as floats

## FCodePrinter._print_Mod#if:self._settings['standard'] in [66, 77] {lead}
NOTE : Fortran has the functions mod() and modulo(). modulo() behaves
the same wrt to the sign of the arguments as Python and SymPy's
modulus computations (% and Mod()) but is not available in Fortran 66
or Fortran 77, thus we raise an error.

## FCodePrinter._print_ImaginaryUnit#return {lead}
purpose: print complex numbers nicely in Fortran.

## FCodePrinter._print_Mul#if:expr.is_number and expr.is_imaginary {lead}
purpose: print complex numbers nicely in Fortran.

## FCodePrinter._print_Pow#if:expr.exp == -1/elif:expr.exp == 0.5/if:expr.base.is_integer/if:expr.base.is_Number {lead}
Fortran intrinsic sqrt() does not accept integer argument

## FCodePrinter._print_sum_#if:sm.dim != None {trail}
Must use '!= None', cannot use 'is not None'

## FCodePrinter._print_sum_#if:sm.mask != None {trail}
Must use '!= None', cannot use 'is not None'

## FCodePrinter._print_Declaration#if:self._settings["standard"] >= 90/if:val != None {trail}
Must be "!= None", cannot be "is not None"

## FCodePrinter._wrap_fortran {doc}
Wrap long Fortran lines

           Argument:
             lines  --  a list of lines (without \\n character)

           A comment line is split at white space. Code lines are split with a more
           complex rule to give nice results.
        

## FCodePrinter._wrap_fortran#assign:my_alnum {lead}
routine to find split point in a code line

## FCodePrinter._wrap_fortran#assign:result {lead}
split line by line and add the split lines to result

## FCodePrinter._wrap_fortran#for:line in lines/if:line.startswith(self._lead['comment'])/if:len(line) > 72 {lead}
comment line

## FCodePrinter._wrap_fortran#for:line in lines/if:line.startswith(self._lead['comment'])/elif:line.startswith(self._lead['code'])/assign:pos {lead}
code line

## FCodePrinter.indent_code {doc}
Accepts a string of code or a list of code lines

## FCodePrinter._print_GoTo#if:goto.expr {trail}
computed goto

## FCodePrinter._print_Print#if:ps.format_string != None {trail}
Must be '!= None', cannot be 'is not None'

## FCodePrinter._print_use#if:use.rename != None {trail}
Must be '!= None', cannot be 'is not None'

## FCodePrinter._print_use#if:use.only != None {trail}
Must be '!= None', cannot be 'is not None'
