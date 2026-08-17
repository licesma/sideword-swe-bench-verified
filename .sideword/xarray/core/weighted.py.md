---
style: numpy
---

## Weighted {doc}
An object that implements weighted operations.

    You should create a Weighted object by using the ``DataArray.weighted`` or
    ``Dataset.weighted`` methods.

    See Also
    --------
    Dataset.weighted
    DataArray.weighted
    

## Weighted.__init__~3 {doc}

        Create a Weighted object

        Parameters
        ----------
        obj : DataArray or Dataset
            Object over which the weighted reduction operation is applied.
        weights : DataArray
            An array of weights associated with the values in the obj.
            Each value in the obj contributes to the reduction operation
            according to its associated weight.

        Notes
        -----
        ``weights`` must be a ``DataArray`` and cannot contain missing values.
        Missing values can be replaced by ``weights.fillna(0)``.
        

## Weighted._reduce {doc}
reduce using dot; equivalent to (da * weights).sum(dim, skipna)

            for internal use only
        

## Weighted._reduce#if:dim is None {lead}
need to infer dims as we use `dot`

## Weighted._reduce#if:skipna or (skipna is None and da.dtype.kind in "cfO") {lead}
need to mask invalid values in da, as `dot` does not implement skipna

## Weighted._reduce#return {lead}
`dot` does not broadcast arrays, so this avoids creating a large
DataArray (if `weights` has additional dimensions)
maybe add fasttrack (`(da * weights).sum(dims=dim, skipna=skipna)`)

## Weighted._sum_of_weights {doc}
 Calculate the sum of weights, accounting for missing values 

## Weighted._sum_of_weights#assign:mask {lead}
we need to mask data values that are nan; else the weights are wrong

## Weighted._sum_of_weights#if:self.weights.dtype == bool {lead}
bool -> int, because ``xr.dot([True, True], [True, True])`` -> True
(and not 2); GH4074

## Weighted._sum_of_weights#assign:valid_weights {lead}
0-weights are not valid

## Weighted._weighted_sum {doc}
Reduce a DataArray by a by a weighted ``sum`` along some dimension(s).

## Weighted._weighted_mean {doc}
Reduce a DataArray by a weighted ``mean`` along some dimension(s).

## Weighted.__repr__ {doc}
provide a nice str repr of our Weighted object
