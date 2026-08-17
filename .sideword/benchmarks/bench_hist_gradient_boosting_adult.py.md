---
style: plain
---

## data#arg:data_id {trail}
adult dataset

## cat_columns {lead}
Ordinal encode the categories to use the native support available in HGBDT

## <module>#if:args.lightgbm/call:est.set_params/arg:max_cat_to_onehot {trail}
dont use OHE
