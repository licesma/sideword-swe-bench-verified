---
style: plain
---

## <module> {doc}
Fourier Series

## fourier_cos_seq {doc}
Returns the cos sequence in a Fourier series

## fourier_sin_seq {doc}
Returns the sin sequence in a Fourier series

## FourierSeries {doc}
Represents Fourier sine/cosine series.

    Explanation
    ===========

    This class only represents a fourier series.
    No computation is performed.

    For how to compute Fourier series, see the :func:`fourier_series`
    docstring.

    See Also
    ========

    sympy.series.fourier.fourier_series
    

## FiniteFourierSeries {doc}
Represents Finite Fourier sine/cosine series.

    For how to compute Fourier series, see the :func:`fourier_series`
    docstring.

    Parameters
    ==========

    f : Expr
        Expression for finding fourier_series

    limits : ( x, start, stop)
        x is the independent variable for the expression f
        (start, stop) is the period of the fourier series

    exprs: (a0, an, bn) or Expr
        a0 is the constant term a0 of the fourier series
        an is a dictionary of coefficients of cos terms
         an[k] = coefficient of cos(pi*(k/L)*x)
        bn is a dictionary of coefficients of sin terms
         bn[k] = coefficient of sin(pi*(k/L)*x)

        or exprs can be an expression to be converted to fourier form

    Methods
    =======

    This class is an extension of FourierSeries class.
    Please refer to sympy.series.fourier.FourierSeries for
    further information.

    See Also
    ========

    sympy.series.fourier.FourierSeries
    sympy.series.fourier.fourier_series
    

## FiniteFourierSeries.__new__#if:not (isinstance(exprs, Tuple) and len(exprs) == 3) {trail}
exprs is not of form (a0, an, bn)

## FiniteFourierSeries.__new__#if:not (isinstance(exprs, Tuple) and len(exprs) == 3)/assign:c, e {lead}
Converts the expression to fourier form

## FiniteFourierSeries.__new__#if:not (isinstance(exprs, Tuple) and len(exprs) == 3)/for:p in exp_ls {lead}
separates the coefficients of sin and cos terms in dictionaries an, and bn
