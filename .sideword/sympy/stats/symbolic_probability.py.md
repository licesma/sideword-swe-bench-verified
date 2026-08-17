---
style: plain
---

## Probability.doit#if:given_condition is not None {trail}
If there is a condition

## Probability.doit#if:given_condition is not None/return {lead}
Recompute on new conditional expr

## Probability.doit#if:pspace(condition) == PSpace() {lead}
Otherwise pass work off to the ProbabilitySpace

## Expectation.doit#if:not is_random(expr) or isinstance(expr, Expectation) {trail}
expr isn't random?

## Expectation.doit#if:numsamples {trail}
Computing by monte carlo sampling?

## Expectation.doit#if:condition is not None {lead}
Create new expr and recompute E

## Expectation.doit#if:condition is not None {trail}
If there is a condition

## Expectation.doit#if:expr.is_Add {lead}
A few known statements for efficiency

## Expectation.doit#if:expr.is_Add {trail}
We know that E is Linear

## Expectation.doit#assign:result {lead}
Otherwise case is simple, pass work off to the ProbabilitySpace

## Expectation._eval_rewrite_as_Sum {trail}
For discrete this will be Sum

## Variance.expand#return {lead}
this expression contains a RandomSymbol somehow:

## Covariance._expand_single_argument#if:isinstance(expr, RandomSymbol) {lead}
return (coefficient, random_symbol) pairs:
