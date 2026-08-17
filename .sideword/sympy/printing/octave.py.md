---
style: plain
---

## <module> {doc}

Octave (and Matlab) code printer

The `OctaveCodePrinter` converts SymPy expressions into Octave expressions.
It uses a subset of the Octave language for Matlab compatibility.

A complete code generator, which uses `octave_code` extensively, can be found
in `sympy.utilities.codegen`.  The `codegen` module can be used to generate
complete source code files.



## known_fcns_src1 {lead}
List of known functions.  First, those that have the same name in
SymPy and Octave.   This is almost certainly incomplete!

## known_fcns_src2 {lead}
These functions have different names ("Sympy": "Octave"), more
generally a mapping to (argument_conditions, octave_function).

## known_fcns_src2#key:arg {trail}
arg/angle ok in Octave but only angle in Matlab

## OctaveCodePrinter {doc}

    A printer to convert expressions to strings of Octave/Matlab code.
    

## OctaveCodePrinter._default_settings {post}
Note: contract is for expressing tensors as loops (if True), or just
assignment (if False).  FIXME: this should be looked a more carefully
for Octave.

## OctaveCodePrinter._traverse_matrix_indices#assign:rows, cols {lead}
Octave uses Fortran order (column-major)

## OctaveCodePrinter._get_loop_opening_ending#for:i in indices/assign:var, start, stop {lead}
Octave arrays start at 1 and end at dimension

## OctaveCodePrinter._print_Mul#if:expr.is_number and expr.is_imaginary and (S.ImaginaryUnit*expr).is_Integer {lead}
print complex numbers nicely in Octave

## OctaveCodePrinter._print_Mul#assign:prec {lead}
cribbed from str.py

## OctaveCodePrinter._print_Mul#assign:a~1 {trail}
items in the numerator

## OctaveCodePrinter._print_Mul#assign:b {trail}
items that are in the denominator (if any)

## OctaveCodePrinter._print_Mul#assign:pow_paren {trail}
Will collect all pow with more than one base element and exp = -1

## OctaveCodePrinter._print_Mul#if:self.order not in ('old', 'none')/else/assign:args {lead}
use make_args in case expr was something like -x -> x

## OctaveCodePrinter._print_Mul#for:item in args {lead}
Gather args for numerator/denominator

## OctaveCodePrinter._print_Mul#for:item in args/if:item.is_commutative and item.is_Pow and item.exp.is_Rational and item.exp.is_negative/if:item.exp != -1/else/if:len(item.args[0].args) != 1 and isinstance(item.base, Mul) {trail}
To avoid situations like #14160

## OctaveCodePrinter._print_Mul#for:item in pow_paren {lead}
To parenthesize Pow with exp = -1 and having more than one Symbol

## OctaveCodePrinter._print_Mul.multjoin {lead}
from here it differs from str.py to deal with "*" and ".*"

## OctaveCodePrinter._print_Mul.multjoin#assign:r {lead}
here we probably are assuming the constants will come first

## OctaveCodePrinter._print_GoldenRatio#return {lead}
FIXME: how to do better, e.g., for octave_code(2*GoldenRatio)?
return self._print((1+sqrt(S(5)))/2)

## OctaveCodePrinter._print_Assignment#assign:lhs {lead}
Copied from codeprinter, but remove special MatrixSymbol treatment

## OctaveCodePrinter._print_Assignment#if:not self._settings["inline"] and isinstance(expr.rhs, Piecewise) {lead}
We special case assignments that take multiple lines

## OctaveCodePrinter._print_Assignment#if:not self._settings["inline"] and isinstance(expr.rhs, Piecewise)/assign:expressions {lead}
Here we modify Piecewise so each expression is now
an Assignment, and then continue on the print.

## OctaveCodePrinter._print_Assignment#if:self._settings["contract"] and (lhs.has(IndexedBase) or rhs.has(IndexedBase))/return {lead}
Here we check if there is looping to be done, and if so
print the required loops.

## OctaveCodePrinter._print_MatrixBase {lead}
Could generate quadrature code for definite Integrals?
_print_Integral = _print_not_supported

## OctaveCodePrinter._print_MatrixBase#if:(A.rows, A.cols) == (0, 0) {lead}
Handle zero dimensions:

## OctaveCodePrinter._print_MatrixBase#if:(A.rows, A.cols) == (0, 0)/elif:(A.rows, A.cols) == (1, 1)/return {lead}
Octave does not distinguish between scalars and 1x1 matrices

## OctaveCodePrinter._print_SparseMatrix#assign:I {lead}
make row vectors of the indices and entries

## OctaveCodePrinter#assign:_print_Matrix {lead}
FIXME: Str/CodePrinter could define each of these to call the _print
method from higher up the class hierarchy (see _print_NumberSymbol).
Then subclasses like us would not need to repeat all this.

## OctaveCodePrinter._print_lowergamma#return {lead}
Octave implements regularized incomplete gamma function

## OctaveCodePrinter._print_sinc#return {lead}
Note: Divide by pi because Octave implements normalized sinc function.

## OctaveCodePrinter._print_jn {lead}
Note: as of 2015, Octave doesn't have spherical Bessel functions

## OctaveCodePrinter._print_Piecewise#if:expr.args[-1].cond != True/raise:ValueError {lead}
We need the last conditional to be a True, otherwise the resulting
function may not return a result.

## OctaveCodePrinter._print_Piecewise#if:self._settings["inline"]/assign:ecpairs {lead}
Express each (cond, expr) pair in a nested Horner form:
  (condition) .* (expr) + (not cond) .* (<others>)
Expressions that result in multiple statements won't work here.

## OctaveCodePrinter._print_Piecewise#if:self._settings["inline"]/return {lead}
Note: current need these outer brackets for 2*pw.  Would be
nicer to teach parenthesize() to do this for us when needed!

## OctaveCodePrinter._print_zeta#if:len(expr.args) == 1/else/return {lead}
Matlab two argument zeta is not equivalent to SymPy's

## OctaveCodePrinter.indent_code {doc}
Accepts a string of code or a list of code lines

## OctaveCodePrinter.indent_code#if:isinstance(code, string_types) {lead}
code mostly copied from ccode

## OctaveCodePrinter.indent_code#assign:code {lead}
pre-strip left-space from the code

## print_octave_code {doc}
Prints the Octave (or Matlab) representation of the given expression.

    See `octave_code` for the meaning of the optional arguments.
    
