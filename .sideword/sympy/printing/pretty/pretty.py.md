---
style: plain
---

## pprint_use_unicode {lead}
rename for usage from outside

## PrettyPrinter {doc}
Printer, which converts an expression into 2D ASCII-art figure.

## PrettyPrinter._print_stringPict {lead}
empty op so _print(stringPict) returns the same

## PrettyPrinter._print_Float#assign:full_prec {lead}
we will use StrPrinter's Float printer, but we need to handle the
full_prec ourselves, according to the self._print_level

## PrettyPrinter._print_Atom#try/return {lead}
print atoms like Exp1 or Pi

## PrettyPrinter._print_Infinity {lead}
Infinity inherits from Number, so we have to override _print_XXX order

## PrettyPrinter._print_subfactorial#if:not ((x.is_Integer and x.is_nonnegative) or x.is_Symbol) {lead}
Add parentheses if needed

## PrettyPrinter._print_factorial#if:not ((x.is_Integer and x.is_nonnegative) or x.is_Symbol) {lead}
Add parentheses if needed

## PrettyPrinter._print_factorial2#if:not ((x.is_Integer and x.is_nonnegative) or x.is_Symbol) {lead}
Add parentheses if needed

## PrettyPrinter._print_Cycle#if:dc == Cycle() {lead}
for Empty Cycle

## PrettyPrinter._print_Cycle#if:dc_list == [] {lead}
for Identity Cycle

## PrettyPrinter._print_Integral#assign:prettyF {lead}
Add parentheses if arg involves addition of terms and
create a pretty form for the argument

## PrettyPrinter._print_Integral#if:f.is_Add {lead}
XXX generalize parens

## PrettyPrinter._print_Integral#assign:arg {lead}
dx dy dz ...

## PrettyPrinter._print_Integral#for:x in integral.limits/if:prettyArg.width() > 1 {lead}
XXX qparens (parens if needs-parens)

## PrettyPrinter._print_Integral#assign:firstterm {lead}
\int \int \int ...

## PrettyPrinter._print_Integral#for:lim in integral.limits/assign:h {lead}
Create bar based on the height of the argument

## PrettyPrinter._print_Integral#for:lim in integral.limits/assign:ascii_mode {lead}
XXX hack!

## PrettyPrinter._print_Integral#for:lim in integral.limits/assign:pform {lead}
Construct the pretty form with the integral sign and the argument

## PrettyPrinter._print_Integral#for:lim in integral.limits/assign:pform.baseline {trail}
covering the whole argument

## PrettyPrinter._print_Integral#for:lim in integral.limits/if:len(lim) > 1/if:len(lim) == 2 {lead}
Create pretty forms for endpoints, if definite integral.
Do not print empty endpoints.

## PrettyPrinter._print_Integral#for:lim in integral.limits/if:len(lim) > 1/if:ascii_mode {trail}
XXX hack

## PrettyPrinter._print_Integral#for:lim in integral.limits/if:len(lim) > 1/if:ascii_mode/assign:spc~1 {lead}
Add spacing so that endpoint can more easily be
identified with the correct integral sign

## PrettyPrinter._print_Integral#for:lim in integral.limits/if:not ascii_mode {trail}
XXX hack

## PrettyPrinter._print_Integral#for:lim in integral.limits/if:firstterm/assign:s {trail}
first term

## PrettyPrinter._print_Product#if:self._use_unicode/assign:horizontal_chr {lead}
use unicode corners

## PrettyPrinter._print_Sum#if:f.is_Add {trail}
add parens

## PrettyPrinter._print_Sum#assign:first {lead}
\sum \sum \sum ...

## PrettyPrinter._print_Sum#for:lim in expr.limits/assign:d, h, slines, adjustment {lead}
Create sum sign based on the height of the argument

## PrettyPrinter._print_Sum#for:lim in expr.limits/if:first~2/assign:prettyF.baseline {lead}
change F baseline so it centers on the sign

## PrettyPrinter._print_Sum#for:lim in expr.limits/assign:pad~1 {lead}
put padding to the right

## PrettyPrinter._print_Sum#for:lim in expr.limits/assign:prettyF {lead}
put the present prettyF to the right

## PrettyPrinter._print_Sum#assign:ascii_adjustment {lead}
adjust baseline of ascii mode sigma with an odd height so that it is
exactly through the center

## PrettyPrinter._print_matrix_contents {doc}

        This method factors out what is essentially grid printing.
        

## PrettyPrinter._print_matrix_contents#assign:M {trail}
matrix

## PrettyPrinter._print_matrix_contents#assign:Ms {trail}
i,j -> pretty(M[i,j])

## PrettyPrinter._print_matrix_contents#assign:hsep {lead}
h- and v- spacers

## PrettyPrinter._print_matrix_contents#assign:maxw {lead}
max width for columns

## PrettyPrinter._print_matrix_contents#assign:D {lead}
drawing result

## PrettyPrinter._print_matrix_contents#for:i in range(M.rows)~2/for:j in range(M.cols)/assert:s.width() <= maxw[j] {lead}
reshape s to maxw
XXX this should be generalized, and go to stringPict.reshape ?

## PrettyPrinter._print_matrix_contents#for:i in range(M.rows)~2/for:j in range(M.cols)/assign:wdelta {lead}
hcenter it, +0.5 to the right                        2
( it's better to align formula starts for say 0 and r )
XXX this is not good in all cases -- maybe introduce vbaseline?

## PrettyPrinter._print_matrix_contents#for:i in range(M.rows)~2/for:j in range(M.cols)/if:D_row is None {lead}
we don't need vcenter cells -- this is automatically done in
a pretty way because when their baselines are taking into
account in .right()

## PrettyPrinter._print_matrix_contents#for:i in range(M.rows)~2/for:j in range(M.cols)/if:D_row is None/assign:D_row {trail}
first box in a row

## PrettyPrinter._print_matrix_contents#for:i in range(M.rows)~2/for:j in range(M.cols)/assign:D_row~1/arg:*D_row.right(' '*hsep)/arg:' '*hsep {trail}
h-spacer

## PrettyPrinter._print_matrix_contents#for:i in range(M.rows)~2/if:D is None/assign:D {trail}
first row in a picture

## PrettyPrinter._print_matrix_contents#for:i in range(M.rows)~2/for:_ in range(vsep) {lead}
v-spacer

## PrettyPrinter._print_matrix_contents#if:D is None/assign:D/arg:'' {trail}
Empty Matrix

## PrettyPrinter._print_TensorProduct#if:self._use_unicode {lead}
This should somehow share the code with _print_WedgeProduct:

## PrettyPrinter._print_WedgeProduct#if:self._use_unicode {lead}
This should somehow share the code with _print_TensorProduct:

## PrettyPrinter._print_MatrixElement#if:isinstance(expr.parent, MatrixSymbol) and expr.i.is_number and expr.j.is_number/else/assign:pform.prettyFunc {lead}
store pform parts so it can be reassembled e.g. when powered

## PrettyPrinter._print_MatrixSlice#import:sympy.matrices {lead}
XXX works only for applied functions

## PrettyPrinter._print_MatrixSlice#assign:pform.prettyFunc {lead}
store pform parts so it can be reassembled e.g. when powered

## PrettyPrinter._print_MatAdd#for:item in expr.args/if:s is None/assign:s {trail}
First element

## PrettyPrinter._print_HadamardPower#if:self._use_unicode {lead}
from sympy import MatAdd, MatMul

## PrettyPrinter._print_Parallel#for:item in expr.args/if:s is None/assign:s {trail}
First element

## PrettyPrinter._print_MIMOParallel#for:item in expr.args/if:s is None/assign:s {trail}
First element

## PrettyPrinter._print_MIMOParallel#for:item in expr.args/if:s is None/else {post}
s.baseline = s.height()//2

## PrettyPrinter._print_BasisDependent#for:system, vect in items/for:k, v in inneritems/if:v == 1 {lead}
if the coef of the basis vector is 1
we skip the 1

## PrettyPrinter._print_BasisDependent#for:system, vect in items/for:k, v in inneritems/if:v == 1/elif:v == -1 {lead}
Same for -1

## PrettyPrinter._print_BasisDependent#for:system, vect in items/for:k, v in inneritems/if:v == 1/else {lead}
For a general expr

## PrettyPrinter._print_BasisDependent#for:system, vect in items/for:k, v in inneritems/if:v == 1/else/assign:arg_str {lead}
We always wrap the measure numbers in
parentheses

## PrettyPrinter._print_BasisDependent#if:o1[0].startswith(" + ") {lead}
outstr = u("").join(o1)

## PrettyPrinter._print_BasisDependent#assign:lengths {lead}
Fixing the newlines

## PrettyPrinter._print_BasisDependent#for:i, partstr in enumerate(o1)/if:'\n' in partstr {lead}
XXX: What is this hack?

## PrettyPrinter._print_BasisDependent#for:i, partstr in enumerate(o1)/if:'\n' in partstr/if:'\N{RIGHT PARENTHESIS EXTENSION}' in tempstr {trail}
If scalar is a fraction

## PrettyPrinter._print_BasisDependent#for:i, partstr in enumerate(o1)/if:'\n' in partstr/if:'\N{RIGHT PARENTHESIS EXTENSION}' in tempstr/for:paren in range(len(tempstr))/if:tempstr[paren] == '\N{RIGHT PARENTHESIS EXTENSION}' and tempstr[paren + 1] == '\n'/assign:tempstr {lead}
We want to place the vector string after all the right parentheses, because
otherwise, the vector will be in the middle of the string

## PrettyPrinter._print_BasisDependent#for:i, partstr in enumerate(o1)/if:'\n' in partstr/if:'\N{RIGHT PARENTHESIS EXTENSION}' in tempstr/elif:'\N{RIGHT PARENTHESIS LOWER HOOK}' in tempstr/assign:index {lead}
We want to place the vector string after all the right parentheses, because
otherwise, the vector will be in the middle of the string. For this reason,
we insert the vector string at the rightmost index.

## PrettyPrinter._print_BasisDependent#for:i, partstr in enumerate(o1)/if:'\n' in partstr/if:'\N{RIGHT PARENTHESIS EXTENSION}' in tempstr/elif:'\N{RIGHT PARENTHESIS LOWER HOOK}' in tempstr/if:index != -1 {trail}
then this character was found in this string

## PrettyPrinter._print_BasisDependent#assign:n_newlines/arg:[len(x) for x in o1] {trail}
Width of part in its pretty form

## PrettyPrinter._print_BasisDependent#if:1 in flag {trail}
If there was a fractional scalar

## PrettyPrinter._print_BasisDependent#if:1 in flag/for:i, parts in enumerate(o1)/if:len(parts) == 1 {trail}
If part has no newline

## PrettyPrinter._print_NDimArray#assign:mat {lead}
leave eventual matrix elements unflattened

## PrettyPrinter._print_Piecewise#assign:maxw {lead}
max widths

## PrettyPrinter._print_Piecewise#assign:D~1 {lead}
FIXME: Refactor this code and matrix into some tabular environment.
drawing result

## PrettyPrinter._print_Piecewise#for:i in range(len_args)/for:j in range(2)/assign:D_row~1/arg:*D_row.right(' '*hsep)/arg:' '*hsep {trail}
h-spacer

## PrettyPrinter._print_Piecewise#for:i in range(len_args)/if:D is None/assign:D {trail}
first row in a picture

## PrettyPrinter._print_Piecewise#for:i in range(len_args)/for:_ in range(vsep) {lead}
v-spacer

## PrettyPrinter._print_hyper#assign:ap {lead}
FIXME refactor Matrix, Piecewise, and this into a tabular environment

## PrettyPrinter._print_hyper#assign:D~1 {lead}
Drawing result - first create the ap, bq vectors

## PrettyPrinter._print_hyper#for:v in [ap, bq]/if:D is None/assign:D {trail}
first row in a picture

## PrettyPrinter._print_hyper#assign:D.baseline {lead}
make sure that the argument `z' is centred vertically

## PrettyPrinter._print_hyper#assign:P~2 {lead}
insert horizontal separator

## PrettyPrinter._print_hyper#assign:D~3 {lead}
insert separating `|`

## PrettyPrinter._print_hyper#assign:D~4 {lead}
add parens

## PrettyPrinter._print_hyper#assign:above {lead}
create the F symbol

## PrettyPrinter._print_meijerg#param:self {post}
FIXME refactor Matrix, Piecewise, and this into a tabular environment

## PrettyPrinter._print_meijerg#assign:D.baseline {lead}
make sure that the argument `z' is centred vertically

## PrettyPrinter._print_meijerg#assign:P~2 {lead}
insert horizontal separator

## PrettyPrinter._print_meijerg#assign:D~3 {lead}
insert separating `|`

## PrettyPrinter._print_meijerg#assign:D~4 {lead}
add parens

## PrettyPrinter._print_meijerg#assign:above {lead}
create the G symbol

## PrettyPrinter._print_ExpBase#assign:base {lead}
TODO should exp_polar be printed differently?
     what about exp_polar(0), exp_polar(1)?

## PrettyPrinter._print_Function#return {lead}
optional argument func_name for supplying custom names
XXX works only for applied functions

## PrettyPrinter._helper_print_function#assign:pform.prettyFunc {lead}
store pform parts so it can be reassembled e.g. when powered

## PrettyPrinter._print_GeometryEntity#return {lead}
GeometryEntity is based on Tuple but should not print like a Tuple

## PrettyPrinter._print_Chi#assign:prettyFunc {lead}
This needs a special case since otherwise it comes out as greek
letter chi...

## PrettyPrinter._print_Chi#assign:pform.prettyFunc {lead}
store pform parts so it can be reassembled e.g. when powered

## PrettyPrinter._print_Add.pretty_negative {doc}
Prepend a minus sign to a pretty form. 

## PrettyPrinter._print_Add.pretty_negative#if:index == 0 {lead}
TODO: Move this code to prettyForm

## PrettyPrinter._print_Add.pretty_negative#return {lead}
Lower the binding to NEG, even if it was higher. Otherwise, it
will print as a + ( - (b)), instead of a - (b).

## PrettyPrinter._print_Mul#assign:args~1 {lead}
Check for unevaluated Mul. In this case we need to make sure the
identities are visible, multiple Rational factors are not combined
etc so we display in a straight-forward form that fully preserves all
args and their order.

## PrettyPrinter._print_Mul#if:args[0] is S.One or any(isinstance(arg, Number) for arg in args[1:])/assign:negone {lead}
XXX: This is a hack to work around the fact that
prettyForm.__mul__ absorbs a leading -1 in the args. Probably it
would be better to fix this in prettyForm.__mul__ instead.

## PrettyPrinter._print_Mul#assign:a~1 {trail}
items in the numerator

## PrettyPrinter._print_Mul#assign:b~1 {trail}
items that are in the denominator (if any)

## PrettyPrinter._print_Mul#assign:args~2 {lead}
If quantities are present append them at the back

## PrettyPrinter._print_Mul#for:item in args {lead}
Gather terms for numerator/denominator

## PrettyPrinter._print_Mul#assign:a~2 {lead}
Convert to pretty forms. Parentheses are added by `__mul__`.

## PrettyPrinter._print_Mul#if:len(b) == 0 {lead}
Construct a pretty form

## PrettyPrinter._print_nth_root {lead}
A helper function for _print_Pow to print x**(1/n)

## PrettyPrinter._print_nth_root#if:self._settings['use_unicode_sqrt_char'] and self._use_unicode and root == 2 and bpretty.height() == 1 and (bpretty.width() == 1 or (base.is_Integer and base.is_nonnegative)) {lead}
In very simple cases, use a single-char root sign

## PrettyPrinter._print_nth_root#assign:_zZ {lead}
Construct root sign, start with the \/ shape

## PrettyPrinter._print_nth_root#assign:rpretty {lead}
Constructing the number to put on root

## PrettyPrinter._print_nth_root#if:rpretty.height() != 1 {lead}
roots look bad if they are not a single line

## PrettyPrinter._print_nth_root#assign:exp {lead}
If power is half, no number should appear on top of root sign

## PrettyPrinter._print_nth_root#assign:rootsign~2 {lead}
Stack the exponent

## PrettyPrinter._print_nth_root#assign:linelength {lead}
Diagonal: length is one less than height of base

## PrettyPrinter._print_nth_root#assign:diagonal.baseline {lead}
Put baseline just below lowest line: next to exp

## PrettyPrinter._print_nth_root#assign:rootsign~3 {lead}
Make the root symbol

## PrettyPrinter._print_nth_root#assign:rootsign.baseline~2 {lead}
Det the baseline to match contents to fix the height
but if the height of bpretty is one, the rootsign must be one higher

## PrettyPrinter._print_nth_root#assign:s~1 {lead}
build result

## PrettyPrinter.__print_numer_denom#if:q == 1/elif:abs(p) >= 10 and abs(q) >= 10/if:p < 0 {lead}
If more than one digit in numer and denom, print larger fraction

## PrettyPrinter.__print_numer_denom#if:q == 1/elif:abs(p) >= 10 and abs(q) >= 10/if:p < 0/return {post}
Old printing method:
pform = prettyForm(str(-p))/prettyForm(str(q))
return prettyForm(binding=prettyForm.NEG, *pform.left('- '))

## PrettyPrinter._print_ImageSet#if:len(signature) == 1 {lead}
TODO: the stuff to the left of the | and the stuff to the right of
the | should have independent baselines, that way something like
ImageSet(Lambda(x, 1/x**2), S.Naturals) prints the "x in N" part
centered on the right instead of aligned with the fraction bar on
the left. The same also applies to ConditionSet and ComplexRegion

## PrettyPrinter._print_ConditionSet#if:self._use_unicode/assign:_and {lead}
using _and because and is a keyword and it is bad practice to
overwrite them

## PrettyPrinter._print_seq#try/if:not pforms/else/assign:s/arg:*stringPict.next(*pforms)/arg:*pforms {post}
XXX: Under the tests from #15686 the above raises:
AttributeError: 'Fake' object has no attribute 'baseline'
This is caught below but that is not the right way to
fix it.

## PrettyPrinter._print_seq#try/except:AttributeError/for:item in seq/if:s is None/assign:s {lead}
first element

## PrettyPrinter._print_number_function#assign:pform~1 {lead}
Print name_arg[0] for one argument or name_arg[0](arg[1])
for more than one argument

## PrettyPrinter._print_number_function#assign:prettyFunc {lead}
TODO: copy-pasted from _print_Function: can we do better?

## PrettyPrinter._print_DMP#try/if:p.ring is not None/return {lead}
TODO incorporate order

## PrettyPrinter._print_CompositeMorphism#assign:component_names_list {lead}
All components of the morphism have names and it is thus
possible to build the name of the composite.

## PrettyPrinter._print_Diagram#if:not diagram.premises/return {lead}
This is an empty diagram.

## PrettyPrinter._print_FreeModuleElement#return {lead}
Print as row vector for convenience, for now.

## PrettyPrinter._print_Tr#assign:pform~1 {lead}
TODO: Handle indices

## pretty {doc}
Returns a string containing the prettified form of expr.

    For information on keyword arguments see pretty_print function.

    

## pretty#assign:use_unicode {lead}
XXX: this is an ugly hack, but at least it works

## pretty_print {doc}
Prints expr in pretty form.

    pprint is just a shortcut for this function.

    Parameters
    ==========

    expr : expression
        The expression to print.

    wrap_line : bool, optional (default=True)
        Line wrapping enabled/disabled.

    num_columns : int or None, optional (default=None)
        Number of columns before line breaking (default to None which reads
        the terminal width), useful when using SymPy without terminal.

    use_unicode : bool or None, optional (default=None)
        Use unicode characters, such as the Greek letter pi instead of
        the string pi.

    full_prec : bool or string, optional (default="auto")
        Use full precision.

    order : bool or string, optional (default=None)
        Set to 'none' for long expressions if slow; default is None.

    use_unicode_sqrt_char : bool, optional (default=True)
        Use compact single-character square root symbol (when unambiguous).

    root_notation : bool, optional (default=True)
        Set to 'False' for printing exponents of the form 1/n in fractional form.
        By default exponent is printed in root form.

    mat_symbol_style : string, optional (default="plain")
        Set to "bold" for printing MatrixSymbols using a bold mathematical symbol face.
        By default the standard face is used.

    imaginary_unit : string, optional (default="i")
        Letter to use for imaginary unit when use_unicode is True.
        Can be "i" (default) or "j".
    

## pager_print {doc}
Prints expr using the pager, in pretty form.

    This invokes a pager command using pydoc. Lines are not wrapped
    automatically. This routine is meant to be used with a pager that allows
    sideways scrolling, like ``less -S``.

    Parameters are the same as for ``pretty_print``. If you wish to wrap lines,
    pass ``num_columns=None`` to auto-detect the width of the terminal.

    

## pager_print#if:'num_columns' not in settings/assign:settings['num_columns'] {trail}
disable line wrap
