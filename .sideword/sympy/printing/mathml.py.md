---
style: plain
---

## <module> {doc}

A MathML printer.


## MathMLPrinterBase {doc}
Contains common code required for MathMLContentPrinter and
    MathMLPresentationPrinter.
    

## MathMLPrinterBase.__init__.RawText {lead}
Workaround to allow strings to remain unescaped
Based on
https://stackoverflow.com/questions/38015864/python-xml-dom-minidom-\
                             please-dont-escape-my-strings/38041194

## MathMLPrinterBase.doprint {doc}

        Prints the expression as MathML.
        

## MathMLPrinterBase.apply_patch#param:self {post}
Applying the patch of xml.dom.minidom bug
Date: 2011-11-18
Description: http://ronrothman.com/public/leftbraned/xml-dom-minidom\
                  -toprettyxml-and-silly-whitespace/#best-solution
Issue: http://bugs.python.org/issue4147
Patch: http://hg.python.org/cpython/rev/7262f8f276ff/

## MathMLPrinterBase.apply_patch.writexml~1#call:writer.write {lead}
indent = current indentation
addindent = indentation to add to higher levels
newl = newline string

## MathMLContentPrinter {doc}
Prints an expression to the Content MathML markup language.

    References: https://www.w3.org/TR/MathML2/chapter4.html
    

## MathMLContentPrinter.mathml_tag {doc}
Returns the MathML tag for an expression.

## MathMLContentPrinter.mathml_tag#assign:n {lead}
Not found in the MRO set

## MathMLContentPrinter._print_Mul#if:coeff is S.One and len(terms) == 1/return {lead}
XXX since the negative coefficient has been handled, I don't
think a coeff of 1 can remain

## MathMLContentPrinter._print_Add#for:arg in args[1:]/if:arg.could_extract_minus_sign()/assign:x {lead}
use minus

## MathMLContentPrinter._print_Add#for:arg in args[1:]/if:arg.could_extract_minus_sign()/assign:lastProcessed {lead}
invert expression since this is now minused

## MathMLContentPrinter._print_Piecewise#if:expr.args[-1].cond != True/raise:ValueError {lead}
We need the last conditional to be a True, otherwise the resulting
function may not return a result.

## MathMLContentPrinter._print_Rational#if:e.q == 1/assign:x {lead}
don't divide

## MathMLContentPrinter._print_Rational#assign:xnum {lead}
numerator

## MathMLContentPrinter._print_Rational#assign:xdenom {lead}
denominator

## MathMLContentPrinter._print_GoldenRatio {doc}
We use unicode #x3c6 for Greek letter phi as defined here
        http://www.w3.org/2003/entities/2007doc/isogrk1.html

## MathMLContentPrinter._print_Sum#return {lead}
Printer can be shared because Sum and Integral have the
same internal representation.

## MathMLContentPrinter._print_Symbol.translate {lead}
translate name, supers and subs to unicode characters

## MathMLContentPrinter._print_Pow#if:self._settings['root_notation'] and e.exp.is_Rational and e.exp.p == 1 {lead}
Here we use root instead of power if the exponent is the reciprocal
of an integer

## MathMLContentPrinter._print_list {doc}
MathML reference for the <list> element:
        http://www.w3.org/TR/MathML2/chapter4.html#contm.list

## MathMLContentPrinter._print_ProductSet {post}
XXX Symmetric difference is not supported for MathML content printers.

## MathMLPresentationPrinter {doc}
Prints an expression to the Presentation MathML markup language.

    References: https://www.w3.org/TR/MathML2/chapter3.html
    

## MathMLPresentationPrinter.mathml_tag {doc}
Returns the MathML tag for an expression.

## MathMLPresentationPrinter.mathml_tag#if:e.__class__.__name__ == "Mul" {lead}
Not found in the MRO set

## MathMLPresentationPrinter._print_Add#for:arg in args[1:]/if:arg.could_extract_minus_sign()/assign:x {lead}
use minus

## MathMLPresentationPrinter._print_Add#for:arg in args[1:]/if:arg.could_extract_minus_sign()/assign:y/arg:-arg {post}
invert expression since this is now minused

## MathMLPresentationPrinter._print_Rational#if:e.q == 1/return {lead}
don't divide

## MathMLPresentationPrinter._print_Integral#if:len(expr.limits) <= 3 and all(len(lim) == 1 for lim in expr.limits)/assign:mo {lead}
Only up to three-integral signs exists

## MathMLPresentationPrinter._print_Integral#if:len(expr.limits) <= 3 and all(len(lim) == 1 for lim in expr.limits)/else/for:lim in reversed(expr.limits) {lead}
Either more than three or limits provided

## MathMLPresentationPrinter._print_Integral#call:mrow.appendChild {lead}
print function

## MathMLPresentationPrinter._print_Integral#for:lim in reversed(expr.limits) {lead}
print integration variables

## MathMLPresentationPrinter._print_Symbol.translate {lead}
translate name, supers and subs to unicode characters

## MathMLPresentationPrinter._print_Symbol#if:style == 'bold' {lead}
Set bold font?

## MathMLPresentationPrinter._print_Pow#if:e.exp.is_Rational and abs(e.exp.p) == 1 and e.exp.q != 1 and self._settings['root_notation'] {lead}
Here we use root instead of power if the exponent is the
reciprocal of an integer

## MathMLPresentationPrinter._print_Derivative#assign:m {lead}
Determine denominator

## MathMLPresentationPrinter._print_Derivative#assign:dim {trail}
Total diff dimension, for numerator

## MathMLPresentationPrinter._print_Derivative#call:mrow.appendChild~2 {lead}
Print function

## MathMLPresentationPrinter._print_Float#assign:dps {lead}
Based off of that in StrPrinter

## MathMLPresentationPrinter._print_Float#assign:separator {lead}
Must always have a mul symbol (as 2.5 10^{20} just looks odd)
thus we use the number separator

## MathMLPresentationPrinter._print_Interval#if:i.start == i.end/call:brac.setAttribute~1 {lead}
Most often, this type of Interval is converted to a FiniteSet

## MathMLPresentationPrinter._print_BasisDependent#if:expr == expr.zero/return {lead}
Not clear if this is ever called

## MathMLPresentationPrinter._print_BasisDependent#for:system, vect in items/for:i, (k, v) in enumerate(inneritems)/if:v == 1/if:i {trail}
No + for first item

## MathMLPresentationPrinter._print_BasisDependent#for:system, vect in items/for:i, (k, v) in enumerate(inneritems)/if:v == 1/else/if:i {trail}
No + for first item

## MathMLPresentationPrinter._print_number_function#assign:sub {lead}
Print name_arg[0] for one argument or name_arg[0](arg[1])
for more than one argument

## MathMLPresentationPrinter._print_number_function#assign:mrow {lead}
TODO: copy-pasted from _print_Function: can we do better?

## mathml {doc}
Returns the MathML representation of expr. If printer is presentation
    then prints Presentation MathML else prints content MathML.
    

## MathMLPrinter {lead}
For backward compatibility
