---
style: plain
---

## <module> {doc}

A Printer for generating readable representation of most SymPy classes.


## StrPrinter._print_Heaviside#return {lead}
Same as _print_Function but uses pargs to suppress default 1/2 for
2nd args

## StrPrinter._print_Mul#assign:args {lead}
Check for unevaluated Mul. In this case we need to make sure the
identities are visible, multiple Rational factors are not combined
etc so we display in a straight-forward form that fully preserves all
args and their order.

## StrPrinter._print_Mul#if:args[0] is S.One or any( isinstance(a, Number) or a.is_Pow and all(ai.is_Integer for ai in a.args) for a in args[1:])/if:n and n[0].could_extract_minus_sign() {lead}
don't parenthesize first factor if negative

## StrPrinter._print_Mul#if:args[0] is S.One or any( isinstance(a, Number) or a.is_Pow and all(ai.is_Integer for ai in a.args) for a in args[1:])/if:len(d) > 1 and d[0].could_extract_minus_sign() {lead}
don't parenthesize first of denominator unless singleton

## StrPrinter._print_Mul#assign:a~1 {trail}
items in the numerator

## StrPrinter._print_Mul#assign:b {trail}
items that are in the denominator (if any)

## StrPrinter._print_Mul#assign:pow_paren {trail}
Will collect all pow with more than one base element and exp = -1

## StrPrinter._print_Mul#if:self.order not in ('old', 'none')/else/assign:args {lead}
use make_args in case expr was something like -x -> x

## StrPrinter._print_Mul.apow {lead}
Gather args for numerator/denominator

## StrPrinter._print_Mul#for:item in args/if:item.is_commutative and isinstance(item, Pow) and bool(item.exp.as_coeff_Mul()[0] < 0)/if:item.exp is not S.NegativeOne/else/if:len(item.args[0].args) != 1 and isinstance(item.base, (Mul, Pow))/call:pow_paren.append {lead}
To avoid situations like #14160

## StrPrinter._print_Mul#for:item in pow_paren {lead}
To parenthesize Pow with exp = -1 and having more than one Symbol

## StrPrinter._print_Permutation#if:perm_cyclic/assign:s~1 {lead}
before taking Cycle notation, see if the last element is
a singleton and move it to the head of the string

## StrPrinter._print_TensMul#assign:sign, args {lead}
prints expressions like "A(a)", "3*A(a)", "(1+x)*A(a)"

## StrPrinter._print_Pow#if:expr.is_commutative/if:-expr.exp is S.Half and not rational/return {lead}
Note: Don't test "expr.exp == -S.Half" here, because that will
match -0.5, which we don't want.

## StrPrinter._print_Pow#if:expr.is_commutative/if:expr.exp is -S.One/return {lead}
Similarly to the S.Half case, don't test with "==" here.

## StrPrinter._print_Pow#if:self.printmethod == '_sympyrepr' and expr.exp.is_Rational and expr.exp.q != 1/if:e.startswith('(Rational') {lead}
the parenthesized exp should be '(Rational(a, b))' so strip parens,
but just check to be sure.

## StrPrinter._print_Float#if:rv.startswith('+')/assign:rv {lead}
e.g., +inf -> inf

## StrPrinter._print_DMP#try/if:p.ring is not None/return {lead}
TODO incorporate order

## StrPrinter._print_Tr#return {lead}
TODO : Handle indices

## StrReprPrinter {doc}
(internal) -- see sstrrepr

## StrReprPrinter._print_Str#return {lead}
Str does not to be printed same as str here

## sstrrepr {doc}
return expr in mixed str/repr form

       i.e. strings are returned in repr form with quotes, and everything else
       is returned in str form.

       This function could be useful for hooking into sys.displayhook
    
