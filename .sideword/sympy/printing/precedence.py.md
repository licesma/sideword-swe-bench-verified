---
style: plain
---

## <module> {doc}
A module providing information about the necessity of brackets

## PRECEDENCE {lead}
Default precedence values for some basic types

## PRECEDENCE_VALUES {lead}
A dictionary assigning precedence values to certain classes. These values are
treated like they were inherited, so not every single class has to be named
here.
Do not use this with printers other than StrPrinter

## PRECEDENCE_VALUES#key:TensMul {lead}
As soon as `TensMul` is a subclass of `Mul`, remove this:

## precedence_Mul {lead~1}
Sometimes it's not enough to assign a fixed precedence value to a
class. Then a function can be inserted in this dictionary that takes
an instance of this class as argument and returns the appropriate
precedence value.

## precedence_Mul {lead~2}
Precedence functions

## precedence {doc}
Returns the precedence of a given object.

    This is the precedence for StrPrinter.
    

## precedence_traditional {doc}
Returns the precedence of a given object according to the
    traditional rules of mathematics.

    This is the precedence for the LaTeX and pretty printer.
    

## precedence_traditional#import:sympy.core.expr {lead}
Integral, Sum, Product, Limit have the precedence of Mul in LaTeX,
the precedence of Atom for other printers:
