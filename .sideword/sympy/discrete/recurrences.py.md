---
style: plain
---

## <module> {doc}

Recurrences


## linrec#if:len(b) > k/else/assign:b {trail}
remaining initial values default to zero

## linrec_coeffs {doc}

    Compute the coefficients of n'th term in linear recursion
    sequence defined by c.

    `x^k = c_0 x^{k-1} + c_1 x^{k-2} + \cdots + c_{k-1}`.

    It computes the coefficients by using binary exponentiation.
    This function is used by `linrec` and `_eval_pow_by_cayley`.

    Parameters
    ==========

    c = coefficients of the divisor polynomial
    n = exponent of x, so dividend is x^n

    

## linrec_coeffs._square_and_reduce#param:u {post}
squares `(u_0 + u_1 x + u_2 x^2 + \cdots + u_{k-1} x^k)` (and
multiplies by `x` if offset is 1) and reduces the above result of
length upto `2k` to `k` using the characteristic equation of the
recurrence given by, `x^k = c_0 x^{k-1} + c_1 x^{k-2} + \cdots + c_{k-1}`

## linrec_coeffs._final_coeffs#param:n {post}
computes the final coefficient list - `cf` corresponding to the
point at which recurrence is to be evalauted - `n`, such that,
`y(n) = cf_0 y(k-1) + cf_1 y(k-2) + \cdots + cf_{k-1} y(0)`
