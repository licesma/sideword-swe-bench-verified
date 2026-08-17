---
style: plain
---

## ExpBase {lead}
NOTE IMPORTANT
The series expansion code in this file is an important part of the gruntz
algorithm for determining limits. _eval_nseries has to return a generalized
power series with coefficients in C(log(x), log).
In more detail, the result of _eval_nseries(self, x, n) must be
  c_0*x**e_0 + ... (finitely many terms)
where e_i are numbers (not necessarily integers) and c_i involve only
numbers, the function log, and log(x). [This also means it must not contain
log(x(1+p)), this *has* to be expanded to log(x)+log(1+p) if x.is_positive and
p.is_positive.]

## ExpBase.inverse {doc}

        Returns the inverse function of ``exp(x)``.
        

## ExpBase.as_numer_denom#assign:exp {lead}
this should be the same as Pow.as_numer_denom wrt
exponent handling

## ExpBase.exp {doc}

        Returns the exponent of the function.
        

## ExpBase.as_base_exp {doc}

        Returns the 2-tuple (base, exponent).
        

## ExpBase._eval_power {doc}
exp(arg)**e -> exp(arg*e) if assumptions allow it.
        

## exp_polar.is_comparable {trail}
cannot be evalf'd

## exp_polar._eval_Abs {trail}
Abs is never a polar number

## exp_polar._eval_evalf {doc}
 Careful! any evalf of polar numbers is flaky 

## exp_polar._eval_evalf#if:bad/return {trail}
cannot evalf for this argument

## exp_polar._eval_evalf#if:i > 0 and im(res) < 0/return {lead}
i ~ pi, but exp(I*i) evaluated to argument slightly bigger than pi

## exp_polar.as_base_exp#if:self.args[0] == 0 {lead}
XXX exp_polar(0) is special!

## exp {doc}

    The exponential function, :math:`e^x`.

    See Also
    ========

    log
    

## exp.fdiff {doc}

        Returns the first derivative of this function.
        

## exp.eval#if:arg.is_Number/elif:arg.is_Mul/assign:coeff, terms {lead~1}
Warning: code in risch.py will be very sensitive to changes
in this (see DifferentialExtension).

## exp.eval#if:arg.is_Number/elif:arg.is_Mul/assign:coeff, terms {lead~2}
look for a single log factor

## exp.eval#if:arg.is_Number/elif:arg.is_Mul/if:coeff in [S.NegativeInfinity, S.Infinity] {lead}
but it can't be multiplied by oo

## exp.base {doc}

        Returns the base of the exponential function.
        

## exp.taylor_term {doc}

        Calculates the next term in the Taylor series expansion.
        

## exp._eval_subs#if:old.is_Pow {lead}
keep processing of power-like args centralized in Pow

## exp._eval_subs#if:old.is_Pow {trail}
handle (exp(3*log(x))).subs(x**2, z) -> z**(3/2)

## exp._eval_nseries#import:sympy {lead}
NOTE Please see the comment at the beginning of this file, labelled
     IMPORTANT.

## log {doc}

    The natural logarithm function `\ln(x)` or `\log(x)`.
    Logarithms are taken with the natural base, `e`. To get
    a logarithm of a different base ``b``, use ``log(x, b)``,
    which is essentially short-hand for ``log(x)/log(b)``.

    See Also
    ========

    exp
    

## log.fdiff {doc}

        Returns the first derivative of the function.
        

## log.inverse {doc}

        Returns `e^x`, the inverse function of `\log(x)`.
        

## log.eval#if:base is not None/try/assign:n {lead}
handle extraction of powers of the base now
or else expand_log in Mul would have to handle this

## log.eval#if:not arg.is_Add {lead}
don't autoexpand Pow or Mul (see the issue 3351):

## log.as_base_exp {doc}

        Returns this function in the form (base, exponent).
        

## log.taylor_term {trail}
of log(1+x)

## log.taylor_term {doc}

        Returns the next term in the Taylor series expansion of `\log(1+x)`.
        

## log._eval_expand_log#if:arg.is_Integer/assign:p {lead}
remove perfect powers

## log.as_real_imag#if:hints.get('log', False) {trail}
Expand the log

## log._eval_nseries#import:sympy {lead}
NOTE Please see the comment at the beginning of this file, labelled
     IMPORTANT.

## log._eval_nseries#if:r is not None/if:l != 0 and not l.has(x) and not k.has(x)/assign:r {trail}
XXX true regardless of assumptions?

## log._eval_nseries#assign:s {lead}
TODO new and probably slow

## LambertW.fdiff {doc}

        Return the first derivative of this function.
        
