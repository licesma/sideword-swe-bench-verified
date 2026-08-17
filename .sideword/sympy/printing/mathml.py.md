---
style: plain
---

## <module> {doc}

A MathML printer.


## MathMLPrinter {doc}
Prints an expression to the MathML markup language

    Whenever possible tries to use Content markup and not Presentation markup.

    References: https://www.w3.org/TR/MathML3/
    

## MathMLPrinter.doprint {doc}

        Prints the expression as MathML.
        

## MathMLPrinter.mathml_tag {doc}
Returns the MathML tag for an expression.

## MathMLPrinter.mathml_tag#assign:n {lead}
Not found in the MRO set

## MathMLPrinter._print_Mul#if:coeff is S.One and len(terms) == 1/return {lead}
XXX since the negative coefficient has been handled, I don't
think a coeff of 1 can remain

## MathMLPrinter._print_Add#for:arg in args[1:]/if:_coeff_isneg(arg)/assign:x {lead}
use minus

## MathMLPrinter._print_Add#for:arg in args[1:]/if:_coeff_isneg(arg)/assign:lastProcessed {lead}
invert expression since this is now minused

## MathMLPrinter._print_Rational#if:e.q == 1/assign:x {lead}
don't divide

## MathMLPrinter._print_Rational#assign:xnum {lead}
numerator

## MathMLPrinter._print_Rational#assign:xdenom {lead}
denominator

## MathMLPrinter._print_GoldenRatio {doc}
We use unicode #x3c6 for Greek letter phi as defined here
        http://www.w3.org/2003/entities/2007doc/isogrk1.html

## MathMLPrinter._print_Sum#return {lead}
Printer can be shared because Sum and Integral have the
same internal representation.

## MathMLPrinter._print_Symbol#assign:greek_letters {lead}
translate name, supers and subs to unicode characters

## MathMLPrinter._print_Symbol#assign:greek_letters/arg:greeks {trail}
make a copy

## MathMLPrinter._print_Pow#if:e.exp.is_Rational and e.exp.p == 1 {lead}
Here we use root instead of power if the exponent is the reciprocal of an integer

## MathMLPrinter._print_list {doc}
MathML reference for the <list> element:
        http://www.w3.org/TR/MathML2/chapter4.html#contm.list

## MathMLPrinter.apply_patch#param:self {post}
Applying the patch of xml.dom.minidom bug
Date: 2011-11-18
Description: http://ronrothman.com/public/leftbraned/xml-dom-minidom-\
                  toprettyxml-and-silly-whitespace/#best-solution
Issue: http://bugs.python.org/issue4147
Patch: http://hg.python.org/cpython/rev/7262f8f276ff/

## MathMLPrinter.apply_patch.writexml~1#call:writer.write {lead}
indent = current indentation
addindent = indentation to add to higher levels
newl = newline string

## mathml {doc}
Returns the MathML representation of expr
