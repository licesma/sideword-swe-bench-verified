---
style: plain
---

## <module> {doc}

Handlers for predicates related to set membership: integer, rational, etc.


## _IntegerPredicate_number {lead}
IntegerPredicate

## _IntegerPredicate_number#try {lead}
helper function

## _~4 {doc}

    * Integer + Integer       -> Integer
    * Integer + !Integer      -> !Integer
    * !Integer + !Integer -> ?
    

## _~5 {doc}

    * Integer*Integer      -> Integer
    * Integer*Irrational   -> !Integer
    * Odd/Even             -> !Integer
    * Integer*Rational     -> ?
    

## _~8#decorator:RationalPredicate.register {lead}
RationalPredicate

## _~12 {doc}

    * Rational + Rational     -> Rational
    * Rational + !Rational    -> !Rational
    * !Rational + !Rational   -> ?
    

## _~13 {doc}

    * Rational ** Integer      -> Rational
    * Irrational ** Rational   -> Irrational
    * Rational ** Irrational   -> ?
    

## _~18#decorator:IrrationalPredicate.register {lead}
IrrationalPredicate

## _RealPredicate_number {lead}
RealPredicate

## _RealPredicate_number#assign:i {lead}
let as_real_imag() work first since the expression may
be simpler to evaluate

## _RealPredicate_number#if:i._prec != 1 {post}
allow None to be returned if we couldn't show for sure
that i was 0

## _~23 {doc}

    * Real + Real              -> Real
    * Real + (Complex & !Real) -> !Real
    

## _~24 {doc}

    * Real*Real               -> Real
    * Real*Imaginary          -> !Real
    * Imaginary*Imaginary     -> Real
    

## _~25 {doc}

    * Real**Integer              -> Real
    * Positive**Real             -> Real
    * Real**(Integer/Even)       -> Real if base is nonnegative
    * Real**(Integer/Odd)        -> Real
    * Imaginary**(Integer/Even)  -> Real
    * Imaginary**(Integer/Odd)   -> not Real
    * Imaginary**Real            -> ? since Real could be 0 (giving real)
                                    or 1 (giving imaginary)
    * b**Imaginary               -> Real if log(b) is imaginary and b != 0
                                    and exponent != integer multiple of
                                    I*pi/log(b)
    * Real**Real                 -> ? e.g. sqrt(-1) is imaginary and
                                    sqrt(2) is not
    

## _~25#if:expr.base.func == exp or (expr.base.is_Pow and expr.base.base == E)/assign:i {lead}
If the i = (exp's arg)/(I*pi) is an integer or half-integer
multiple of I*pi then 2*i will be an integer. In addition,
exp(i*I*pi) = (-1)**i so the overall realness of the expr
can be determined by replacing exp(i*I*pi) with (-1)**i.

## _~25#if:ask(Q.imaginary(expr.exp), assumptions)/if:imlog is not None/return {lead}
I**i -> real, log(I) is imag;
(2*I)**i -> complex, log(2*I) is not imag

## _~30#decorator:ExtendedRealPredicate.register {lead}
ExtendedRealPredicate

## _~33#decorator:HermitianPredicate.register {lead}
HermitianPredicate

## _~34 {doc}

    * Hermitian + Hermitian  -> Hermitian
    * Hermitian + !Hermitian -> !Hermitian
    

## _~35 {doc}

    As long as there is at most only one noncommutative term:

    * Hermitian*Hermitian         -> Hermitian
    * Hermitian*Antihermitian     -> !Hermitian
    * Antihermitian*Antihermitian -> Hermitian
    

## _~36 {doc}

    * Hermitian**Integer -> Hermitian
    

## _~40#decorator:ComplexPredicate.register_many {lead}
ComplexPredicate

## _Imaginary_number {lead}
ImaginaryPredicate

## _Imaginary_number#assign:r {lead}
let as_real_imag() work first since the expression may
be simpler to evaluate

## _Imaginary_number#if:r._prec != 1 {post}
allow None to be returned if we couldn't show for sure
that r was 0

## _~49 {doc}

    * Imaginary + Imaginary -> Imaginary
    * Imaginary + Complex   -> ?
    * Imaginary + Real      -> !Imaginary
    

## _~49#for:arg in expr.args/else/if:reals in (1, len(expr.args))/return {lead}
two reals could sum 0 thus giving an imaginary

## _~50 {doc}

    * Real*Imaginary      -> Imaginary
    * Imaginary*Imaginary -> Real
    

## _~51 {doc}

    * Imaginary**Odd        -> Imaginary
    * Imaginary**Even       -> Real
    * b**Imaginary          -> !Imaginary if exponent is an integer
                               multiple of I*pi/log(b)
    * Imaginary**Real       -> ?
    * Positive**Real        -> Real
    * Negative**Integer     -> Real
    * Negative**(Integer/2) -> Imaginary
    * Negative**Real        -> not Imaginary if exponent is not Rational
    

## _~51#if:ask(Q.imaginary(expr.exp), assumptions)/if:imlog is not None/return {lead}
I**i -> real; (2*I)**i -> complex ==> not imaginary

## _~52#if:expr.args[0].func == exp or (expr.args[0].is_Pow and expr.args[0].base == E) {lead}
XXX it should be enough to do
return ask(Q.nonpositive(expr.args[0]), assumptions)
but ask(Q.nonpositive(exp(x)), Q.imaginary(x)) -> None;
it should return True since exp(x) will be either 0 or complex

## _~56#decorator:AntihermitianPredicate.register {lead}
AntihermitianPredicate

## _~57 {doc}

    * Antihermitian + Antihermitian  -> Antihermitian
    * Antihermitian + !Antihermitian -> !Antihermitian
    

## _~58 {doc}

    As long as there is at most only one noncommutative term:

    * Hermitian*Hermitian         -> !Antihermitian
    * Hermitian*Antihermitian     -> Antihermitian
    * Antihermitian*Antihermitian -> !Antihermitian
    

## _~59 {doc}

    * Hermitian**Integer  -> !Antihermitian
    * Antihermitian**Even -> !Antihermitian
    * Antihermitian**Odd  -> Antihermitian
    

## _~61#decorator:AlgebraicPredicate.register_many {lead}
AlgebraicPredicate
