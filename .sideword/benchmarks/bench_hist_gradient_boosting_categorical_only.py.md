---
style: plain
---

## predict#if:args.no_predict {lead}
We don't report accuracy or ROC because the dataset doesn't really make
sense: we treat ordered features as un-ordered categories.

## <module>#if:args.lightgbm/call:est.set_params/arg:max_cat_to_onehot {trail}
dont use OHE
