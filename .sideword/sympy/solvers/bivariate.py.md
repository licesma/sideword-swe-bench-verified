---
style: plain
---

## _lambert {doc}

    Given an expression assumed to be in the form
        ``F(X, a..f) = a*log(b*X + c) + d*X + f = 0``
    where X = g(x) and x = g^-1(X), return the Lambert solution if possible:
        ``x = g^-1(-c/b + (a/d)*W(d/(a*b)*exp(c*d/a/b)*exp(-f/a)))``.
    

## _lambert#if:not mainlog/return {trail}
violated assumptions

## _lambert#if:isinstance(-other, log)/if:not isinstance(mainlog, log)/return {trail}
violated assumptions

## _lambert#if:not x in other.free_symbols/return {trail}
violated assumptions

## _lambert#if:a is None or x in a.free_symbols/return {trail}
violated assumptions

## _lambert#if:X1 != X2/return {trail}
violated assumptions

## _lambert#for:k in [-1, 0] {lead}
check only real solutions:

## _lambert#for:k in [-1, 0]/if:k and not l.is_real {lead}
if W's arg is between -1/e and 0 there is
a -1 branch real solution, too.

## _solve_lambert {doc}
Return solution to ``f`` if it is a Lambert-type expression
    else raise NotImplementedError.

    The equality, ``f(x, a..f) = a*log(b*X + c) + d*X - f = 0`` has the
    solution,  `X = -c/b + (a/d)*W(d/(a*b)*exp(c*d/a/b)*exp(f/a))`. There
    are a variety of forms for `f(X, a..f)` as enumerated below:

    1a1)
      if B**B = R for R not [0, 1] then
      log(B) + log(log(B)) = log(log(R))
      X = log(B), a = 1, b = 1, c = 0, d = 1, f = log(log(R))
    1a2)
      if B*(b*log(B) + c)**a = R then
      log(B) + a*log(b*log(B) + c) = log(R)
      X = log(B); d=1, f=log(R)
    1b)
      if a*log(b*B + c) + d*B = R then
      X = B, f = R
    2a)
      if (b*B + c)*exp(d*B + g) = R then
      log(b*B + c) + d*B + g = log(R)
      a = 1, f = log(R) - g, X = B
    2b)
      if -b*B + g*exp(d*B + h) = c then
      log(g) + d*B + h - log(b*B + c) = 0
      a = -1, f = -h - log(g), X = B
    3)
      if d*p**(a*B + g) - b*B = c then
      log(d) + (a*B + g)*log(p) - log(c + b*B) = 0
      a = -1, d = a*log(p), f = -log(d) - g*log(p)
    

## _solve_lambert#assign:r {lead}
make sure we have inverted as completely as possible

## _solve_lambert#assign:soln {lead}
For the first ones:
1a1) B**B = R != 0 (when 0, there is only a solution if the base is 0,
                    but if it is, the exp is 0 and 0**0=1
                    comes back as B*log(B) = log(R)
1a2) B*(a + b*log(B))**p = R or with monomial expanded or with whole
                             thing expanded comes back unchanged
    log(B) + p*log(a + b*log(B)) = log(R)
    lhs is Mul:
        expand log of both sides to give:
        log(B) + log(log(B)) = log(log(R))
1b) d*log(a*B + b) + c*B = R
    lhs is Add:
        isolate c*B and expand log of both sides:
        log(c) + log(B) = log(R - d*log(a*B + b))

## _solve_lambert#if:not soln~1/if:mainlog/if:lhs.is_Mul and rhs != 0/elif:lhs.is_Add/if:other and not other.is_Add and [ tmp for tmp in other.atoms(Pow) if symbol in tmp.free_symbols]/else/assign:soln {lead}
it's ready to go

## _solve_lambert#if:not soln~2 {lead}
For the next two,
    collect on main exp
    2a) (b*B + c)*exp(d*B + g) = R
        lhs is mul:
            log to give
            log(b*B + c) + d*B = log(R) - g
    2b) -b*B + g*exp(d*B + h) = R
        lhs is add:
            add b*B
            log and rearrange
            log(R + b*B) - d*B = log(g) + h

## _solve_lambert#if:not soln~2/if:mainexp/if:lhs.is_Mul and rhs != 0/elif:lhs.is_Add/assign:other {lead}
move all but mainexp-containing term to rhs

## _solve_lambert#if:not soln~3 {lead}
3) d*p**(a*B + b) + c*B = R
    collect on main pow
    log(R - c*B) - a*B*log(p) = log(d) + b*log(p)

## _solve_lambert#if:not soln~3/if:mainpow and symbol in mainpow.exp.free_symbols/if:lhs.is_Mul and rhs != 0/elif:lhs.is_Add/assign:other {lead}
move all but mainpow-containing term to rhs

## bivariate_type#assign:args {lead}
f(x*y)

## bivariate_type#assign:new~2 {lead}
f(a*x + b*y)

## bivariate_type#assign:new~3 {lead}
f(a*x*y + b*y)
