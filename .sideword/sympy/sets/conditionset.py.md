---
style: plain
---

## ConditionSet.__new__#for:i in flat {lead}
no simple answers, so now check syms

## ConditionSet.__new__#if:isinstance(condition, Contains) and (sym == condition.args[0]) {lead}
flatten ConditionSet(Contains(ConditionSet())) expressions

## ConditionSet._contains#assign:base_cond {lead}
try doing base_cond first and return
False immediately if it is False

## ConditionSet._contains#assign:lamda {lead}
Substitute other into condition. This could raise e.g. for
ConditionSet(x, 1/x >= 0, Reals).contains(0)

## ConditionSet._eval_subs#assign:newbase {lead}
prioritize changing a symbol in the base

## ConditionSet._eval_subs#if:insym/pass {trail}
no change of bound symbols via subs

## ConditionSet._eval_subs#if:insym/else/pass {trail}
let error about the symbol raise from __new__
