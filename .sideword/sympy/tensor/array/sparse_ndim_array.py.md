---
style: plain
---

## SparseNDimArray.__getitem__#if:isinstance(index, tuple) and any([isinstance(i, slice) for i in index]) {lead}
`index` is a tuple with one or more slices:

## SparseNDimArray.__getitem__#if:isinstance(index, tuple) and any([isinstance(i, slice) for i in index])/else/if:isinstance(index, slice) {lead}
`index` is a single slice:

## SparseNDimArray.__getitem__#if:isinstance(index, tuple) and any([isinstance(i, slice) for i in index])/else/if:isinstance(index, slice)/else {lead}
`index` is a number or a tuple without any slice:

## SparseNDimArray.zeros {doc}

        Return a sparse N-dim array of zeros.
        

## ImmutableSparseNDimArray.__new__#if:isinstance(flat_list, (dict, Dict)) {lead}
Sparse array:

## MutableSparseNDimArray.__new__#if:isinstance(flat_list, (dict, Dict)) {lead}
Sparse array:
