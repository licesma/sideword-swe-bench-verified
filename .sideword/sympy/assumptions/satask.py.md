---
style: plain
---

## check_satisfiability#if:not can_be_true and not can_be_false/raise:ValueError {lead}
TODO: Run additional checks to see which combination of the
assumptions, global_assumptions, and relevant_facts are
inconsistent.

## get_relevant_facts#if:not exprs/assign:lkeys~1 {lead}
XXX: We need this since True/False are not Basic

## get_all_relevant_facts#assign:i {lead}
The relevant facts might introduce new keys, e.g., Q.zero(x*y) will
introduce the keys Q.zero(x) and Q.zero(y), so we need to run it until
we stop getting new things. Hopefully this strategy won't lead to an
infinite loop in the future.
