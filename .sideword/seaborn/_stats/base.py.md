---
style: plain
---

## <module> {doc}
Base module for statistical transformations.

## Stat {doc}
Base class for objects that apply statistical transformations.

## Stat.group_by_orient {lead~1}
The class supports a partial-function application pattern. The object is
initialized with desired parameters and the result is a callable that
accepts and returns dataframes.

## Stat.group_by_orient {lead~2}
The statistical transformation logic should not add any state to the instance
beyond what is defined with the initialization parameters.

## Stat.group_by_orient {lead~3}
Subclasses can declare whether the orient dimension should be used in grouping
TODO consider whether this should be a parameter. Motivating example:
use the same KDE class violin plots and univariate density estimation.
In the former case, we would expect separate densities for each unique
value on the orient axis, but we would not in the latter case.

## Stat._check_param_one_of {doc}
Raise when parameter value is not one of a specified set.

## Stat.__call__ {doc}
Apply statistical transform to data subgroups and return combined result.
