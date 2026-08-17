---
style: numpy
---

## <module> {doc}
Abstract tensor product.

## _combined_printing {lead}
-----------------------------------------------------------------------------
Tensor product
-----------------------------------------------------------------------------

## combined_tensor_printing {doc}
Set flag controlling whether tensor products of states should be
    printed as a combined bra/ket or as an explicit tensor product of different
    bra/kets. This is a global setting for all TensorProduct class instances.

    Parameters
    ----------
    combine : bool
        When true, tensor product states are combined into one ket/bra, and
        when false explicit tensor product notation is used between each
        ket/bra.
    

## TensorProduct.flatten#assign:c_part {lead}
TODO: disallow nested TensorProducts.

## TensorProduct._latex#for:i in range(length)/assign:s {lead}
The extra {} brackets are needed to get matplotlib's latex
rendered to render this properly.

## TensorProduct._eval_expand_tensorproduct {doc}
Distribute TensorProducts across addition.

## tensor_product_simp_Mul#if:not isinstance(e, Mul) {lead}
TODO: This won't work with Muls that have other composites of
TensorProducts, like an Add, Pow, Commutator, etc.
TODO: This only works for the equivalent of single Qbit gates.

## tensor_product_simp_Mul#if:n_nc == 0 or n_nc == 1/elif:e.has(TensorProduct)/for:next in nc_part[1:]/if:isinstance(next, TensorProduct) {lead}
TODO: check the hilbert spaces of next and current here.

## tensor_product_simp_Mul#if:n_nc == 0 or n_nc == 1/elif:e.has(TensorProduct)/for:next in nc_part[1:]/if:isinstance(next, TensorProduct)/else/for:i in range(len(new_args)) {lead}
this won't quite work as we don't want next in the
TensorProduct
