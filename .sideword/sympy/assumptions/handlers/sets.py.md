---
style: plain
---

## <module> {doc}

Handlers for predicates related to set membership: integer, rational, etc.


## AskIntegerHandler {doc}

    Handler for Q.integer
    Test that an expression belongs to the field of integer numbers
    

## AskIntegerHandler._number#try {lead}
helper method

## AskIntegerHandler.Add {doc}

        Integer + Integer       -> Integer
        Integer + !Integer      -> !Integer
        !Integer + !Integer -> ?
        

## AskIntegerHandler.Mul {doc}

        Integer*Integer      -> Integer
        Integer*Irrational   -> !Integer
        Odd/Even             -> !Integer
        Integer*Rational     -> ?
        

## AskIntegerHandler.Rational#return {lead}
rationals with denominator one get
evaluated to Integers

## AskRationalHandler {doc}

    Handler for Q.rational
    Test that an expression belongs to the field of rational numbers
    

## AskRationalHandler.Add {doc}

        Rational + Rational     -> Rational
        Rational + !Rational    -> !Rational
        !Rational + !Rational   -> ?
        

## AskRationalHandler.Pow {doc}

        Rational ** Integer      -> Rational
        Irrational ** Rational   -> Irrational
        Rational ** Irrational   -> ?
        

## AskRationalHandler#assign:Rational, Float {trail}
Float is finite-precision

## AskRealHandler {doc}

    Handler for Q.real
    Test that an expression belongs to the field of real numbers
    

## AskRealHandler._number#assign:i {lead}
let as_real_imag() work first since the expression may
be simpler to evaluate

## AskRealHandler._number#if:i._prec != 1 {post}
allow None to be returned if we couldn't show for sure
that i was 0

## AskRealHandler.Add {doc}

        Real + Real              -> Real
        Real + (Complex & !Real) -> !Real
        

## AskRealHandler.Mul {doc}

        Real*Real               -> Real
        Real*Imaginary          -> !Real
        Imaginary*Imaginary     -> Real
        

## AskRealHandler.Pow {doc}

        Real**Integer              -> Real
        Positive**Real             -> Real
        Real**(Integer/Even)       -> Real if base is nonnegative
        Real**(Integer/Odd)        -> Real
        Imaginary**(Integer/Even)  -> Real
        Imaginary**(Integer/Odd)   -> not Real
        Imaginary**Real            -> ? since Real could be 0 (giving real) or 1 (giving imaginary)
        b**Imaginary               -> Real if log(b) is imaginary and b != 0 and exponent != integer multiple of I*pi/log(b)
        Real**Real                 -> ? e.g. sqrt(-1) is imaginary and sqrt(2) is not
        

## AskRealHandler.Pow#if:expr.base.func == exp/assign:i {lead}
If the i = (exp's arg)/(I*pi) is an integer or half-integer
multiple of I*pi then 2*i will be an integer. In addition,
exp(i*I*pi) = (-1)**i so the overall realness of the expr
can be determined by replacing exp(i*I*pi) with (-1)**i.

## AskRealHandler.Pow#if:ask(Q.imaginary(expr.exp), assumptions)/if:imlog is not None/return {lead}
I**i -> real, log(I) is imag;
(2*I)**i -> complex, log(2*I) is not imag

## AskExtendedRealHandler {doc}

    Handler for Q.extended_real
    Test that an expression belongs to the field of extended real numbers,
    that is real numbers union {Infinity, -Infinity}
    

## AskHermitianHandler {doc}

    Handler for Q.hermitian
    Test that an expression belongs to the field of Hermitian operators
    

## AskHermitianHandler.Add {doc}

        Hermitian + Hermitian  -> Hermitian
        Hermitian + !Hermitian -> !Hermitian
        

## AskHermitianHandler.Mul {doc}

        As long as there is at most only one noncommutative term:
        Hermitian*Hermitian         -> Hermitian
        Hermitian*Antihermitian     -> !Hermitian
        Antihermitian*Antihermitian -> Hermitian
        

## AskHermitianHandler.Pow {doc}

        Hermitian**Integer -> Hermitian
        

## AskComplexHandler {doc}

    Handler for Q.complex
    Test that an expression belongs to the field of complex numbers
    

## AskComplexHandler#assign:Number, sin, cos, log, exp, re, im, NumberSymbol, Abs, ImaginaryUnit {trail}
they are all complex functions or expressions

## AskImaginaryHandler {doc}

    Handler for Q.imaginary
    Test that an expression belongs to the field of imaginary numbers,
    that is, numbers in the form x*I, where x is real
    

## AskImaginaryHandler._number#assign:r {lead}
let as_real_imag() work first since the expression may
be simpler to evaluate

## AskImaginaryHandler._number#if:r._prec != 1 {post}
allow None to be returned if we couldn't show for sure
that r was 0

## AskImaginaryHandler.Add {doc}

        Imaginary + Imaginary -> Imaginary
        Imaginary + Complex   -> ?
        Imaginary + Real      -> !Imaginary
        

## AskImaginaryHandler.Add#for:arg in expr.args/else/if:reals == 1 or (len(expr.args) == reals)/return {lead}
two reals could sum 0 thus giving an imaginary

## AskImaginaryHandler.Mul {doc}

        Real*Imaginary      -> Imaginary
        Imaginary*Imaginary -> Real
        

## AskImaginaryHandler.Pow {doc}

        Imaginary**Odd        -> Imaginary
        Imaginary**Even       -> Real
        b**Imaginary          -> !Imaginary if exponent is an integer multiple of I*pi/log(b)
        Imaginary**Real       -> ?
        Positive**Real        -> Real
        Negative**Integer     -> Real
        Negative**(Integer/2) -> Imaginary
        Negative**Real        -> not Imaginary if exponent is not Rational
        

## AskImaginaryHandler.Pow#if:ask(Q.imaginary(expr.exp), assumptions)/if:imlog is not None/return {trail}
I**i -> real; (2*I)**i -> complex ==> not imaginary

## AskImaginaryHandler.log#if:expr.args[0].func == exp {lead}
XXX it should be enough to do
return ask(Q.nonpositive(expr.args[0]), assumptions)
but ask(Q.nonpositive(exp(x)), Q.imaginary(x)) -> None;
it should return True since exp(x) will be either 0 or complex

## AskAntiHermitianHandler {doc}

    Handler for Q.antihermitian
    Test that an expression belongs to the field of anti-Hermitian operators,
    that is, operators in the form x*I, where x is Hermitian
    

## AskAntiHermitianHandler.Add {doc}

        Antihermitian + Antihermitian  -> Antihermitian
        Antihermitian + !Antihermitian -> !Antihermitian
        

## AskAntiHermitianHandler.Mul {doc}

        As long as there is at most only one noncommutative term:
        Hermitian*Hermitian         -> !Antihermitian
        Hermitian*Antihermitian     -> Antihermitian
        Antihermitian*Antihermitian -> !Antihermitian
        

## AskAntiHermitianHandler.Pow {doc}

        Hermitian**Integer  -> !Antihermitian
        Antihermitian**Even -> !Antihermitian
        Antihermitian**Odd  -> Antihermitian
        

## AskAlgebraicHandler {doc}
Handler for Q.algebraic key. 
