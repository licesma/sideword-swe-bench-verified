---
style: plain
---

## <module>#import:importlib.metadata {lead}
Ported from latex2sympy by @augustt198
https://github.com/augustt198/latex2sympy
See license in LICENSE.txt

## parse_latex#call:parser.removeErrorListeners {lead}
remove default console error listener

## convert_unary#if:unary.ADD()/elif:unary.SUB()/return {lead}
Use Integer(-n) instead of Mul(-1, n)

## convert_postfix_list#if:isinstance(res, sympy.Expr)/if:i == len(arr) - 1/return {trail}
nothing to multiply by

## convert_postfix_list#if:isinstance(res, sympy.Expr)/if:i == len(arr) - 1/else/if:i > 0/if:isinstance(left, sympy.Expr) and isinstance( right, sympy.Expr)/if:not (left_syms or right_syms) and str(res) == 'x' {lead}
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

## convert_atom#if:atom.LETTER()/if:atom.SINGLE_QUOTES()/assign:sname {trail}
put after subscript for easy identify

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

## convert_func#if:func.func_normal()/if:name in ("log", "lg", "ln")/if:func.subexpr()/elif:name == "lg" {trail}
ISO 80000-2:2019

## convert_func#if:func.func_normal()/if:name in ("log", "lg", "ln")/if:func.subexpr()/elif:name in ("ln", "log") {trail}
SymPy's latex printer prints ln as log by default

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
