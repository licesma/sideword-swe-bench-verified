---
style: plain
---

## checkodesol#if:sol.has(Order) {lead}
Handle series solutions here

## checkodesol#while:s/if:testnum == 0/assign:ode_diff {lead}
First pass, try substituting a solved solution directly into the
ODE. This has the highest chance of succeeding.

## checkodesol#while:s/if:testnum == 0/if:ss/assign:s {lead}
with the new numer_denom in power.py, if we do a simple
expansion then testnum == 0 verifies all solutions.

## checkodesol#while:s/if:testnum == 0/elif:testnum == 1/assign:s {lead}
Second pass. If we cannot substitute f, try seeing if the nth
derivative is equal, this will only work for odes that are exact,
by definition.

## checkodesol#while:s/if:testnum == 0/elif:testnum == 1/assign:testnum {lead}
s2 = simplify(
    diff(sol.lhs, x, order) - diff(sol.rhs, x, order) - \
    ode.lhs + ode.rhs)

## checkodesol#while:s/if:testnum == 0/elif:testnum == 2/if:sol.lhs == func and not sol.rhs.has(func) {lead}
Third pass. Try solving for df/dx and substituting that into the
ODE. Thanks to Chris Smith for suggesting this method.  Many of
the comments below are his, too.
The method:
- Take each of 1..n derivatives of the solution.
- Solve each nth derivative for d^(n)f/dx^(n)
  (the differential of that order)
- Back substitute into the ODE in decreasing order
  (i.e., n, n-1, ...)
- Check the result for zero equivalence

## checkodesol#while:s/if:testnum == 0/elif:testnum == 2/for:i in range(1, order + 1)/if:i == 1 {lead}
Differentiation is a linear operator, so there should always
be 1 solution. Nonetheless, we test just to make sure.
We only need to solve once.  After that, we automatically
have the solution to the differential in the order we want.

## checkodesol#while:s/if:testnum == 0/elif:testnum == 2/for:i in range(1, order + 1)/if:i == 1/else/assign:diffsols[i] {lead}
This is what the solution says df/dx should be.

## checkodesol#while:s/if:testnum == 0/elif:testnum == 2/if:testnum > 2 {lead}
Make sure the above didn't fail.

## checkodesol#while:s/if:testnum == 0/elif:testnum == 2/if:testnum > 2/else/assign:lhs, rhs {lead}
Substitute it into ODE to check for self consistency.

## checkodesol#while:s/if:testnum == 0/elif:testnum == 2/if:testnum > 2/else/for:i in range(order, -1, -1)/if:i == 0 and 0 not in diffsols/break {lead}
We can only substitute f(x) if the solution was
solved for f(x).

## checkodesol#while:s/if:testnum == 0/elif:testnum == 2/if:testnum > 2/else/assign:num~1 {lead}
No sense in overworking simplify -- just prove that the
numerator goes to zero

## checkodesol#while:s/if:testnum == 0/elif:testnum == 2/if:testnum > 2/else/assign:_func {lead}
since solutions are obtained using force=True we test
using the same level of assumptions
\# replace function with dummy so assumptions will work

## checkodesol#while:s/if:testnum == 0/elif:testnum == 2/if:testnum > 2/else/assign:num, reps {lead}
\# posify the expression

## checkodesol#if:not s/elif:s is True {trail}
The code above never was able to change s
