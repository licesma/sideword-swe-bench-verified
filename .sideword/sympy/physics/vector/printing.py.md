---
style: plain
---

## VectorStrPrinter {doc}
String Printer for vector expressions. 

## VectorStrReprPrinter {doc}
String repr printer for vector expressions.

## VectorLatexPrinter {doc}
Latex Printer for vector expressions. 

## VectorLatexPrinter._print_Function#if:hasattr(self, '_print_' + func) and not isinstance(type(expr), UndefinedFunction)/else/assign:inv_trig_style {lead}
How inverse trig functions should be displayed, formats are:
abbreviated: asin, full: arcsin, power: sin^-1

## VectorLatexPrinter._print_Function#if:hasattr(self, '_print_' + func) and not isinstance(type(expr), UndefinedFunction)/else/assign:inv_trig_power_case {lead}
If we are dealing with a power-style inverse trig function

## VectorLatexPrinter._print_Function#if:hasattr(self, '_print_' + func) and not isinstance(type(expr), UndefinedFunction)/else/assign:can_fold_brackets {lead}
If it is applicable to fold the argument brackets

## VectorLatexPrinter._print_Function#if:hasattr(self, '_print_' + func) and not isinstance(type(expr), UndefinedFunction)/else/if:func in inv_trig_table {lead}
If the function is an inverse trig function, handle the style

## VectorLatexPrinter._print_Function#if:hasattr(self, '_print_' + func) and not isinstance(type(expr), UndefinedFunction)/else/if:func in inv_trig_table/if:inv_trig_style == "abbreviated"/elif:inv_trig_style == "power"/if:exp is not None {lead}
Can never fold brackets if we're raised to a power

## VectorLatexPrinter._print_Derivative#assign:der_expr {lead}
make sure it is in the right form

## VectorLatexPrinter._print_Derivative#assign:t {lead}
check if expr is a dynamicsymbol

## VectorLatexPrinter._print_Derivative#assign:dots {lead}
done checking

## VectorLatexPrinter._print_Derivative#if:dots == 1/else {trail}
Fallback to standard printing

## VectorPrettyPrinter {doc}
Pretty Printer for vectorialexpressions. 

## VectorPrettyPrinter._print_Derivative#assign:t {lead}
XXX use U('PARTIAL DIFFERENTIAL') here ?

## VectorPrettyPrinter._print_Derivative#if:len(pform.picture) > 1 {lead}
the following condition would happen with some sort of non-standard
dynamic symbol I guess, so we'll just print the SymPy way

## VectorPrettyPrinter._print_Derivative#if:dot_i >= 5 {lead}
There are only special symbols up to fourth-order derivatives

## VectorPrettyPrinter._print_Derivative#assign:dots {lead}
Deal with special symbols

## VectorPrettyPrinter._print_Derivative#if:not self._use_unicode {lead}
if unicode is false then calculate number of apostrophes needed and add to output

## VectorPrettyPrinter._print_Function#assign:func {lead}
XXX works only for applied functions

## VectorPrettyPrinter._print_Function#if:not (isinstance(func, UndefinedFunction) and (args == (t,))) {lead}
If this function is an Undefined function of t, it is probably a
dynamic symbol, so we'll skip the (t). The rest of the code is
identical to the normal PrettyPrinter code

## vsstrrepr {doc}
Function for displaying expression representation's with vector
    printing enabled.

    Parameters
    ==========

    expr : valid SymPy object
        SymPy expression to print.
    settings : args
        Same as the settings accepted by SymPy's sstrrepr().

    

## vpprint {doc}
Function for pretty printing of expressions generated in the
    sympy.physics vector package.

    Mainly used for expressions not inside a vector; the output of running
    scripts and generating equations of motion. Takes the same options as
    SymPy's pretty_print(); see that function for more information.

    Parameters
    ==========

    expr : valid SymPy object
        SymPy expression to pretty print
    settings : args
        Same as those accepted by SymPy's pretty_print.


    

## vpprint#assign:use_unicode {lead~1}
Note that this is copied from sympy.printing.pretty.pretty_print:

## vpprint#assign:use_unicode {lead~2}
XXX: this is an ugly hack, but at least it works
