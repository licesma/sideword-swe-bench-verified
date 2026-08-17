---
style: plain
---

## <module> {doc}

Javascript code printer

The JavascriptCodePrinter converts single sympy expressions into single
Javascript expressions, using the functions defined in the Javascript
Math object where possible.



## known_functions {lead}
dictionary mapping sympy function to (argument_conditions, Javascript_function).
Used in JavascriptCodePrinter._print_Function(self)

## JavascriptCodePrinter {doc}
"A Printer to convert python expressions to strings of javascript code
    

## JavascriptCodePrinter._get_loop_opening_ending#for:i in indices/call:open_lines.append {lead}
Javascript arrays start at 0 and end at dimension-1

## JavascriptCodePrinter._print_Indexed#assign:dims {lead}
calculate index for 1d array

## JavascriptCodePrinter._print_Piecewise#if:expr.args[-1].cond != True/raise:ValueError {lead}
We need the last conditional to be a True, otherwise the resulting
function may not return a result.

## JavascriptCodePrinter._print_Piecewise#if:expr.has(Assignment)/else/assign:ecpairs {lead}
The piecewise was used in an expression, need to do inline
operators. This has the downside that inline operators will
not work for statements that span multiple lines (Matrix or
Indexed expressions).

## JavascriptCodePrinter.indent_code {doc}
Accepts a string of code or a list of code lines

## print_jscode {doc}
Prints the Javascript representation of the given expression.

       See jscode for the meaning of the optional arguments.
    
