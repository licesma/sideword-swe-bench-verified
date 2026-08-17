---
style: plain
---

## allargs {lead~1}
APIs here may be subject to change

## allargs {lead~2}
\## Helper functions ###

## ClassFactRegistry {lead}
\## Fact registry ###

## x {lead}
\## Class fact registration ###

## _~1#decorator:class_fact_registry.multiregister {lead}
\# Abs ##

## _~2#decorator:class_fact_registry.multiregister {lead}
\## Add ##

## _~4#decorator:class_fact_registry.multiregister {lead}
\## Mul ###

## _~5#assign:allargs_prime {lead}
Implicitly assumes Mul has more than one arg
Would be allargs(x, Q.prime(x) | Q.composite(x)) except 1 is composite
More advanced prime assumptions will require inequalities, as 1 provides
a corner case.

## _~6#assign:allargs_imag_or_real {lead}
General Case: Odd number of imaginary args implies mul is imaginary(To be implemented)

## _~8#assign:allargs_integer {lead}
Including the integer qualification means we don't need to add any facts
for odd, since the assumptions already know that every integer is
exactly one of even or odd.

## _~9#decorator:class_fact_registry.register {lead}
\## MatMul ###

## _~10#decorator:class_fact_registry.multiregister {lead}
\## Pow ###

## _old_assump_getters {lead}
\## Numbers ###
