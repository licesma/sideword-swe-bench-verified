---
style: plain
---

## <module> {doc}

R code printer

The RCodePrinter converts single SymPy expressions into single R expressions,
using the functions defined in math.h where possible.





## known_functions {lead}
dictionary mapping SymPy function to (argument_conditions, C_function).
Used in RCodePrinter._print_Function(self)

## known_functions#key:Abs {lead}
"Abs": [(lambda x: not x.is_integer, "fabs")],

## known_functions#key:sqrt {trail}
To enable automatic rewrite

## reserved_words {lead}
These are the core reserved words in the R language. Taken from:
https://cran.r-project.org/doc/manuals/r-release/R-lang.html#Reserved-words

## RCodePrinter {doc}
A printer to convert SymPy expressions to strings of R code

## RCodePrinter._get_loop_opening_ending {doc}
Returns a tuple (open_lines, close_lines) containing lists of codelines
        

## RCodePrinter._get_loop_opening_ending#for:i in indices/call:open_lines.append {lead}
R arrays start at 1 and end at dimension

## RCodePrinter._print_Assignment#if:isinstance(lhs, MatrixSymbol) {lead}
We special case assignments that take multiple lines
if isinstance(expr.rhs, Piecewise):
   from sympy.functions.elementary.piecewise import Piecewise
   # Here we modify Piecewise so each expression is now
   # an Assignment, and then continue on the print.
   expressions = []
   conditions = []
   for (e, c) in rhs.args:
       expressions.append(Assignment(lhs, e))
       conditions.append(c)
   temp = Piecewise(*zip(expressions, conditions))
   return self._print(temp)
elif isinstance(lhs, MatrixSymbol):

## RCodePrinter._print_Assignment#if:isinstance(lhs, MatrixSymbol)/assign:lines {lead}
Here we form an Assignment for each element in the array,
printing each one.

## RCodePrinter._print_Assignment#if:isinstance(lhs, MatrixSymbol)/elif:self._settings["contract"] and (lhs.has(IndexedBase) or rhs.has(IndexedBase))/return {lead}
Here we check if there is looping to be done, and if so
print the required loops.

## RCodePrinter._print_Piecewise#if:expr.args[-1].cond == True {lead}
This method is called only for inline if constructs
Top level piecewise is handled in doprint()

## RCodePrinter.indent_code {doc}
Accepts a string of code or a list of code lines

## print_rcode {doc}
Prints R representation of the given expression.
