---
style: plain
---

## refine#if:not expr.is_Atom/assign:expr {lead}
TODO: this will probably not work with Integral or Polynomial

## refine_abs#if:ask(Q.real(arg), assumptions) and fuzzy_not(ask(Q.negative(arg), assumptions))/return {lead}
if it's nonnegative

## refine_abs#if:isinstance(arg, Mul) {lead}
arg is Mul

## refine_Pow#if:ask(Q.real(expr.base), assumptions)/if:expr.base is S.NegativeOne/if:expr.exp.is_Add/assign:coeff, terms {lead}
For powers of (-1) we can remove
 - even terms
 - pairs of odd terms
 - a single odd term + 1
 - A numerical constant N can be replaced with mod(N,2)

## refine_Pow#if:ask(Q.real(expr.base), assumptions)/if:expr.base is S.NegativeOne/if:expr.exp.is_Add/assign:e2 {lead}
Handle (-1)**((-1)**n/2 + m/2)

## _refine_reim#assign:expanded {lead}
Helper function for refine_re & refine_im

## _refine_reim#return {lead}
Best to leave the expression as is
