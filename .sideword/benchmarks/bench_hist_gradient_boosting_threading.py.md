---
style: plain
---

## <module>#if:args.problem == "classification"/if:loss == "default"/assign:loss {lead}
loss='auto' does not work with get_equivalent_estimator()

## <module>#if:args.problem == "classification"/else/if:loss == "default" {lead}
regression
