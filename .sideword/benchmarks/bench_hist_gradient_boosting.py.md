---
style: plain
---

## <module>#import:sklearn.experimental {lead}
To use this experimental feature, we need to explicitly ask for it:

## one_run#if:args.problem == 'classification'/if:loss == 'default'/assign:loss {lead}
loss='auto' does not work with get_equivalent_estimator()

## one_run#if:args.problem == 'classification'/else/if:loss == 'default' {lead}
regression
