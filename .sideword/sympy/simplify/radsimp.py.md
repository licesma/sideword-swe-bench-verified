---
style: plain
---

## collect#assign:cond {lead}
replace syms[i] if it is not x, -x or has Wild symbols

## collect#if:exact is None {lead}
see if other expressions should be considered

## collect#if:exact is None/for:i in Add.make_args(expr)/if:not i.is_Mul and i not in syms/else/assign:g {lead}
identify compound generators

## collect.parse_derivative#assign:expr, sym, order {lead}
scan derivatives tower in the input expression and return
underlying function and maximal differentiation order

## collect.parse_term {doc}
Parses expression expr and outputs tuple (sexpr, rat_expo,
        sym_expo, deriv)
        where:
         - sexpr is the base expression
         - rat_expo is the rational exponent that sexpr is raised to
         - sym_expo is the symbolic exponent that sexpr is raised to
         - deriv contains the derivatives of the expression

         For example, the output of x would be (x, 1, None, None)
         the output of 2**x would be (2, 1, x, None).
        

## collect.parse_expression {doc}
Parse terms searching for a pattern.
        Terms is a list of tuples as returned by parse_terms;
        Pattern is an expression treated as a product of factors.
        

## collect.parse_expression#if:len(terms) < len(pattern)/return {lead}
pattern is longer than matched product
so no chance for positive parsing result

## collect.parse_expression#if:len(terms) < len(pattern)/else/assign:terms {trail}
need a copy

## collect.parse_expression#if:len(terms) < len(pattern)/else/for:elem, e_rat, e_sym, e_ord in pattern/if:elem.is_Number and e_rat == 1 and e_sym is None/continue {lead}
a constant is a match for everything

## collect.parse_expression#if:len(terms) < len(pattern)/else/for:elem, e_rat, e_sym, e_ord in pattern/for:j in range(len(terms))/if:t_ord is not None {lead}
keeping track of whether one of the terms had
a derivative or not as this will require rebuilding
the expression later

## collect.parse_expression#if:len(terms) < len(pattern)/else/for:elem, e_rat, e_sym, e_ord in pattern/for:j in range(len(terms))/if:term.match(elem) is not None and (t_sym == e_sym or t_sym is not None and e_sym is not None and t_sym.match(e_sym) is not None)/if:exact is False/assign:expo {lead}
we don't have to be exact so find common exponent
for both expression's term and pattern's element

## collect.parse_expression#if:len(terms) < len(pattern)/else/for:elem, e_rat, e_sym, e_ord in pattern/for:j in range(len(terms))/if:term.match(elem) is not None and (t_sym == e_sym or t_sym is not None and e_sym is not None and t_sym.match(e_sym) is not None)/if:exact is False/if:common_expo is None/assign:common_expo {lead}
first time

## collect.parse_expression#if:len(terms) < len(pattern)/else/for:elem, e_rat, e_sym, e_ord in pattern/for:j in range(len(terms))/if:term.match(elem) is not None and (t_sym == e_sym or t_sym is not None and e_sym is not None and t_sym.match(e_sym) is not None)/if:exact is False/if:common_expo is None/else/if:common_expo != expo {lead}
common exponent was negotiated before so
there is no chance for a pattern match unless
common and current exponents are equal

## collect.parse_expression#if:len(terms) < len(pattern)/else/for:elem, e_rat, e_sym, e_ord in pattern/for:j in range(len(terms))/if:term.match(elem) is not None and (t_sym == e_sym or t_sym is not None and e_sym is not None and t_sym.match(e_sym) is not None)/if:exact is False/else/if:e_rat != t_rat or e_ord != t_ord {lead}
we ought to be exact so all fields of
interest must match in every details

## collect.parse_expression#if:len(terms) < len(pattern)/else/for:elem, e_rat, e_sym, e_ord in pattern/for:j in range(len(terms))/if:term.match(elem) is not None and (t_sym == e_sym or t_sym is not None and e_sym is not None and t_sym.match(e_sym) is not None)/call:elems.append {lead}
found common term so remove it from the expression
and try to match next element in the pattern

## collect.parse_expression#if:len(terms) < len(pattern)/else/for:elem, e_rat, e_sym, e_ord in pattern/for:j in range(len(terms))/else/return {lead}
pattern element not found

## collect#for:product in summa/for:symbol in syms/if:result is not None/if:not has_deriv {lead}
when there was derivative in current pattern we
will need to rebuild its expression from scratch

## collect#for:product in summa/for:symbol in syms/else/assign:disliked {lead}
none of the patterns matched

## collect#assign:collected {lead}
add terms now for each key

## collect_sqrt#assign:coeff, expr {lead}
this step will help to standardize any complex arguments
of sqrts

## collect_sqrt#assign:d {lead}
we only want radicals, so exclude Number handling; in this case
d will be evaluated

## collect_sqrt#if:not evaluate/assign:args {lead}
make the evaluated args canonical

## collect_sqrt#if:not evaluate/for:i, m in enumerate(args)/for:ci in c/if:ci.is_Pow and ci.exp.is_Rational and ci.exp.q == 2 or ci is S.ImaginaryUnit {lead}
XXX should this be restricted to ci.is_number as above?

## collect_abs._abs#if:not isinstance(A, Abs)/assign:A {lead}
reevaluate and make it unevaluated

## collect_abs._abs#call:args.extend~2/arg:nc {trail}
nc always go last

## collect_const#for:v in vars/for:m in Add.make_args(expr)/if:r.is_one/assign:fwas {lead}
only accept this as a true factor if
it didn't change an exponent from an Integer
to a non-Integer, e.g. 2/sqrt(2) -> sqrt(2)
-- we aren't looking for this sort of change

## collect_const#for:v in vars/for:k in ordered(terms)/if:Numbers and k.is_Number and v.is_Add {lead}
be careful not to let uneval become True unless
it must be because it's going to be more expensive
to rebuild the expression as an unevaluated one

## radsimp._num#assign:a, b, c, d, A, B, C, D {lead}
return the multiplier that will simplify the expression described
by rterms [(sqrt arg, coeff), ... ]

## radsimp.handle#import:sympy.simplify.simplify {lead}
Handle first reduces to the case
expr = 1/d, where d is an add, or d is base**p/2.
We do this by recursively calling handle on each piece.

## radsimp.handle#if:not symbolic and d.free_symbols {lead}
By this step, expr is 1/d, and d is not a mul.

## radsimp.handle#if:ispow2(d)/elif:d.is_Pow and (d.exp.is_integer or d.base.is_positive)/return {lead}
(1/d**i) = (1/d)**i

## radsimp.handle#assign:keep {lead}
handle 1/d treating d as an Add (though it may not be)

## radsimp.handle#assign:keep {trail}
keep changes that are made

## radsimp.handle#assign:d {lead}
flatten it and collect radicals after checking for special
conditions

## radsimp.handle#if:d.is_Atom {lead}
did it change?

## radsimp.handle#if:d.is_number {lead}
is it a number that might be handled easily?

## radsimp.handle#while:True/assign:collected {lead}
collect similar terms

## radsimp.handle#while:True/for:m in Add.make_args(d) {trail}
d might have become non-Add

## radsimp.handle#while:True/if:nrad < 1/elif:nrad > max_terms/assign:keep {lead}
there may have been invalid operations leading to this point
so don't keep changes, e.g. this expression is troublesome
in collecting terms so as not to raise the issue of 2834:
r = sqrt(sqrt(5) + 5)
eq = 1/(sqrt(5)*r + 2*sqrt(5)*sqrt(-sqrt(5) + 5) + 5*r)

## radsimp.handle#while:True/if:len(rterms) > 4/if:all(x.is_Integer and (y**2).is_Rational for x, y in rterms) {lead}
in general, only 4 terms can be removed with repeated squaring
but other considerations can guide selection of radical terms
so that radicals are removed

## radsimp.handle#while:True/if:len(rterms) > 4/if:all(x.is_Integer and (y**2).is_Rational for x, y in rterms)/else/assign:keep {lead}
is there anything else that might be attempted?

## split_surds#if:not b2 and len(b1) >= 2/assign:g1, b1n, b2 {lead}
only a common factor has been factored; split again
