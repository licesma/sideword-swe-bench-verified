---
style: numpy
---

## <module> {doc}
Simplified split-apply-combine paradigm on dataframes for internal use.

## GroupBy {doc}

    Interface for Pandas GroupBy operations allowing specified group order.

    Writing our own class to do this has a few advantages:
    - It constrains the interface between Plot and Stat/Move objects
    - It allows control over the row order of the GroupBy result, which is
      important when using in the context of some Move operations (dodge, stack, ...)
    - It simplifies some complexities regarding the return type and Index contents
      one encounters with Pandas, especially for DataFrame -> DataFrame applies
    - It increases future flexibility regarding alternate DataFrame libraries

    

## GroupBy.__init__ {doc}

        Initialize the GroupBy from grouping variables and optional level orders.

        Parameters
        ----------
        order
            List of variable names or dict mapping names to desired level orders.
            Level order values can be None to use default ordering rules. The
            variables can include names that are not expected to appear in the
            data; these will be dropped before the groups are defined.

        

## GroupBy._get_groups {doc}
Return index with Cartesian product of ordered grouping variable levels.

## GroupBy._reorder_columns {doc}
Reorder result columns to match original order with new columns appended.

## GroupBy.agg {doc}

        Reduce each group to a single row in the output.

        The output will have a row for each unique combination of the grouping
        variable levels with null values for the aggregated variable(s) where
        those combinations do not appear in the dataset.

        

## GroupBy.agg#if:not grouper/raise:ValueError {lead}
We will need to see whether there are valid usecases that end up here

## GroupBy.apply {doc}
Apply a DataFrame -> DataFrame mapping to each group.

## GroupBy.apply#for:key in groups/if:key in parts/if:isinstance(grouper, list)/assign:group_ids {lead}
Implies that we had a MultiIndex so key is iterable
