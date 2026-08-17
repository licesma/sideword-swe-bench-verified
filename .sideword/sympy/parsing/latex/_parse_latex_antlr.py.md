---
style: plain
---

## <module> {lead}
Ported from latex2sympy by @augustt198
https://github.com/augustt198/latex2sympy
See license in LICENSE.txt

## parse_latex#call:parser.removeErrorListeners {lead}
remove default console error listener

## convert_unary#if:unary.ADD()/elif:unary.SUB()/if:numabs == 1/return {lead}
Use Integer(-1) instead of Mul(-1, 1)

## convert_postfix_list#if:isinstance(res, sympy.Expr)/if:i == len(arr) - 1/return {trail}
nothing to multiply by

## convert_postfix_list#if:isinstance(res, sympy.Expr)/if:i == len(arr) - 1/else/if:i > 0/if:isinstance(left, sympy.Expr) and isinstance( right, sympy.Expr)/if:len(left_syms) == 0 and len(right_syms) == 0 and str( res) == "x" {lead}
if the left and right sides contain no variables and the
symbol in between is 'x', treat as multiplication.

## convert_postfix_list#if:isinstance(res, sympy.Expr)/if:i == len(arr) - 1/else/return {lead}
multiply by next

## convert_postfix_list#if:isinstance(res, sympy.Expr)/else {trail}
must be derivative

## convert_atom#if:atom.LETTER()/if:atom.subexpr()/if:atom.subexpr().expr() {trail}
subscript is expr

## convert_atom#if:atom.LETTER()/if:atom.subexpr()/if:atom.subexpr().expr()/else {trail}
subscript is atom

## convert_atom#if:atom.LETTER()/elif:atom.SYMBOL()/if:s == "infty"/else/if:atom.subexpr()/if:atom.subexpr().expr() {trail}
subscript is expr

## convert_atom#if:atom.LETTER()/elif:atom.SYMBOL()/if:s == "infty"/else/if:atom.subexpr()/if:atom.subexpr().expr()/else {trail}
subscript is atom

## rule2text#assign:startIdx {lead}
starting index of starting token

## rule2text#assign:stopIdx {lead}
stopping index of stopping token

## convert_func#if:func.func_normal()/if:func.L_PAREN() {trail}
function called with parenthesis

## convert_func#if:func.func_normal()/if:name in [ "arcsin", "arccos", "arctan", "arccsc", "arcsec", "arccot" ] {lead}
change arc<trig> -> a<trig>

## convert_func#if:func.func_normal()/elif:func.LETTER() or func.SYMBOL()/assign:fname/arg:fname {trail}
can't be unicode

## convert_func#if:func.func_normal()/elif:func.LETTER() or func.SYMBOL()/if:func.subexpr()/if:func.subexpr().expr() {trail}
subscript is expr

## convert_func#if:func.func_normal()/elif:func.LETTER() or func.SYMBOL()/if:func.subexpr()/if:func.subexpr().expr()/else {trail}
subscript is atom

## convert_func#if:func.func_normal()/elif:func.LETTER() or func.SYMBOL()/while:input_args.args() {trail}
handle multiple arguments to function

## handle_integral#if:func.DIFFERENTIAL()/else/if:int_var/else/assign:int_var {lead}
Assume dx by default

## handle_sum_or_prod#if:func.supexpr().expr() {trail}
^{expr}

## handle_sum_or_prod#if:func.supexpr().expr()/else {trail}
^atom
