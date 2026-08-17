---
style: plain
---

## <module> {doc}
Generate module and stub file for arithmetic operators of various xarray classes.

For internal xarray development use only.

Usage:
    python xarray/util/generate_aggregations.py
    pytest --doctest-modules xarray/core/_aggregations.py --accept || true
    pytest --doctest-modules xarray/core/_aggregations.py

This requires [pytest-accept](https://github.com/max-sixty/pytest-accept).
The second run of pytest is deliberate, since the first will return an error
while replacing the doctests.



## GroupByAggregationGenerator.generate_code#assign:method_is_not_flox_supported {lead}
numpy_groupies & flox do not support median
https://github.com/ml31415/numpy-groupies/issues/43

## AGGREGATION_METHODS#item:Method("count") {lead}
Reductions:

## AGGREGATION_METHODS#item:Method("cumsum", extra_kwargs=(skipna,), numeric_only=True) {lead}
Cumulatives:

## <module>#if:__name__ == "__main__"/with:open(filepath, mode="w", encoding="utf-8") {lead}
filepath = p.parent / "core" / "_aggregations.py"  # Run from script location
