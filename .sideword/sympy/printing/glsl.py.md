---
style: plain
---

## GLSLPrinter {doc}

    Rudimentary, generic GLSL printing tools.

    Additional settings:
    'use_operators': Boolean (should the printer use operators for +,-,*, or functions?)
    

## GLSLPrinter.indent_code {doc}
Accepts a string of code or a list of code lines

## GLSLPrinter._print_MatrixElement#assign:nest {lead}
print('begin _print_MatrixElement')

## GLSLPrinter._print_MatrixElement#if:glsl_types and ((rows <= 4 and cols <=4) or nest)/return {lead}
print('end _print_MatrixElement case A',nest,glsl_types)

## GLSLPrinter._print_MatrixElement#if:glsl_types and ((rows <= 4 and cols <=4) or nest)/else/return {lead}
print('end _print_MatrixElement case B',nest,glsl_types)

## GLSLPrinter._get_loop_opening_ending#for:i in indices/call:open_lines.append {lead}
GLSL arrays start at 0 and end at dimension-1

## GLSLPrinter._print_Function_with_args#if:func in self.known_functions/elif:isinstance(func, Lambda)/return {lead}
inlined function

## GLSLPrinter._print_Piecewise#if:expr.args[-1].cond != True/raise:ValueError {lead}
We need the last conditional to be a True, otherwise the resulting
function may not return a result.

## GLSLPrinter._print_Piecewise#if:expr.has(Assignment)/else/assign:ecpairs {lead}
The piecewise was used in an expression, need to do inline
operators. This has the downside that inline operators will
not work for statements that span multiple lines (Matrix or
Indexed expressions).

## GLSLPrinter._print_Indexed#assign:dims {lead}
calculate index for 1d array

## GLSLPrinter._print_Pow#if:expr.exp == -1/else/return {lead}
return self.known_functions['pow']+'(%s, %s)' % (self._print(expr.base),e)

## GLSLPrinter._print_Add.add#return/arg:'add' {post}
return self.known_functions['add']+'(%s, %s)' % (a,b)

## GLSLPrinter._print_Add#if:len(neg) > 0/assign:neg {lead}
sum the absolute values of the negative terms

## GLSLPrinter._print_Add#if:len(neg) > 0/assign:s {lead}
then subtract them from the positive terms

## GLSLPrinter._print_Add#if:len(neg) > 0/assign:s/arg:'sub' {post}
s = self.known_functions['sub']+'(%s, %s)' % (pos,neg)

## GLSLPrinter._print_Mul.mul#return {lead}
return self.known_functions['mul']+'(%s, %s)' % (a,b)

## print_glsl {doc}
Prints the GLSL representation of the given expression.

       See GLSLPrinter init function for settings.
    
