---
style: plain
---

## Ynm.eval#if:m.could_extract_minus_sign() {lead}
Handle negative index m and arguments theta, phi

## Ynm.eval#if:phi.could_extract_minus_sign() {post}
TODO Add more simplififcation here

## Ynm._eval_expand_func#return {lead}
We can do this because of the range of theta

## Ynm.fdiff#if:argindex == 1/raise:ArgumentIndexError {lead}
Diff wrt n

## Ynm.fdiff#if:argindex == 1/elif:argindex == 2/raise:ArgumentIndexError {lead}
Diff wrt m

## Ynm.fdiff#if:argindex == 1/elif:argindex == 3/assign:n, m, theta, phi {lead}
Diff wrt theta

## Ynm.fdiff#if:argindex == 1/elif:argindex == 4/assign:n, m, theta, phi {lead}
Diff wrt phi

## Ynm._eval_rewrite_as_polynomial#return {lead}
TODO: Make sure n \in N
TODO: Assert |m| <= n ortherwise we should return 0

## Ynm._eval_rewrite_as_cos#import:sympy.simplify {lead}
This method can be expensive due to extensive use of simplification!

## Ynm._eval_rewrite_as_cos#assign:term~1 {lead}
TODO: Make sure n \in N
TODO: Assert |m| <= n ortherwise we should return 0

## Ynm._eval_rewrite_as_cos#assign:term~2 {lead}
We can do this because of the range of theta

## Ynm._eval_conjugate#assign:n, m, theta, phi {lead}
TODO: Make sure theta \in R and phi \in R

## Ynm.as_real_imag#assign:n, m, theta, phi {lead}
TODO: Handle deep and hints

## Ynm._eval_evalf#import:mpmath {lead}
Note: works without this function by just calling
      mpmath for Legendre polynomials. But using
      the dedicated function directly is cleaner.

## Ynm_c {doc}
Conjugate spherical harmonics defined as

    .. math::
        \overline{Y_n^m(\theta, \varphi)} := (-1)^m Y_n^{-m}(\theta, \varphi)

    See Also
    ========

    Ynm, Znm

    References
    ==========

    .. [1] https://en.wikipedia.org/wiki/Spherical_harmonics
    .. [2] http://mathworld.wolfram.com/SphericalHarmonic.html
    .. [3] http://functions.wolfram.com/Polynomials/SphericalHarmonicY/
    

## Znm {doc}

    Real spherical harmonics defined as

    .. math::

        Z_n^m(\theta, \varphi) :=
        \begin{cases}
          \frac{Y_n^m(\theta, \varphi) + \overline{Y_n^m(\theta, \varphi)}}{\sqrt{2}} &\quad m > 0 \\
          Y_n^m(\theta, \varphi) &\quad m = 0 \\
          \frac{Y_n^m(\theta, \varphi) - \overline{Y_n^m(\theta, \varphi)}}{i \sqrt{2}} &\quad m < 0 \\
        \end{cases}

    which gives in simplified form

    .. math::

        Z_n^m(\theta, \varphi) =
        \begin{cases}
          \frac{Y_n^m(\theta, \varphi) + (-1)^m Y_n^{-m}(\theta, \varphi)}{\sqrt{2}} &\quad m > 0 \\
          Y_n^m(\theta, \varphi) &\quad m = 0 \\
          \frac{Y_n^m(\theta, \varphi) - (-1)^m Y_n^{-m}(\theta, \varphi)}{i \sqrt{2}} &\quad m < 0 \\
        \end{cases}

    See Also
    ========

    Ynm, Ynm_c

    References
    ==========

    .. [1] https://en.wikipedia.org/wiki/Spherical_harmonics
    .. [2] http://mathworld.wolfram.com/SphericalHarmonic.html
    .. [3] http://functions.wolfram.com/Polynomials/SphericalHarmonicY/
    
