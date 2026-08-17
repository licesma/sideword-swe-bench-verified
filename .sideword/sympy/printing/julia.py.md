---
style: plain
---

## <module> {doc}

Julia code printer

The `JuliaCodePrinter` converts SymPy expressions into Julia expressions.

A complete code generator, which uses `julia_code` extensively, can be found
in `sympy.utilities.codegen`.  The `codegen` module can be used to generate
complete source code files.



## known_fcns_src1 {lead}
List of known functions.  First, those that have the same name in
SymPy and Julia. This is almost certainly incomplete!

## known_fcns_src2 {lead}
These functions have different names ("SymPy": "Julia"), more
generally a mapping to (argument_conditions, julia_function).

## JuliaCodePrinter {doc}

    A printer to convert expressions to strings of Julia code.
    

## JuliaCodePrinter._default_settings {post}
Note: contract is for expressing tensors as loops (if True), or just
assignment (if False).  FIXME: this should be looked a more carefully
for Julia.

## JuliaCodePrinter._traverse_matrix_indices#assign:rows, cols {lead}
Julia uses Fortran order (column-major)

## JuliaCodePrinter._get_loop_opening_ending#for:i in indices/assign:var, start, stop {lead}
Julia arrays start at 1 and end at dimension

## JuliaCodePrinter._print_Mul#if:expr.is_number and expr.is_imaginary and expr.as_coeff_Mul()[0].is_integer {lead}
print complex numbers nicely in Julia

## JuliaCodePrinter._print_Mul#assign:prec {lead}
cribbed from str.py

## JuliaCodePrinter._print_Mul#assign:a~1 {trail}
items in the numerator

## JuliaCodePrinter._print_Mul#assign:b {trail}
items that are in the denominator (if any)

## JuliaCodePrinter._print_Mul#assign:pow_paren {trail}
Will collect all pow with more than one base element and exp = -1

## JuliaCodePrinter._print_Mul#if:self.order not in ('old', 'none')/else/assign:args {lead}
use make_args in case expr was something like -x -> x

## JuliaCodePrinter._print_Mul#for:item in args {lead}
Gather args for numerator/denominator

## JuliaCodePrinter._print_Mul#for:item in args/if:item.is_commutative and item.is_Pow and item.exp.is_Rational and item.exp.is_negative/if:item.exp != -1/else/if:len(item.args[0].args) != 1 and isinstance(item.base, Mul) {trail}
To avoid situations like #14160

## JuliaCodePrinter._print_Mul#for:item in args/if:item.is_commutative and item.is_Pow and item.exp.is_Rational and item.exp.is_negative/elif:item.is_Rational and item is not S.Infinity and item.p == 1/call:b.append {lead}
Save the Rational type in julia Unless the numerator is 1.
For example:
julia_code(Rational(3, 7)*x) --> (3 // 7) * x
julia_code(x/3) --> x / 3 but not x * (1 // 3)

## JuliaCodePrinter._print_Mul#for:item in pow_paren {lead}
To parenthesize Pow with exp = -1 and having more than one Symbol

## JuliaCodePrinter._print_Mul.multjoin {lead}
from here it differs from str.py to deal with "*" and ".*"

## JuliaCodePrinter._print_Mul.multjoin#assign:r {lead}
here we probably are assuming the constants will come first

## JuliaCodePrinter._print_Assignment#assign:lhs {lead}
Copied from codeprinter, but remove special MatrixSymbol treatment

## JuliaCodePrinter._print_Assignment#if:not self._settings["inline"] and isinstance(expr.rhs, Piecewise) {lead}
We special case assignments that take multiple lines

## JuliaCodePrinter._print_Assignment#if:not self._settings["inline"] and isinstance(expr.rhs, Piecewise)/assign:expressions {lead}
Here we modify Piecewise so each expression is now
an Assignment, and then continue on the print.

## JuliaCodePrinter._print_Assignment#if:self._settings["contract"] and (lhs.has(IndexedBase) or rhs.has(IndexedBase))/return {lead}
Here we check if there is looping to be done, and if so
print the required loops.

## JuliaCodePrinter._print_MatrixBase {lead}
Could generate quadrature code for definite Integrals?
_print_Integral = _print_not_supported

## JuliaCodePrinter._print_MatrixBase#if:S.Zero in A.shape {lead}
Handle zero dimensions:

## JuliaCodePrinter._print_MatrixBase#if:S.Zero in A.shape/elif:A.cols == 1/return {lead}
note .table would unnecessarily equispace the rows

## JuliaCodePrinter._print_SparseRepMatrix#assign:I {lead}
make row vectors of the indices and entries

## JuliaCodePrinter._print_jn {lead}
Note: as of 2022, Julia doesn't have spherical Bessel functions

## JuliaCodePrinter._print_Piecewise#if:expr.args[-1].cond != True/raise:ValueError {lead}
We need the last conditional to be a True, otherwise the resulting
function may not return a result.

## JuliaCodePrinter._print_Piecewise#if:self._settings["inline"]/assign:ecpairs {lead}
Express each (cond, expr) pair in a nested Horner form:
  (condition) .* (expr) + (not cond) .* (<others>)
Expressions that result in multiple statements won't work here.

## JuliaCodePrinter._print_Piecewise#if:self._settings["inline"]/return {lead}
Note: current need these outer brackets for 2*pw.  Would be
nicer to teach parenthesize() to do this for us when needed!

## JuliaCodePrinter.indent_code {doc}
Accepts a string of code or a list of code lines

## JuliaCodePrinter.indent_code#if:isinstance(code, str) {lead}
code mostly copied from ccode

## JuliaCodePrinter.indent_code#assign:code {lead}
pre-strip left-space from the code

## print_julia_code {doc}
Prints the Julia representation of the given expression.

    See `julia_code` for the meaning of the optional arguments.
    
