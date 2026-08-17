---
style: plain
---

## _integer_instance {lead~1}
TODO sin(a*x)*cos(b*x) -> sin((a+b)x) + sin((a-b)x) ?

## _integer_instance {lead~2}
creating, each time, Wild's and sin/cos/Mul is expensive. Also, our match &
subs are very slow when not cached, and if we create Wild each time, we
effectively block caching.

so we cache the pattern

## _integer_instance {lead~3}
need to use a function instead of lamda since hash of lambda changes on
each call to _pat_sincos

## trigintegrate#if:n.is_odd or m.is_odd/if:n_ and m_ {lead}
take smallest n or m -- to choose simplest substitution

## trigintegrate#if:n.is_odd or m.is_odd/if:n_ and m_/if:n < 0 and m > 0 {lead}
Make sure to choose the positive one
otherwise an incorrect integral can occur.

## trigintegrate#if:n.is_odd or m.is_odd/if:n_ and m_/if:n < 0 and m > 0/elif:n < 0 and m < 0 {lead}
Both are negative so choose the smallest n or m
in absolute value for simplest substitution.

## trigintegrate#if:n.is_odd or m.is_odd/if:n_ and m_/if:n < 0 and m > 0/else {lead}
Both n and m are odd and positive

## trigintegrate#if:n.is_odd or m.is_odd/if:n_ and m_/if:n < 0 and m > 0/else/assign:n_ {trail}
NB: careful here, one of the

## trigintegrate#if:n.is_odd or m.is_odd/if:n_ and m_/if:n < 0 and m > 0/else/assign:m_ {trail}
conditions *must* be true

## trigintegrate#if:n.is_odd or m.is_odd/if:n_ {lead}
 n      m       u=C        (n-1)/2    m
S(x) * C(x) dx  --> -(1-u^2)       * u  du

## trigintegrate#if:n.is_odd or m.is_odd/if:n_/elif:m_ {lead}
 n      m       u=S   n         (m-1)/2
S(x) * C(x) dx  -->  u  * (1-u^2)       du

## trigintegrate#if:n.is_odd or m.is_odd/assign:fi/arg:ff {trail}
XXX cyclic deps

## trigintegrate#assign:n_ {lead~1}
n & m are both even

              2k      2m                         2l       2l
we transform S (x) * C (x) into terms with only S (x) or C (x)

example:
 100     4       100        2    2    100          4         2
S (x) * C (x) = S (x) * (1-S (x))  = S (x) * (1 + S (x) - 2*S (x))

                 104       102     100
              = S (x) - 2*S (x) + S (x)
      2k
then S   is integrated with recursive formula

## trigintegrate#assign:n_ {lead~2}
take largest n or m -- to choose simplest substitution

## trigintegrate#if:n_/if:m > 0 {lead}
 2k         2 k             i             2i
C   = (1 - S )  = sum(i, (-) * B(k, i) * S  )

## trigintegrate#if:n_/if:m > 0/else/assign:res {lead}
m < 0 , |n| > |m|
 /
|
|    m       n
| cos (x) sin (x) dx =
|
|
/
                                     /
                                    |
  -1        m+1     n-1     n - 1   |     m+2     n-2
________ cos (x) sin (x) + _______  |  cos (x) sin (x) dx
                                    |
  m + 1                     m + 1   |
                                   /

## trigintegrate#if:n_/elif:m_/if:n > 0 {lead}
 2k         2 k            i             2i
S   = (1 - C ) = sum(i, (-) * B(k, i) * C  )

## trigintegrate#if:n_/elif:m_/if:n > 0/for:i in range(0, n//2 + 1) {lead}
     /                            /
    |                            |
    |    m       n               |    -m         n
    | cos (x)*sin (x) dx  or     | cos (x) * sin (x) dx
    |                            |
   /                            /

   |m| > |n| ; m, n >0 ; m, n belong to Z - {0}
      n                                         2
   sin (x) term is expanded here in terms of cos (x),
   and then integrated.


## trigintegrate#if:n_/elif:m_/if:n > 0/elif:n == 0/assign:res {lead}
  /
 |
 |  1
 | _ _ _
 |    m
 | cos (x)
/


## trigintegrate#if:n_/elif:m_/if:n > 0/else/assign:res {lead}
n < 0 , |m| > |n|
 /
|
|    m       n
| cos (x) sin (x) dx =
|
|
/
                                     /
                                    |
   1        m-1     n+1     m - 1   |     m-2     n+2
 _______ cos (x) sin (x) + _______  |  cos (x) sin (x) dx
                                    |
  n + 1                     n + 1   |
                                   /

## trigintegrate#if:n_/else/if:m == n/assign:res {lead}
\#Substitute sin(2x)/2 for sin(x)cos(x) and then Integrate.

## trigintegrate#if:n_/else/if:m == n/elif:m == -n/if:n < 0/assign:res {lead}
Same as the scheme described above.
the function argument to integrate in the end will
be 1 , this cannot be integrated by trigintegrate.
Hence use sympy.integrals.integrate.

## _sin_pow_integrate#if:n > 0/if:n == 1/return {lead}
Recursion break

## _sin_pow_integrate#if:n > 0/return {lead}
n > 0
 /                                                 /
|                                                 |
|    n           -1               n-1     n - 1   |     n-2
| sin (x) dx =  ______ cos (x) sin (x) + _______  |  sin (x) dx
|                                                 |
|                 n                         n     |
/                                                 /



## _sin_pow_integrate#if:n < 0/if:n == -1/return {lead}
\#Make sure this does not come back here again.
\#Recursion breaks here or at n==0.

## _sin_pow_integrate#if:n < 0/return {lead}
n < 0
 /                                                 /
|                                                 |
|    n            1               n+1     n + 2   |     n+2
| sin (x) dx = _______ cos (x) sin (x) + _______  |  sin (x) dx
|                                                 |
|               n + 1                     n + 1   |
/                                                 /


## _sin_pow_integrate#if:n < 0/else/return {lead}
n == 0
Recursion break.

## _cos_pow_integrate#if:n > 0/if:n == 1/return {lead}
Recursion break.

## _cos_pow_integrate#if:n > 0/return {lead}
n > 0
 /                                                 /
|                                                 |
|    n            1               n-1     n - 1   |     n-2
| sin (x) dx =  ______ sin (x) cos (x) + _______  |  cos (x) dx
|                                                 |
|                 n                         n     |
/                                                 /


## _cos_pow_integrate#if:n < 0/if:n == -1/return {lead}
\#Recursion break

## _cos_pow_integrate#if:n < 0/return {lead}
n < 0
 /                                                 /
|                                                 |
|    n            -1              n+1     n + 2   |     n+2
| cos (x) dx = _______ sin (x) cos (x) + _______  |  cos (x) dx
|                                                 |
|               n + 1                     n + 1   |
/                                                 /


## _cos_pow_integrate#if:n < 0/else/return {lead}
n == 0
Recursion Break.
