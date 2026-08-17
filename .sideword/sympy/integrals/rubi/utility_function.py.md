---
style: plain
---

## <module> {doc}

Utility functions for Rubi integration.

See: http://www.apmaths.uwo.ca/~arich/IntegrationRules/PortableDocumentFiles/Integration%20utility%20functions.pdf


## rubi_unevaluated_expr {doc}

    This is needed to convert `exp` as `Pow`.
    sympy's UnevaluatedExpr has an issue with `is_commutative`.
    

## Int {doc}

    Integrates given `expr` by matching rubi rules.
    

## Scan#for:i in expr {lead}
evaluates f applied to each element of expr in turn.

## MapAnd#if:x {lead}
MapAnd[f,l] applies f to the elements of list l until False is returned; else returns True

## NFreeQ {doc}
 Note that in rubi 4.10.8 this function was not defined in `Integration Utility Functions.m`,
    but was used in rules. So explicitly its returning `False`
    

## NFreeQ#return {post}
return not FreeQ(nodes, var)

## IntPart#if:ProductQ(u) {lead}
IntPart[u] returns the sum of the integer terms of u.

## FracPart#if:ProductQ(u) {lead}
FracPart[u] returns the sum of the non-integer terms of u.

## Subst#if:a.has(Function('Integrate'))/assign:a {lead}
substituting in `Function(Integrate)` won't take care of properties of Integral

## Subst#return/arg:x {post}
return a.xreplace({x: y})

## SqrtNumberQ#if:PowerQ(expr) {lead}
SqrtNumberQ[u] returns True if u^2 is a rational number; else it returns False.

## IntLinearcQ#return {lead}
returns True iff (a+b*x)^m*(c+d*x)^n is integrable wrt x in terms of non-hypergeometric functions.

## IntegerPowerQ#if:isinstance(u, sym_exp) {trail}
special case for exp

## AtomQ#if:expr in [None, True, False, _E] {trail}
[None, True, False] are atoms in mathematica and _E is also an atom

## AtomQ#if:expr in [None, True, False, _E]/else {lead}
elif isinstance(expr, list):
    return all(AtomQ(i) for i in expr)

## InverseFunctionQ#return {lead}
returns True if u is a call on an inverse function; else returns False.

## TrigHyperbolicFreeQ#if:AtomQ(u) {lead}
If u is free of trig, hyperbolic and calculus functions involving x, TrigHyperbolicFreeQ[u,x] returns true; else it returns False.

## InverseFunctionFreeQ#if:AtomQ(u) {lead}
If u is free of inverse, calculus and hypergeometric functions involving x, InverseFunctionFreeQ[u,x] returns true; else it returns False.

## PolynomialQ#if:isinstance(x, Pow)/if:isinstance(x.exp, Integer)/elif:isinstance(x.exp, (Float, Rational)) {trail}
not full - proof

## QuadraticQ#if:ListQ(u) {lead}
QuadraticQ(u, x) returns True iff u is a polynomial of degree 2 and not a monomial of the form a x^2

## LinearPairQ#return {lead}
LinearPairQ(u, v, x) returns True iff u and v are linear not equal x but u/v is a constant wrt x

## TrinomialParts#assign:u {lead}
If u is equivalent to a trinomial of the form a + b*x^n + c*x^(2*n) where n!=0, b!=0 and c!=0, TrinomialParts[u,x] returns the list {a,b,c,n}; else it returns False.

## TrinomialParts#if:PolynomialQ(u, x)/if:len(lst)<3 or EvenQ(sympify(len(lst))) or ZeroQ((len(lst)+1)/2) {post~1}
Catch(

## TrinomialParts#if:PolynomialQ(u, x)/if:len(lst)<3 or EvenQ(sympify(len(lst))) or ZeroQ((len(lst)+1)/2) {post~2}
  Scan(Function(if ZeroQ(lst), Null, Throw(False), Drop(Drop(Drop(lst, [(len(lst)+1)/2]), 1), -1];

## TrinomialParts#if:PolynomialQ(u, x)/if:len(lst)<3 or EvenQ(sympify(len(lst))) or ZeroQ((len(lst)+1)/2) {post~3}
 [First(lst), lst[(len(lst)+1)/2], Last(lst), (len(lst)-1)/2]):

## PolyQ#if:ListQ(u) {lead}
returns True iff u is a polynomial of degree n.

## EvenQ#return {lead}
gives True if expr is an even integer, and False otherwise.

## OddQ#param:u {post}
gives True if expr is an odd integer, and False otherwise.

## PerfectSquareQ#if:RationalQ(u) {lead}
(* If u is a rational number whose squareroot is rational or if u is of the form u1^n1 u2^n2 ...
and n1, n2, ... are even, PerfectSquareQ[u] returns True; else it returns False. *)

## PosQ#return {lead}
If u is not 0 and has a positive form, PosQ[u] returns True, else it returns False.

## ExpandLinearProduct#if:FreeQ([a, b], x) and PolynomialQ(u, x) {lead}
If u is a polynomial in x, ExpandLinearProduct[v,u,a,b,x] expands v*u into a sum of terms of the form c*v*(a+b*x)^n.

## NumericFactor#if:NumberQ(u) {lead}
returns the real numeric factor of u.

## MakeAssocList#if:alst is None {lead}
(* MakeAssocList[u,x,alst] returns an association list of gensymed symbols with the nonatomic
parameters of a u that are not integer powers, products or sums. *)

## MakeAssocList#if:AtomQ(u)/elif:FreeQ(u, x)/for:i in alst/if:PowerQ(i)/elif:len(i.args) > 1 {trail}
make sure args has length > 1, else causes index error some times

## GensymSubst#if:alst is None {lead}
(* GensymSubst[u,x,alst] returns u with the kernels in alst free of x replaced by gensymed names. *)

## GensymSubst#if:AtomQ(u)/elif:FreeQ(u, x)/for:i in alst/if:PowerQ(i)/elif:len(i.args) > 1 {trail}
make sure args has length > 1, else causes index error some times

## KernelSubst#if:AtomQ(u) {lead}
(* KernelSubst[u,x,alst] returns u with the gensymed names in alst replaced by kernels free of x. *)

## KernelSubst#if:AtomQ(u)/if:tmp == []/elif:len(tmp[0].args) > 1 {trail}
make sure args has length > 1, else causes index error some times

## MatchQ#assign:match {lead}
returns the matched arguments after matching pattern with expression

## FreeFactors#if:ProductQ(u) {lead}
returns the product of the factors of u free of x.

## NonfreeTerms#if:SumQ(u) {lead}
returns the sum of the terms of u free of x.

## CollectReciprocals#if:SumQ(expr) {lead}
Basis: e/(a+b x)+f/(c+d x)==(c e+a f+(d e+b f) x)/(a c+(b c+a d) x+b d x^2)

## CollectReciprocals#if:SumQ(expr)/if:match/try {trail}
.match() does not work peoperly always

## LeadFactor#if:ComplexNumberQ(u) and Re(u) == 0 {lead}
returns the leading factor of u.

## RemainingFactors#if:ComplexNumberQ(u) and Re(u) == 0 {lead}
returns the remaining factors of u.

## LeadDegree#assign:v {lead}
returns the degree of the leading factor of u.

## Numer#if:PowerQ(expr) {lead}
returns the numerator of u.

## Denom#if:PowerQ(u) {lead}
returns the denominator of u

## MergeMonomials#assign:pattern~1 {lead}
Basis: If  m/n\[Element]\[DoubleStruckCapitalZ], then z^m (c z^n)^p==(c z^n)^(m/n+p)/c^(m/n)

## MergeMonomials#assign:pattern~2 {lead}
Basis: If  m\[Element]\[DoubleStruckCapitalZ] \[And] b c-a d==0, then (a+b z)^m==b^m/d^m (c+d z)^m

## PerfectPowerTest#if:PolynomialQ(u, x) {lead}
If u (x) is equivalent to a polynomial raised to an integer power greater than 1,
PerfectPowerTest[u,x] returns u (x) as an expanded polynomial raised to the power;
else it returns False.

## SquareFreeFactorTest#if:PolynomialQ(u, x) {lead}
If u (x) can be square free factored, SquareFreeFactorTest[u,x] returns u (x) in
factored form; else it returns False.

## RationalFunctionQ#if:AtomQ(u) or FreeQ(u, x) {lead}
If u is a rational function of x, RationalFunctionQ[u,x] returns True; else it returns False.

## RationalFunctionFactors#if:ProductQ(u) {lead}
RationalFunctionFactors[u,x] returns the product of the factors of u that are rational functions of x.

## RationalFunctionExpand.cons_f1 {lead}
expr is a polynomial or rational function of x.
RationalFunctionExpand[u,x] returns the expansion of the factors of u that are rational functions times the other factors.

## SimplerQ#if:IntegerQ(u) {lead}
If u is simpler than v, SimplerQ(u, v) returns True, else it returns False.  SimplerQ(u, u) returns False

## SimplerSqrtQ#if:NegativeQ(v) and Not(NegativeQ(u)) {lead}
If Rt(u, 2) is simpler than Rt(v, 2), SimplerSqrtQ(u, v) returns True, else it returns False.  SimplerSqrtQ(u, u) returns False

## BinomialDegree#assign:bp {lead}
if u is a binomial. BinomialDegree[u,x] returns the degree of x in u.

## TrinomialDegree#assign:t {lead}
If u is equivalent to a trinomial of the form a + b*x^n + c*x^(2*n) where n!=0, b!=0 and c!=0, TrinomialDegree[u,x] returns n

## CancelCommonFactors._delete_cases#assign:lst {lead}
only for CancelCommonFactors

## CancelCommonFactors#if:ProductQ(u) {lead}
CancelCommonFactors[u,v] returns {u',v'} are the noncommon factors of u and v respectively.

## MonomialQ#if:isinstance(u, list) {lead}
If u is of the form a*x^n where n!=0 and a!=0, MonomialQ[u,x] returns True; else False

## MonomialSumQ#if:SumQ(u) {lead}
if u(x) is a sum and each term is free of x or an expression of the form a*x^n, MonomialSumQ(u, x) returns True; else it returns False

## MonomialExponent#assign:a {lead}
u is a monomial. MonomialExponent(u, x) returns the exponent of x in u

## LinearMatchQ#if:isinstance(u, list) {lead}
LinearMatchQ(u, x) returns True iff u matches patterns of the form a+b*x where a and b are free of x

## PolyGCD#return {lead}
(* u and v are polynomials in x. *)
(* PolyGCD[u,v,x] returns the factors of the gcd of u and v dependent on x. *)

## AlgebraicFunctionFactors#if:ProductQ(u) {lead}
(* AlgebraicFunctionFactors[u,x] returns the product of the factors of u that are algebraic functions of x. *)

## QuotientOfLinearsParts#if:LinearQ(u, x) {lead}
If u is equivalent to an expression of the form (a+b*x)/(c+d*x), QuotientOfLinearsParts[u,x]
  returns the list {a, b, c, d}.

## QuotientOfLinearsQ#if:ListQ(u) {lead}
(*QuotientOfLinearsQ[u,x] returns True iff u is equivalent to an expression of the form (a+b x)/(c+d x) where b!=0 and d!=0.*)

## AbsurdNumberQ {lead}
(*Definition: A number is absurd if it is a rational number, a positive rational number raised to a fractional power, or a product of absurd numbers.*)

## AbsurdNumberQ#if:PowerQ(u) {lead}
(* AbsurdNumberQ[u] returns True if u is an absurd number, else it returns False. *)

## AbsurdNumberFactors#if:AbsurdNumberQ(u) {lead}
(* AbsurdNumberFactors[u] returns the product of the factors of u that are absurd numbers. *)

## NonabsurdNumberFactors#if:AbsurdNumberQ(u) {lead}
(* NonabsurdNumberFactors[u] returns the product of the factors of u that are not absurd numbers. *)

## FactorAbsurdNumber#if:RationalQ(m) {lead}
(* m must be an absurd number.  FactorAbsurdNumber[m] returns the prime factorization of m *)
(* as list of base-degree pairs where the bases are prime numbers and the degrees are rational. *)

## FactorAbsurdNumber#return {lead}
CombineExponents[Sort[Flatten[Map[FactorAbsurdNumber,Apply[List,m]],1], Function[i1[[1]]<i2[[1]]]]]

## SubstForFractionalPower#if:AtomQ(u) {lead}
(* SubstForFractionalPower[u,v,n,w,x] returns u with subexpressions equal to v^(m/n) replaced
by x^m and x replaced by w. *)

## SubstForFractionalPowerOfQuotientOfLinears#assign:lst~1 {lead}
(* If u has a subexpression of the form ((a+b*x)/(c+d*x))^(m/n) where m and n>1 are integers,
SubstForFractionalPowerOfQuotientOfLinears[u,x] returns the list {v,n,(a+b*x)/(c+d*x),b*c-a*d} where v is u
with subexpressions of the form ((a+b*x)/(c+d*x))^(m/n) replaced by x^m and x replaced

## FractionalPowerOfQuotientOfLinears#if:AtomQ(u) or FreeQ(u, x) {lead}
(* If u has a subexpression of the form ((a+b*x)/(c+d*x))^(m/n),
FractionalPowerOfQuotientOfLinears[u,1,False,x] returns {n,(a+b*x)/(c+d*x)}; else it returns False. *)

## SubstForFractionalPowerQ#if:AtomQ(u) or FreeQ(u, x) {lead}
(* If the substitution x=v^(1/n) will not complicate algebraic subexpressions of u,
SubstForFractionalPowerQ[u,v,x] returns True; else it returns False. *)

## FractionalPowerOfSquareQ#if:AtomQ(u) {lead}
(* If a subexpression of u is of the form ((v+w)^2)^n where n is a fraction, *)
(* FractionalPowerOfSquareQ[u] returns (v+w)^2; else it returns False. *)

## FractionalPowerSubexpressionQ#if:AtomQ(u) {lead}
(* If a subexpression of u is of the form w^n where n is a fraction but not equal to v, *)
(* FractionalPowerSubexpressionQ[u,v,w] returns True; else it returns False. *)

## FactorNumericGcd#if:PowerQ(u) {lead}
(* FactorNumericGcd[u] returns u with the gcd of the numeric coefficients of terms of sums factored out. *)

## MergeableFactorQ#if:bas == v {lead}
(* MergeableFactorQ[bas,deg,v] returns True iff bas equals the base of a factor of v or bas is a factor of every term of v. *)

## MergeFactor#if:bas == v {lead}
(* If MergeableFactorQ[bas,deg,v], MergeFactor[bas,deg,v] return the product of bas^deg and v,
but with bas^deg merged into the factor of v whose base equals bas. *)

## MergeFactors#if:ProductQ(u) {lead}
(* MergeFactors[u,v] returns the product of u and v, but with the mergeable factors of u merged into v. *)

## TrigSimplifyQ#return {lead}
(* TrigSimplifyQ[u] returns True if TrigSimplify[u] actually simplifies u; else False. *)

## TrigSimplify#return {lead}
(* TrigSimplify[u] returns a bottom-up trig simplification of u. *)

## PositiveFactors#if:ZeroQ(u) {lead}
(* PositiveFactors[u] returns the positive factors of u *)

## NonpositiveFactors#if:ZeroQ(u) {lead}
(* NonpositiveFactors[u] returns the nonpositive factors of u *)

## PolynomialInSubst#assign:w {lead}
If u is a polynomial in v[x], PolynomialInSubst[u,v,x] returns the polynomial u in x.

## Distrib#if:SumQ(v) {lead}
Distrib[u,v] returns the sum of u times each term of v.

## DistributeDegree#if:AtomQ(u) {lead}
DistributeDegree[u,m] returns the product of the factors of u each raised to the mth degree.

## MonomialFactor#if:AtomQ(u) {lead}
MonomialFactor[u,x] returns the list {n,v} where x^n*v==u and n is free of x.

## FunctionOfLinear#if:len(args) == 2 {lead}
(* If u (x) is equivalent to an expression of the form f (a+b*x) and not the case that a==0 and
b==1, FunctionOfLinear[u,x] returns the list {f (x),a,b}; else it returns False. *)

## FunctionOfInverseLinear#if:len(args) == 2 {lead}
(* If u is a function of an inverse linear binomial of the form 1/(a+b*x),
FunctionOfInverseLinear[u,x] returns the list {a,b}; else it returns False. *)

## PureFunctionOfSinhQ#if:AtomQ(u) {lead}
(* If u is a pure function of Sinh[v] and/or Csch[v], PureFunctionOfSinhQ[u,v,x] returns True;
else it returns False. *)

## PureFunctionOfTanhQ#if:AtomQ(u) {lead}
(* If u is a pure function of Tanh[v] and/or Coth[v], PureFunctionOfTanhQ[u,v,x] returns True;
else it returns False. *)

## PureFunctionOfCoshQ#if:AtomQ(u) {lead}
(* If u is a pure function of Cosh[v] and/or Sech[v], PureFunctionOfCoshQ[u,v,x] returns True;
else it returns False. *)

## IntegerQuotientQ#return {lead}
(* If u/v is an integer, IntegerQuotientQ[u,v] returns True; else it returns False. *)

## OddQuotientQ#return {lead}
(* If u/v is odd, OddQuotientQ[u,v] returns True; else it returns False. *)

## EvenQuotientQ#return {lead}
(* If u/v is even, EvenQuotientQ[u,v] returns True; else it returns False. *)

## FindTrigFactor#if:u == 1 {lead}
(* If func[w]^m is a factor of u where m is odd and w is an integer multiple of v,
FindTrigFactor[func1,func2,u,v,True] returns the list {w,u/func[w]^n}; else it returns False. *)
(* If func[w]^m is a factor of u where m is odd and w is an integer multiple of v not equal to v,
FindTrigFactor[func1,func2,u,v,False] returns the list {w,u/func[w]^n}; else it returns False. *)

## FunctionOfSinhQ#if:AtomQ(u) {lead}
(* If u is a function of Sinh[v], FunctionOfSinhQ[u,v,x] returns True; else it returns False. *)

## FunctionOfSinhQ#if:AtomQ(u)/elif:HyperbolicQ(u) and IntegerQuotientQ(u.args[0], v)/if:OddQuotientQ(u.args[0], v)/return {lead}
(* Basis: If m odd, Sinh[m*v]^n is a function of Sinh[v]. *)

## FunctionOfSinhQ#if:AtomQ(u)/elif:HyperbolicQ(u) and IntegerQuotientQ(u.args[0], v)/return {lead}
(* Basis: If m even, Cos[m*v]^n is a function of Sinh[v]. *)

## FunctionOfSinhQ#if:AtomQ(u)/elif:IntegerPowerQ(u)/if:HyperbolicQ(u.base) and IntegerQuotientQ(u.base.args[0], v)/if:EvenQ(u.exp)/return {lead}
(* Basis: If m integer and n even, Hyper[m*v]^n is a function of Sinh[v]. *)

## FunctionOfSinhQ#if:AtomQ(u)/elif:ProductQ(u)/if:ListQ(lst) and EvenQuotientQ(lst[0], v)/return {lead}
(* Basis: If m even and n odd, Sinh[m*v]^n == Cosh[v]*u where u is a function of Sinh[v]. *)

## FunctionOfSinhQ#if:AtomQ(u)/elif:ProductQ(u)/if:ListQ(lst) and OddQuotientQ(lst[0], v)/return {lead}
(* Basis: If m odd and n odd, Cosh[m*v]^n == Cosh[v]*u where u is a function of Sinh[v]. *)

## FunctionOfSinhQ#if:AtomQ(u)/elif:ProductQ(u)/if:ListQ(lst)/return {lead}
(* Basis: If m integer and n odd, Tanh[m*v]^n == Cosh[v]*u where u is a function of Sinh[v]. *)

## FunctionOfCoshQ#if:AtomQ(u) {lead}
(* If u is a function of Cosh[v], FunctionOfCoshQ[u,v,x] returns True; else it returns False. *)

## FunctionOfCoshQ#if:AtomQ(u)/elif:HyperbolicQ(u) and IntegerQuotientQ(u.args[0], v)/return {lead}
(* Basis: If m integer, Cosh[m*v]^n is a function of Cosh[v]. *)

## FunctionOfCoshQ#if:AtomQ(u)/elif:IntegerPowerQ(u)/if:HyperbolicQ(u.base) and IntegerQuotientQ(u.base.args[0], v)/if:EvenQ(u.exp)/return {lead}
(* Basis: If m integer and n even, Hyper[m*v]^n is a function of Cosh[v]. *)

## FunctionOfCoshQ#if:AtomQ(u)/elif:ProductQ(u)/if:ListQ(lst)~1/return {lead}
(* Basis: If m integer and n odd, Sinh[m*v]^n == Sinh[v]*u where u is a function of Cosh[v]. *)

## FunctionOfCoshQ#if:AtomQ(u)/elif:ProductQ(u)/if:ListQ(lst)~2/return {lead}
(* Basis: If m integer and n odd, Tanh[m*v]^n == Sinh[v]*u where u is a function of Cosh[v]. *)

## FunctionOfTanhQ#if:AtomQ(u) {lead}
(* If u is a function of the form f[Tanh[v],Coth[v]] where f is independent of x,
FunctionOfTanhQ[u,v,x] returns True; else it returns False. *)

## FunctionOfHyperbolicQ#if:AtomQ(u) {lead}
(* If u (x) is equivalent to a function of the form f (Sinh[v],Cosh[v],Tanh[v],Coth[v],Sech[v],Csch[v])
where f is independent of x, FunctionOfHyperbolicQ[u,v,x] returns True; else it returns False. *)

## SubstForTrig {lead}
SubstForTrig[u_,sin_,cos_,v_,x_] :=
  If[AtomQ[u],
    u,
  If[TrigQ[u] && IntegerQuotientQ[u[[1]],v],
    If[u[[1]]===v || ZeroQ[u[[1]]-v],
      If[SinQ[u],
        sin,
      If[CosQ[u],
        cos,
      If[TanQ[u],
        sin/cos,
      If[CotQ[u],
        cos/sin,
      If[SecQ[u],
        1/cos,
      1/sin]]]]],
    Map[Function[SubstForTrig[#,sin,cos,v,x]],
            ReplaceAll[TrigExpand[Head[u][Simplify[u[[1]]/v]*x]],x->v]]],
  If[ProductQ[u] && CosQ[u[[1]]] && SinQ[u[[2]]] && ZeroQ[u[[1,1]]-v/2] && ZeroQ[u[[2,1]]-v/2],
    sin/2*SubstForTrig[Drop[u,2],sin,cos,v,x],
  Map[Function[SubstForTrig[#,sin,cos,v,x]],u]]]]

## SubstForTrig#if:AtomQ(u) {lead}
(* u (v) is an expression of the form f (Sin[v],Cos[v],Tan[v],Cot[v],Sec[v],Csc[v]). *)
(* SubstForTrig[u,sin,cos,v,x] returns the expression f (sin,cos,sin/cos,cos/sin,1/cos,1/sin). *)

## SubstForHyperbolic#if:AtomQ(u) {lead}
(* u (v) is an expression of the form f (Sinh[v],Cosh[v],Tanh[v],Coth[v],Sech[v],Csch[v]). *)
(* SubstForHyperbolic[u,sinh,cosh,v,x] returns the expression
f (sinh,cosh,sinh/cosh,cosh/sinh,1/cosh,1/sinh). *)

## SubstForFractionalPowerOfLinear#assign:lst {lead}
(* If u has a subexpression of the form (a+b*x)^(m/n) where m and n>1 are integers,
SubstForFractionalPowerOfLinear[u,x] returns the list {v,n,a+b*x,1/b} where v is u
with subexpressions of the form (a+b*x)^(m/n) replaced by x^m and x replaced
by -a/b+x^n/b, and all times x^(n-1); else it returns False. *)

## FractionalPowerOfLinear#if:AtomQ(u) or FreeQ(u, x) {lead}
If u has a subexpression of the form (a + b*x)**(m/n), FractionalPowerOfLinear(u, 1, False, x) returns [n, a + b*x], else it returns False.

## InverseFunctionOfLinear#if:AtomQ(u) or CalculusQ(u) or FreeQ(u, x) {lead}
(* If u has a subexpression of the form g[a+b*x] where g is an inverse function,
InverseFunctionOfLinear[u,x] returns g[a+b*x]; else it returns False. *)

## DeactivateTrig#return {lead}
(* u is a function of trig functions of a linear function of x. *)
(* DeactivateTrig[u,x] returns u with the trig functions replaced with inert trig functions. *)

## PiecewiseLinearQ#if:len(args) == 3 {lead}
(* If the derivative of u wrt x is a constant wrt x, PiecewiseLinearQ[u,x] returns True;
else it returns False. *)

## AbsurdNumberGCD#assign:lst {lead}
(* m, n, ... must be absurd numbers.  AbsurdNumberGCD[m,n,...] returns the gcd of m, n, ... *)

## AbsurdNumberGCDList#if:lst1 == [] {lead}
(* lst1 and lst2 must be absurd number prime factorization lists. *)
(* AbsurdNumberGCDList[lst1,lst2] returns the gcd of the absurd numbers represented by lst1 and lst2. *)

## TrigToExp {lead}
=================================

## TrigReduce {lead}
======================================

## FunctionOfTrig#if:len(args) == 1 {lead}
If u is a function of trig functions of v where v is a linear function of x,
FunctionOfTrig[u,x] returns v; else it returns False.

## AlgebraicTrigFunctionQ#if:AtomQ(u) {lead}
If u is algebraic function of trig functions, AlgebraicTrigFunctionQ(u,x) returns True; else it returns False.

## FunctionOfHyperbolic#if:len(x) == 1 {lead}
If u is a function of hyperbolic trig functions of v where v is linear in x,
FunctionOfHyperbolic(u,x) returns v; else it returns False.

## FunctionOfQ#if:FreeQ(u, x) {lead}
v is a function of x. If u is a function of v,  FunctionOfQ(v, u, x) returns True; else it returns False. *)

## PureFunctionOfSinQ#if:AtomQ(u) {lead}
If u is a pure function of Sin(v) and/or Csc(v), PureFunctionOfSinQ(u, v, x) returns True; else it returns False.

## PureFunctionOfCosQ#if:AtomQ(u) {lead}
If u is a pure function of Cos(v) and/or Sec(v), PureFunctionOfCosQ(u, v, x) returns True; else it returns False.

## PureFunctionOfTanQ#if:AtomQ(u) {lead}
If u is a pure function of Tan(v) and/or Cot(v), PureFunctionOfTanQ(u, v, x) returns True; else it returns False.

## PureFunctionOfCotQ#if:AtomQ(u) {lead}
If u is a pure function of Cot(v), PureFunctionOfCotQ(u, v, x) returns True; else it returns False.

## FunctionOfCosQ#if:AtomQ(u) {lead}
If u is a function of Cos[v], FunctionOfCosQ[u,v,x] returns True; else it returns False.

## FunctionOfCosQ#if:AtomQ(u)/elif:TrigQ(u) and IntegerQuotientQ(u.args[0], v)/return {lead}
Basis: If m integer, Cos[m*v]^n is a function of Cos[v]. *)

## FunctionOfCosQ#if:AtomQ(u)/elif:IntegerPowerQ(u)/if:TrigQ(u.base) and IntegerQuotientQ(u.base.args[0], v)/if:EvenQ(u.exp)/return {lead}
Basis: If m integer and n even, Trig[m*v]^n is a function of Cos[v]. *)

## FunctionOfCosQ#if:AtomQ(u)/elif:ProductQ(u)/if:ListQ(lst)~1/return {lead}
(* Basis: If m integer and n odd, Sin[m*v]^n == Sin[v]*u where u is a function of Cos[v]. *)

## FunctionOfCosQ#if:AtomQ(u)/elif:ProductQ(u)/if:ListQ(lst)~2/return {lead}
(* Basis: If m integer and n odd, Tan[m*v]^n == Sin[v]*u where u is a function of Cos[v]. *)

## FunctionOfSinQ#if:AtomQ(u) {lead}
If u is a function of Sin[v], FunctionOfSinQ[u,v,x] returns True; else it returns False.

## FunctionOfSinQ#if:AtomQ(u)/elif:TrigQ(u) and IntegerQuotientQ(u.args[0], v)/if:OddQuotientQ(u.args[0], v)/return {lead}
Basis: If m odd, Sin[m*v]^n is a function of Sin[v].

## FunctionOfSinQ#if:AtomQ(u)/elif:TrigQ(u) and IntegerQuotientQ(u.args[0], v)/return {lead}
Basis: If m even, Cos[m*v]^n is a function of Sin[v].

## FunctionOfSinQ#if:AtomQ(u)/elif:IntegerPowerQ(u)/if:TrigQ(u.base) and IntegerQuotientQ(u.base.args[0], v)/if:EvenQ(u.exp)/return {lead}
Basis: If m integer and n even, Hyper[m*v]^n is a function of Sin[v].

## FunctionOfSinQ#if:AtomQ(u)/elif:ProductQ(u)/if:ListQ(lst) and EvenQuotientQ(lst[0], v)/return {lead}
Basis: If m even and n odd, Sin[m*v]^n == Cos[v]*u where u is a function of Sin[v].

## FunctionOfSinQ#if:AtomQ(u)/elif:ProductQ(u)/if:ListQ(lst) and OddQuotientQ(lst[0], v)/return {lead}
Basis: If m odd and n odd, Cos[m*v]^n == Cos[v]*u where u is a function of Sin[v].

## FunctionOfSinQ#if:AtomQ(u)/elif:ProductQ(u)/if:ListQ(lst)/return {lead}
Basis: If m integer and n odd, Tan[m*v]^n == Cos[v]*u where u is a function of Sin[v].

## FunctionOfTanQ#if:AtomQ(u) {lead}
If u is a function of the form f[Tan[v],Cot[v]] where f is independent of x,
FunctionOfTanQ[u,v,x] returns True; else it returns False.

## FunctionOfTanWeight#if:AtomQ(u) {lead}
(* u is a function of the form f[Tan[v],Cot[v]] where f is independent of x.
FunctionOfTanWeight[u,v,x] returns a nonnegative number if u is best considered a function
of Tan[v]; else it returns a negative number. *)

## FunctionOfTrigQ#if:AtomQ(u) {lead}
If u (x) is equivalent to a function of the form f (Sin[v],Cos[v],Tan[v],Cot[v],Sec[v],Csc[v]) where f is independent of x, FunctionOfTrigQ[u,v,x] returns True; else it returns False.

## FunctionOfDensePolynomialsQ#if:FreeQ(u, x) {lead}
If all occurrences of x in u (x) are in dense polynomials, FunctionOfDensePolynomialsQ[u,x] returns True; else it returns False.

## FunctionOfLog#if:len(args) == 1 {lead}
If u (x) is equivalent to an expression of the form f (Log[a*x^n]), FunctionOfLog[u,x] returns
the list {f (x),a*x^n,n}; else it returns False.

## PowerVariableExpn#if:IntegerQ(m) {lead}
If m is an integer, u is an expression of the form f((c*x)**n) and g=GCD(m,n)>1,
PowerVariableExpn(u,m,x) returns the list {x**(m/g)*f((c*x)**(n/g)),g,c}; else it returns False.

## EulerIntegrandQ#assign:M~1 {lead}
Pattern 1

## EulerIntegrandQ#assign:M~2 {lead}
Pattern 2

## EulerIntegrandQ#assign:M~3 {lead}
Pattern 3

## SquareRootOfQuadraticSubst#if:AtomQ(u) or FreeQ(u, x) {lead}
SquareRootOfQuadraticSubst(u, vv, xx, x) returns u with fractional powers replaced by vv raised to the power and x replaced by xx.

## Divides#assign:v {lead}
If u divided by y is free of x, Divides[y,u,x] returns the quotient; else it returns False.

## DerivativeDivides {doc}

    If y not equal to x, y is easy to differentiate wrt x, and u divided by the derivative of y
    is free of x, DerivativeDivides[y,u,x] returns the quotient; else it returns False.
    

## EasyDQ#assign:u {lead}
If u is easy to differentiate wrt x,  EasyDQ(u, x) returns True; else it returns False *)

## ProductOfLinearPowersQ#assign:v {lead}
ProductOfLinearPowersQ(u, x) returns True iff u is a product of factors of the form v^n where v is linear in x

## AtomBaseQ#return {lead}
If u is an atom or an atom raised to an odd degree,  AtomBaseQ(u) returns True; else it returns False

## SumBaseQ#return {lead}
If u is a sum or a sum raised to an odd degree,  SumBaseQ(u) returns True; else it returns False

## NegSumBaseQ#return {lead}
If u is a sum or a sum raised to an odd degree whose lead term has a negative form,  NegSumBaseQ(u) returns True; else it returns False

## AllNegTermQ#if:PowerQ(u) {lead}
If all terms of u have a negative form, AllNegTermQ(u) returns True; else it returns False

## SomeNegTermQ#if:PowerQ(u) {lead}
If some term of u has a negative form,  SomeNegTermQ(u) returns True; else it returns False

## TrigSquareQ#return {lead}
If u is an expression of the form Sin(z)^2 or Cos(z)^2,  TrigSquareQ(u) returns True,  else it returns False

## RtAux#if:ComplexNumberQ(u)/if:Not(IntegerQ(a) and IntegerQ(b)) and IntegerQ(a/(a**2 + b**2)) and IntegerQ(b/(a**2 + b**2))/return {lead}
Basis: a+b*I==1/(a/(a^2+b^2)-b/(a^2+b^2)*I)

## TrigSquare#if:SumQ(u) {lead}
If u is an expression of the form a-a*Sin(z)^2 or a-a*Cos(z)^2, TrigSquare(u) returns Cos(z)^2 or Sin(z)^2 respectively,
else it returns False.

## IntSum#return~1 {lead}
If u is free of x or of the form c*(a+b*x)^m, IntSum[u,x] returns the antiderivative of u wrt x;
else it returns d*Int[v,x] where d*v=u and d is free of x.

## IntTerm#assign:c {lead}
If u is of the form c*(a+b*x)**m, IntTerm(u,x) returns the antiderivative of u wrt x;
else it returns d*Int(v,x) where d*v=u and d is free of x.

## ConstantFactor#if:FreeQ(u, x) {lead}
(* ConstantFactor[u,x] returns a 2-element list of the factors of u[x] free of x and the
factors not free of u[x].  Common constant factors of the terms of sums are also collected. *)

## CommonFactors#assign:lst1 {lead}
(* If lst is a list of n terms, CommonFactors[lst] returns a n+1-element list whose first
element is the product of the factors common to all terms of lst, and whose remaining
elements are quotients of each term divided by the common factor. *)

## FunctionOfExponentialQ#global:SbaseS {lead}
(* FunctionOfExponentialQ[u,x] returns True iff u is a function of F^v where F is a constant and v is linear in x, *)
(* and such an exponential explicitly occurs in u (i.e. not just implicitly in hyperbolic functions). *)

## FunctionOfExponential#assign:SbaseS, SexponS {lead}
(* u is a function of F^v where v is linear in x.  FunctionOfExponential[u,x] returns F^v. *)

## FunctionOfExponentialFunction#assign:SbaseS, SexponS {lead}
(* u is a function of F^v where v is linear in x.  FunctionOfExponentialFunction[u,x] returns u with F^v replaced by x. *)

## FunctionOfExponentialFunctionAux#global:SbaseS {lead}
(* u is a function of F^v where v is linear in x, and the fluid variables $base$=F and $expon$=v. *)
(* FunctionOfExponentialFunctionAux[u,x] returns u with F^v replaced by x. *)

## FunctionOfExponentialTest#global:SbaseS {lead}
(* FunctionOfExponentialTest[u,x] returns True iff u is a function of F^v where F is a constant and v is linear in x. *)
(* Before it is called, the fluid variables $base$ and $expon$ should be set to Null and $exponFlag$ to False. *)
(* If u is a function of F^v, $base$ and $expon$ are set to F and v, respectively. *)
(* If an explicit exponential occurs in u, $exponFlag$ is set to True. *)

## stdev {doc}
Calculates the standard deviation for a list of numbers.

## rubi_test#import:sympy {lead}
Returns True if (expr - optimal_output) is equal to 0 or a constant
expr: integrated expression
x: integration variable
expand=True equates `expr` with `optimal_output` in expanded form
_hyper_check=True evaluates numerically
_diff=True differentiates the expressions before equating
_numerical=True equates the expressions at random `x`. Normally used for large expressions.

## rubi_test#if:_numerical~1/try/for:i in range(0, 5) {trail}
check at 5 random points

## rubi_test#if:_numerical~1/try/except:*/pass {post}
return False

## rubi_test#if:_numerical~2/try/for:i in range(0, 5) {trail}
check at 5 random points

## rubi_test#if:_numerical~2/try/if:stdev(rand_val) < Pow(10, -3) {post}
return False

## rubi_test#if:_numerical~2/try/except:*/pass {post}
return False

## rubi_test#if:expand {trail}
expands the expression and equates

## If#if:cond {lead}
returns t if condition is true else f

## IntQuadraticQ#return {lead}
(* IntQuadraticQ[a,b,c,d,e,m,p,x] returns True iff (d+e*x)^m*(a+b*x+c*x^2)^p is integrable wrt x in terms of non-Appell functions. *)

## IntBinomialQ#if:len(args) == 8 {lead}
(* IntBinomialQ(a,b,c,n,m,p,x) returns True iff (c*x)^m*(a+b*x^n)^p is integrable wrt x in terms of non-hypergeometric functions. *)

## RectifyTangent#if:len(args) == 5 {lead}
(* RectifyTangent(u,a,b,r,x) returns an expression whose derivative equals the derivative of r*ArcTan(a+b*Tan(u)) wrt x. *)

## RectifyCotangent#if:len(args) == 5 {lead}
(* RectifyCotangent[u,a,b,r,x] returns an expression whose derivative equals the derivative of r*ArcTan[a+b*Cot[u]] wrt x. *)

## Condition#if:c {lead}
returns r if c is True

## SimpHelp#if:AtomQ(u)/elif:FreeQ(u, x)/return {post}
m = MatchQ[Rest[u],a_.+n_*Pi+b_.*v_ /; FreeQ[{a,b},x] && Not[FreeQ[v,x]] && EqQ[n^2,1/4]]
if EqQ(First(u), S(1)/2) and m:
   if
If[EqQ[First[u],1/2] && MatchQ[Rest[u],a_.+n_*Pi+b_.*v_ /; FreeQ[{a,b},x] && Not[FreeQ[v,x]] && EqQ[n^2,1/4]],
 If[MatchQ[Rest[u],n_*Pi+b_.*v_ /; FreeQ[b,x] && Not[FreeQ[v,x]] && EqQ[n^2,1/4]],
   Map[Function[1/2*#],Rest[u]],
 If[MatchQ[Rest[u],m_*a_.+n_*Pi+p_*b_.*v_ /; FreeQ[{a,b},x] && Not[FreeQ[v,x]] && IntegersQ[m/2,p/2]],
   Map[Function[1/2*#],Rest[u]],
 u]],

## SplitProduct#if:ProductQ(u) {lead}
(* If func[v] is True for a factor v of u, SplitProduct[func,u] returns {v, u/v} where v is the first such factor; else it returns False. *)

## SplitSum#if:SumQ(u) {lead}
(* If func[v] is nonatomic for a term v of u, SplitSum[func,u] returns {func[v], u-v} where v is the first such term; else it returns False. *)

## SubstFor#if:len(args) == 4/return {lead}
u is a function of v. SubstFor(w,v,u,x) returns w times u with v replaced by x.

## SubstFor#if:AtomQ(v) {lead}
u is a function of v. SubstFor(v, u, x) returns u with v replaced by x.

## SubstForAux#if:u==v {lead}
u is a function of v. SubstForAux(u, v, x) returns u with v replaced by x.

## FunctionOfTrigOfLinearQ#if:FunctionOfTrig(u, None, x) and AlgebraicTrigFunctionQ(u, x) and FunctionOfLinear(FunctionOfTrig(u, None, x), x) {lead}
If u is an algebraic function of trig functions of a linear function of x,
FunctionOfTrigOfLinearQ[u,x] returns True; else it returns False.

## ElementaryFunctionQ#if:AtomQ(u) {lead}
ElementaryExpressionQ[u] returns True if u is a sum, product, or power and all the operands
are elementary expressions; or if u is a call on a trig, hyperbolic, or inverse function
and all the arguments are elementary expressions; else it returns False.

## Part {trail}
see i = -1

## Dist#assign:u {lead}
Dist(u,v) returns the sum of u times each term of v, provided v is free of Int

## Dist#assign:u/arg:u {trail}
to replace back to sympy's exp

## PureFunctionOfCothQ#if:AtomQ(u) {lead}
If u is a pure function of Coth[v], PureFunctionOfCothQ[u,v,x] returns True;

## _ExpandIntegrand#assign:pattern10 {lead}
pattern9 = Pattern(UtilityOperator(F_**u_*(G_*u_*WC('b', S(1)) + a_)**WC('n', S(1)), x_), cons3, cons4, cons17, cons20)
def replacement9(b, G, n, a, F, u, x, m):
    return ReplaceAll(ExpandIntegrand(x**(-m)*(a + b*x)**n, x), Rule(x, G(u)))
rule9 = ReplacementRule(pattern9, replacement9)

## _ExpandIntegrand#assign:pattern12 {lead}
pattern11 = Pattern(UtilityOperator(u_*(F_*(x_*WC('d', S(1)) + WC('c', S(0)))*WC('b', S(1)) + WC('a', S(0)))**n_, x_), cons3, cons4, cons5, cons6, cons14, cons19, cons22)
def replacement11(b, c, n, a, F, u, x, d):
    return ExpandLinearProduct((a + b*F(c + d*x))**n, u, c, d, x)
rule11 = ReplacementRule(pattern11, replacement11)
