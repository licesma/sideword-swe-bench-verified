---
style: sphinx
---

## <module> {doc}

This module defines tensors with abstract index notation.

The abstract index notation has been first formalized by Penrose.

Tensor indices are formal objects, with a tensor type; there is no
notion of index range, it is only possible to assign the dimension,
used to trace the Kronecker delta; the dimension can be a Symbol.

The Einstein summation convention is used.
The covariant indices are indicated with a minus sign in front of the index.

For instance the tensor ``t = p(a)*A(b,c)*q(-c)`` has the index ``c``
contracted.

A tensor expression ``t`` can be called; called with its
indices in sorted order it is equal to itself:
in the above example ``t(a, b) == t``;
one can call ``t`` with different indices; ``t(c, d) == p(c)*A(d,a)*q(-a)``.

The contracted indices are dummy indices, internally they have no name,
the indices being represented by a graph-like structure.

Tensors are put in canonical form using ``canon_bp``, which uses
the Butler-Portugal algorithm for canonicalization using the monoterm
symmetries of the tensors.

If there is a (anti)symmetric metric, the indices can be raised and
lowered when the tensor is put in canonical form.


## _IndexStructure {doc}

    This class handles the indices (free and dummy ones). It contains the
    algorithms to manage the dummy indices replacements and contractions of
    free indices under multiplications of tensor expressions, as well as stuff
    related to canonicalization sorting, getting the permutation of the
    expression and so on. It also includes tools to get the ``TensorIndex``
    objects corresponding to the given index structure.
    

## _IndexStructure._free_dum_from_indices#assign:free~1 {lead}
find the positions of the free indices and of the dummy indices

## _IndexStructure._free_dum_from_indices#for:i, index in enumerate(indices)/if:(name, typ) in index_dict/assign:is_contr, pos {lead}
found a pair of dummy indices

## _IndexStructure._free_dum_from_indices#for:i, index in enumerate(indices)/if:(name, typ) in index_dict/if:is_contr {lead}
check consistency and update free

## _IndexStructure.get_indices {doc}

        Get a list of indices, creating new tensor indices to complete dummy indices.
        

## _IndexStructure._get_generator_for_dummy_indices#for:indx, ipos in free {lead}
if the free indices have names with dummy_name, start with an
index higher than those for the dummy indices
to avoid name collisions

## _IndexStructure.get_free_indices {doc}

        Get a list of free indices.
        

## _IndexStructure.get_free_indices#assign:free {lead}
get sorted indices according to their position:

## _IndexStructure.perm2tensor {doc}

        Returns a ``_IndexStructure`` instance corresponding to the permutation ``g``.

        Explanation
        ===========

        ``g``  permutation corresponding to the tensor in the representation
        used in canonicalization

        ``is_canon_bp``   if True, then ``g`` is the permutation
        corresponding to the canonical form of the tensor
        

## _IndexStructure.indices_canon_args {doc}

        Returns ``(g, dummies, msym, v)``, the entries of ``canonicalize``

        See ``canonicalize`` in ``tensor_can.py`` in combinatorics module.
        

## _IndexStructure.indices_canon_args#import:sympy.combinatorics.permutations {lead}
to be called after sorted_components

## _IndexStructure.indices_canon_args.metric_symmetry_to_msym {lead}
Converts the symmetry of the metric into msym from .canonicalize()
method in the combinatorics module

## _IndexStructure.indices_canon_args#for:i, (indx, ipos) in enumerate(self._get_sorted_free_indices_for_canon()) {lead}
ordered indices: first the free indices, ordered by types
then the dummy indices, ordered by types and contravariant before
covariant
g[position in tensor] = position in ordered indices

## _TensorDataLazyEvaluator {doc}

    EXPERIMENTAL: do not rely on this class, it may change without deprecation
    warnings in future versions of SymPy.

    Explanation
    ===========

    This object contains the logic to associate components data to a tensor
    expression. Components data are set via the ``.data`` property of tensor
    expressions, is stored inside this class as a mapping between the tensor
    expression and the ``ndarray``.

    Computations are executed lazily: whereas the tensor expressions can have
    contractions, tensor products, and additions, components data are not
    computed until they are accessed by reading the ``.data`` property
    associated to the tensor expression.
    

## _TensorDataLazyEvaluator._get {doc}

        Retrieve ``data`` associated with ``key``.

        Explanation
        ===========

        This algorithm looks into ``self._substitutions_dict`` for all
        ``TensorHead`` in the ``TensExpr`` (or just ``TensorHead`` if key is a
        TensorHead instance). It reconstructs the components data that the
        tensor expression should have by performing on components data the
        operations that correspond to the abstract tensor operations applied.

        Metric tensor is handled in a different manner: it is pre-computed in
        ``self._substitutions_dict_tensmul``.
        

## _TensorDataLazyEvaluator._get#if:isinstance(key, Tensor)/assign:signature {lead}
special case to handle metrics. Metric tensors cannot be
constructed through contraction by the metric, their
components show if they are a matrix or its inverse.

## _TensorDataLazyEvaluator._get#if:isinstance(key, TensMul)/if:len(tensmul_args) == 1 and len(tensmul_args[0].components) == 1/assign:signature {lead}
special case to handle metrics. Metric tensors cannot be
constructed through contraction by the metric, their
components show if they are a matrix or its inverse.

## _TensorDataLazyEvaluator._get#if:isinstance(key, TensMul)/assign:data_list {lead}
data_list = [self.data_from_tensor(i) for i in tensmul_args if isinstance(i, TensExpr)]

## _TensorDataLazyEvaluator.data_tensorhead_from_tensmul {doc}

        This method is used when assigning components data to a ``TensMul``
        object, it converts components data to a fully contravariant ndarray,
        which is then stored according to the ``TensorHead`` key.
        

## _TensorDataLazyEvaluator.data_from_tensor {doc}

        This method corrects the components data to the right signature
        (covariant/contravariant) using the metric associated with each
        ``TensorIndexType``.
        

## _TensorDataLazyEvaluator._assign_data_to_tensor_expr#if:len(key.components) != 1 {lead}
here it is assumed that `key` is a `TensMul` instance.

## _TensorDataLazyEvaluator._check_permutations_on_data#for:gener in generators {lead}
Every generator is a permutation, check that by permuting the array
by that permutation, the array will be the same, except for a
possible sign change if the permutation admits it.

## _TensorDataLazyEvaluator._check_permutations_on_data#for:gener in generators/for:i in range(gener.order()-1) {lead}
the order of a permutation is the number of times to get the
identity by applying that permutation.

## _TensorDataLazyEvaluator._check_permutations_on_data#for:gener in generators/for:i in range(gener.order()-1)/if:any(Flatten(last_data - sign_change*data_swapped)) {lead}
if any value in the difference array is non-zero, raise an error:

## _TensorDataLazyEvaluator.__setitem__ {doc}

        Set the components data of a tensor object/expression.

        Explanation
        ===========

        Components data are transformed to the all-contravariant form and stored
        with the corresponding ``TensorHead`` object. If a ``TensorHead`` object
        cannot be uniquely identified, it will raise an error.
        

## _TensorDataLazyEvaluator.__setitem__#if:not isinstance(key, (TensorHead, TensorIndexType)) {lead}
TensorHead and TensorIndexType can be assigned data directly, while
TensMul must first convert data to a fully contravariant form, and
assign it to its corresponding TensorHead single component.

## _TensorDataLazyEvaluator.add_metric_data {doc}

        Assign data to the ``metric`` tensor. The metric tensor behaves in an
        anomalous way when raising and lowering indices.

        Explanation
        ===========

        A fully covariant metric is the inverse transpose of the fully
        contravariant metric (it is meant matrix inverse). If the metric is
        symmetric, the transpose is not necessary and mixed
        covariant/contravariant metrics are Kronecker deltas.
        

## _TensorDataLazyEvaluator.add_metric_data#assign:self._substitutions_dict_tensmul[metric, True, True] {lead}
hard assignment, data should not be added to `TensorHead` for metric:
the problem with `TensorHead` is that the metric is anomalous, i.e.
raising and lowering the index means considering the metric or its
inverse, this is not the case for other tensors.

## _TensorDataLazyEvaluator.add_metric_data#assign:self._substitutions_dict_tensmul[metric, False, False] {lead}
in symmetric spaces, the transpose is the same as the original matrix,
the full covariant metric tensor is the inverse transpose, so this
code will be able to handle non-symmetric metrics.

## _TensorDataLazyEvaluator.add_metric_data#assign:m {lead}
now mixed cases, these are identical to the unit matrix if the metric
is symmetric.

## _TensorDataLazyEvaluator._correct_signature_from_indices {doc}

        Utility function to correct the values inside the components data
        ndarray according to whether indices are covariant or contravariant.

        It uses the metric matrix to lower values of covariant indices.
        

## _TensorDataLazyEvaluator._correct_signature_from_indices#for:i, indx in enumerate(indices) {lead}
change the ndarray values according covariantness/contravariantness of the indices
use the metric

## _TensorManager {doc}

    Class to manage tensor properties.

    Notes
    =====

    Tensors belong to tensor commutation groups; each group has a label
    ``comm``; there are predefined labels:

    ``0``   tensors commuting with any other tensor

    ``1``   tensors anticommuting among themselves

    ``2``   tensors not commuting, apart with those with ``comm=0``

    Other groups can be defined using ``set_comm``; tensors in those
    groups commute with those with ``comm=0``; by default they
    do not commute with any other group.
    

## _TensorManager.comm_symbols2i {doc}

        Get the commutation group number corresponding to ``i``.

        ``i`` can be a symbol or a number or a string.

        If ``i`` is not already defined its commutation group number
        is set.
        

## _TensorManager.comm_i2symbol {doc}

        Returns the symbol corresponding to the commutation group number.
        

## _TensorManager.set_comms {doc}

        Set the commutation group numbers ``c`` for symbols ``i, j``.

        Parameters
        ==========

        args : sequence of ``(i, j, c)``
        

## _TensorManager.get_comm {doc}

        Return the commutation parameter for commutation group numbers ``i, j``

        see ``_TensorManager.set_comm``
        

## _TensorManager.clear {doc}

        Clear the TensorManager.
        

## TensorIndexType.__new__#if:'metric' in kwargs/if:metric is not None/if:metric in (True, False, 0, 1)/assign:metric_name {post}
metric_antisym = metric

## TensorIndexType.__new__#if:'metric' in kwargs/if:metric is not None/if:metric in (True, False, 0, 1)/else/assign:metric_name {post}
metric_antisym = metric.antisym

## TensorIndexType.data~1#decorator:property {lead}
Everything below this line is deprecated

## TensorIndexType.data~2#import:.array {lead}
This assignment is a bit controversial, should metric components be assigned
to the metric only or also to the TensorIndexType object? The advantage here
is the ability to assign a 1D array and transform it to a 2D diagonal array.

## TensorIndexType._components_data_full_destroy {doc}

        EXPERIMENTAL: do not rely on this API method.

        This destroys components data associated to the ``TensorIndexType``, if
        any, specifically:

        * metric tensor data
        * Kronecker tensor data
        

## TensorIndexType._components_data_full_destroy#call:delete_tensmul_data~1 {lead}
delete metric data:

## TensorIndexType._components_data_full_destroy#assign:delta {lead}
delete delta tensor data:

## TensorSymmetry.fully_symmetric {doc}

        Returns a fully symmetric (antisymmetric if ``rank``<0)
        TensorSymmetry object for ``abs(rank)`` indices.
        

## TensorSymmetry.direct_product {doc}

        Returns a TensorSymmetry object that is being a direct product of
        fully (anti-)symmetric index permutation groups.

        Notes
        =====

        Some examples for different values of ``(*args)``:
        ``(1)``         vector, equivalent to ``TensorSymmetry.fully_symmetric(1)``
        ``(2)``         tensor with 2 symmetric indices, equivalent to ``.fully_symmetric(2)``
        ``(-2)``        tensor with 2 antisymmetric indices, equivalent to ``.fully_symmetric(-2)``
        ``(2, -2)``     tensor with the first 2 indices commuting and the last 2 anticommuting
        ``(1, 1, 1)``   tensor with 3 indices without any symmetry
        

## TensorSymmetry.riemann {doc}

        Returns a monotorem symmetry of the Riemann tensor
        

## TensorSymmetry.no_symmetry {doc}

        TensorSymmetry object for ``rank`` indices with no symmetry
        

## tensorsymmetry {doc}

    Returns a ``TensorSymmetry`` object. This method is deprecated, use
    ``TensorSymmetry.direct_product()`` or ``.riemann()`` instead.

    Explanation
    ===========

    One can represent a tensor with any monoterm slot symmetry group
    using a BSGS.

    ``args`` can be a BSGS
    ``args[0]``    base
    ``args[1]``    sgs

    Usually tensors are in (direct products of) representations
    of the symmetric group;
    ``args`` can be a list of lists representing the shapes of Young tableaux

    Notes
    =====

    For instance:
    ``[[1]]``       vector
    ``[[1]*n]``     symmetric tensor of rank ``n``
    ``[[n]]``       antisymmetric tensor of rank ``n``
    ``[[2, 2]]``    monoterm slot symmetry of the Riemann tensor
    ``[[1],[1]]``   vector*vector
    ``[[2],[1],[1]`` (antisymmetric tensor)*vector*vector

    Notice that with the shape ``[2, 2]`` we associate only the monoterm
    symmetries of the Riemann tensor; this is an abuse of notation,
    since the shape ``[2, 2]`` corresponds usually to the irreducible
    representation characterized by the monoterm symmetries and by the
    cyclic symmetry.
    

## tensorsymmetry.tableau2bsgs#if:len(a) == 1/assign:n {lead}
antisymmetric vector

## tensorsymmetry.tableau2bsgs#if:len(a) == 1/else/if:all(x == 1 for x in a)/assign:n {lead}
symmetric vector

## TensorType {doc}

    Class of tensor types. Deprecated, use tensor_heads() instead.

    Parameters
    ==========

    index_types : list of ``TensorIndexType`` of the tensor indices
    symmetry : ``TensorSymmetry`` of the tensor

    Attributes
    ==========

    ``index_types``
    ``symmetry``
    ``types`` : list of ``TensorIndexType`` without repetitions
    

## TensorType.__call__ {doc}

        Return a TensorHead object or a list of TensorHead objects.

        Parameters
        ==========

        s : name or string of names.

        comm : Commutation group.

        see ``_TensorManager.set_comm``
        

## tensorhead {doc}

    Function generating tensorhead(s). This method is deprecated,
    use TensorHead constructor or tensor_heads() instead.

    Parameters
    ==========

    name : name or sequence of names (as in ``symbols``)

    typ :  index types

    sym :  same as ``*args`` in ``tensorsymmetry``

    comm : commutation group number
    see ``_TensorManager.set_comm``
    

## TensorHead.commutes_with {doc}

        Returns ``0`` if ``self`` and ``other`` commute, ``1`` if they anticommute.

        Returns ``None`` if ``self`` and ``other`` neither commute nor anticommute.
        

## TensorHead.__pow__ {lead}
Everything below this line is deprecated

## TensorHead._components_data_full_destroy {doc}

        EXPERIMENTAL: do not rely on this API method.

        Destroy components data associated to the ``TensorHead`` object, this
        checks for attached components data, and destroys components data too.
        

## TensorHead._components_data_full_destroy#call:deprecate_data {lead}
do not garbage collect Kronecker tensor (it should be done by
``TensorIndexType`` garbage collection)

## TensorHead._components_data_full_destroy#if:self in _tensor_data_substitution_dict {lead}
the data attached to a tensor must be deleted only by the TensorHead
destructor. If the TensorHead is deleted, it means that there are no
more instances of that tensor anywhere.

## tensor_heads {doc}

    Returns a sequence of TensorHeads from a string `s`
    

## TensExpr {doc}

    Abstract base class for tensor expressions

    Notes
    =====

    A tensor expression is an expression formed by tensors;
    currently the sums of tensors are distributed.

    A ``TensExpr`` can be a ``TensAdd`` or a ``TensMul``.

    ``TensMul`` objects are formed by products of component tensors,
    and include a coefficient, which is a SymPy expression.


    In the internal representation contracted indices are represented
    by ``(ipos1, ipos2, icomp1, icomp2)``, where ``icomp1`` is the position
    of the component tensor with contravariant index, ``ipos1`` is the
    slot which the index occupies in that component tensor.

    Contracted indices are therefore nameless in the internal representation.
    

## TensExpr.get_matrix {doc}

        DEPRECATED: do not use.

        Returns ndarray components data as a matrix, if components data are
        available and ndarray dimension does not exceed 2.
        

## TensExpr._contract_and_permute_with_metric#import:.array {lead}
TODO: add possibility of metric after (spinors)

## TensExpr._match_indices_with_other_tensor#assign:pos2up {lead}
Check if variance of indices needs to be fixed:

## TensExpr._match_indices_with_other_tensor#for:pos in pos2up {lead}
Raise indices:

## TensExpr._match_indices_with_other_tensor#for:pos in pos2down {lead}
Lower indices:

## TensExpr.replace_with_arrays#for:tensor, array in replacement_dict.items() {lead}
Check dimensions of replaced arrays:

## TensExpr._expand_partial_derivative#return {lead}
simply delegate the _expand_partial_derivative() to
its arguments to expand a possibly found PartialDerivative

## TensAdd.doit#call:TensAdd._tensAdd_check {lead}
now check that all addends have the same indices:

## TensAdd.doit#if:len(args) == 1~1 {lead}
if TensAdd has only 1 element in its `args`:

## TensAdd.doit#if:len(args) == 1~1 {trail}
and isinstance(args[0], TensMul):

## TensAdd.doit#assign:args~1 {lead}
Remove zeros:

## TensAdd.doit#if:not args~2 {lead}
if there are no more args (i.e. have cancelled out),
just return zero:

## TensAdd.doit#assign:args~2 {lead}
Collect terms appearing more than once, differing by their coefficients:

## TensAdd.doit.sort_key {lead}
collect canonicalized terms

## TensAdd.doit#if:len(args) == 1~3 {lead}
it there is only a component tensor return it

## TensAdd._tensAdd_flatten#assign:a {lead}
flatten TensAdd, coerce terms which are not tensors to tensors

## TensAdd._tensAdd_check#param:args {post}
check that all addends have the same free indices

## TensAdd._tensAdd_collect_terms#assign:terms_dict {lead}
collect TensMul terms differing at most by their coefficient

## TensAdd._tensAdd_collect_terms#for:arg in args/call:terms_dict[arg.nocoeff].append {lead}
TODO: what is the part which is not a coeff?
needs an implementation similar to .as_coeff_Mul()

## TensAdd.canon_bp {doc}

        Canonicalize using the Butler-Portugal algorithm for canonicalization
        under monoterm symmetries.
        

## TensAdd.contract_metric {doc}

        Raise or lower indices with the metric ``g``.

        Parameters
        ==========

        g :  metric

        contract_all : if True, eliminate all ``g`` which are contracted

        Notes
        =====

        see the ``TensorIndexType`` docstring for the contraction conventions
        

## TensAdd._eval_partial_derivative#assign:list_addends {lead}
Evaluation like Add

## TensAdd._eval_partial_derivative#for:a in self.args/if:isinstance(a, TensExpr)/elif:s._diff_wrt {lead}
do not call diff if s is no symbol

## Tensor.commutes_with {doc}

        :param other:
        :return:
            0  commute
            1  anticommute
            None  neither commute nor anticommute
        

## Tensor.perm2tensor {doc}

        Returns the tensor corresponding to the permutation ``g``.

        For further details, see the method in ``TIDS`` with the same name.
        

## Tensor.get_indices {doc}

        Get a list of indices, corresponding to those of the tensor.
        

## Tensor.get_free_indices {doc}

        Get a list of free indices, corresponding to those of the tensor.
        

## Tensor._replace_indices#return {lead}
TODO: this could be optimized by only swapping the indices
instead of visiting the whole expression tree:

## Tensor.__call__#if:len({i if i.is_up else -i for i in indices}) != len(indices) {lead}
object is rebuilt in order to make sure that all contracted indices
get recognized as dummies, but only if there are contracted indices.

## Tensor.__iter__ {lead}
TODO: put this into TensExpr?

## Tensor.__getitem__ {lead}
TODO: put this into TensExpr?

## Tensor._extract_data#assign:replacement_dict {lead}
TODO: inefficient, this should be done at root level only:

## Tensor._extract_data#if:len(dum2) > 0/for:pair in dum2/if:pair not in dum1 {lead}
allow `dum2` if the contained values are also in `dum1`.

## Tensor._extract_data#if:len(dum2) > 0/assign:dum1 {lead}
Remove elements in `dum2` from `dum1`:

## Tensor.data~2#with:ignore_warnings(SymPyDeprecationWarning) {lead}
TODO: check data compatibility with properties of tensor.

## Tensor.contract_metric#if:self.component != g {lead}
if metric is not the same, ignore this step:

## Tensor.contract_metric#if:len(self.free) != 0 {lead}
in case there are free components, do not perform anything:

## Tensor.contract_metric#if:g.symmetry == TensorSymmetry.fully_symmetric(-2) {lead}
antisym = g.index_types[0].metric_antisym

## Tensor.contract_metric#if:not antisym/assign:sign {lead}
g(i, -i)

## Tensor.contract_metric#if:not antisym/else/assign:sign {lead}
g(i, -i)

## Tensor.contract_metric#if:not antisym/else/if:dp0 < dp1/assign:sign {lead}
g(i, -i) = -D with antisymmetric metric

## Tensor._eval_rewrite_as_Indexed#assign:index_symbols {lead}
TODO: replace .args[0] with .name:

## Tensor._eval_partial_derivative#if:not isinstance(s, Tensor)/else/if:self.head != s.head {lead}
@a_i/@a_k = delta_i^k
@a_i/@a^k = g_ij delta^j_k
@a^i/@a^k = delta^i_k
@a^i/@a_k = g^ij delta_j^k
TODO: if there is no metric present, the derivative should be zero?

## Tensor._eval_partial_derivative#if:not isinstance(s, Tensor)/else/assign:kronecker_delta_list {lead}
if heads are the same, provide delta and/or metric products
for every free index pair in the appropriate tensor
assumed that the free indices are in proper order
A contravariante index in the derivative becomes covariant
after performing the derivative and vice versa

## Tensor._eval_partial_derivative#if:not isinstance(s, Tensor)/else/for:(count, (iself, iother)) in enumerate(zip(self.get_free_indices(), s.get_free_indices())) {lead}
not guarantee a correct index order

## Tensor._eval_partial_derivative#if:not isinstance(s, Tensor)/else/return/arg:kronecker_delta_list {post}
doit necessary to rename dummy indices accordingly

## TensMul {doc}

    Product of tensors.

    Parameters
    ==========

    coeff : SymPy coefficient of the tensor
    args

    Attributes
    ==========

    ``components`` : list of ``TensorHead`` of the component tensors
    ``types`` : list of nonrepeated ``TensorIndexType``
    ``free`` : list of ``(ind, ipos, icomp)``, see Notes
    ``dum`` : list of ``(ipos1, ipos2, icomp1, icomp2)``, see Notes
    ``ext_rank`` : rank of the tensor counting the dummy indices
    ``rank`` : rank of the tensor
    ``coeff`` : SymPy coefficient of the tensor
    ``free_args`` : list of the free indices in sorted order
    ``is_canon_bp`` : ``True`` if the tensor in in canonical form

    Notes
    =====

    ``args[0]``   list of ``TensorHead`` of the component tensors.

    ``args[1]``   list of ``(ind, ipos, icomp)``
    where ``ind`` is a free index, ``ipos`` is the slot position
    of ``ind`` in the ``icomp``-th component tensor.

    ``args[2]`` list of tuples representing dummy indices.
    ``(ipos1, ipos2, icomp1, icomp2)`` indicates that the contravariant
    dummy index is the ``ipos1``-th slot position in the ``icomp1``-th
    component tensor; the corresponding covariant index is
    in the ``ipos2`` slot position in the ``icomp2``-th component tensor.

    

## TensMul.__new__#assign:args~2 {lead}
Flatten:

## TensMul.__new__#assign:index_types {lead}
Data for indices:

## TensMul._indices_to_free_dum#assign:pos2 {lead~1}
Notation for positions (to better understand the code):
`pos1`: position in the `args`.
`pos2`: position in the indices.

## TensMul._indices_to_free_dum#assign:pos2 {lead~2}
Example:
A(i, j)*B(k, m, n)*C(p)
`pos1` of `n` is 1 because it's in `B` (second `args` of TensMul).
`pos2` of `n` is 4 because it's the fifth overall index.

## TensMul._indices_to_free_dum#assign:pos2 {lead~3}
Counter for the index position wrt the whole expression:

## TensMul._indices_to_free_dum#for:pos1, arg_indices in enumerate(args_indices)/for:index_pos, index in enumerate(arg_indices)/if:-index in free2pos1/assign:other_pos1 {lead}
Dummy index detected:

## TensMul._tensMul_contract_indices#assign:args_indices {lead}
_index_order = all(_has_index_order(arg) for arg in args)

## TensMul._get_components_from_args {doc}

        Get a list of ``Tensor`` objects having the same ``TIDS`` if multiplied
        by one another.
        

## TensMul._rebuild_tensors_list#assign:ind_pos {lead}
tensors = [None for i in components]  # pre-allocate list

## TensMul.doit#assign:coeff {lead}
Extract non-tensor coefficients:

## TensMul.doit#assign:index_types {lead}
Data for indices:

## TensMul.from_data#decorator:staticmethod {lead}
TODO: this method should be private
TODO: should this method be renamed _from_components_free_dum ?

## TensMul._get_tensors_from_components_free_dum {doc}

        Get a list of ``Tensor`` objects by distributing ``free`` and ``dum`` indices on the ``components``.
        

## TensMul._get_tensors_from_components_free_dum#assign:tensors {trail}
pre-allocate list

## TensMul._get_tensors_from_components_free_dum#assign:ind_pos {lead}
distribute indices on components to build a list of tensors:

## TensMul.coeff#return {lead}
return Mul.fromiter([c for c in self.args if not isinstance(c, TensExpr)])

## TensMul._expand#assign:args {lead}
TODO: temporary solution, in the future this should be linked to
`Expr.expand`.

## TensMul._get_args_for_traditional_printer#if:(self.coeff < 0) == True/assign:sign {lead}
expressions like "-A(a)"

## TensMul._sort_args_for_sorted_components {doc}

        Returns the ``args`` sorted according to the components commutation
        properties.

        Explanation
        ===========

        The sorting is done taking into account the commutation group
        of the component tensors.
        

## TensMul._sort_args_for_sorted_components#for:i in range(n)/for:j in range(n, i, -1)/if:c not in (0, 1) {lead}
if `c` is `None`, it does neither commute nor anticommute, skip:

## TensMul._sort_args_for_sorted_components#for:i in range(n)/for:j in range(n, i, -1)/if:(typ1, cv[j-1].component.name) > (typ2, cv[j].component.name)/if:c {lead}
if `c` is 1, the anticommute, so change sign:

## TensMul.sorted_components {doc}

        Returns a tensor product with sorted components.
        

## TensMul.perm2tensor {doc}

        Returns the tensor corresponding to the permutation ``g``

        For further details, see the method in ``TIDS`` with the same name.
        

## TensMul._get_indices_to_args_pos {doc}

        Get a dict mapping the index position to TensMul's argument number.
        

## TensMul.contract_metric#if:g.symmetry == TensorSymmetry.fully_symmetric(-2) {lead}
antisym = g.index_types[0].metric_antisym

## TensMul.contract_metric#assign:gpos {lead}
list of positions of the metric ``g`` inside ``args``

## TensMul.contract_metric#assign:sign {lead}
Sign is either 1 or -1, to correct the sign after metric contraction
(for spinor indices).

## TensMul.contract_metric#for:gposx in gpos/assign:args[gposx] {lead}
subs with the multiplication neutral element, that is, remove it:

## TensMul.contract_metric#for:gposx in gpos/if:len(dum1) == 2/if:not antisym/if:pos_map[dum10[1]] == gposx/assign:p0 {lead}
the index with pos p0 contravariant

## TensMul.contract_metric#for:gposx in gpos/if:len(dum1) == 2/if:not antisym/if:pos_map[dum10[1]] == gposx/else/assign:p0 {lead}
the index with pos p0 is covariant

## TensMul.contract_metric#for:gposx in gpos/if:len(dum1) == 2/if:not antisym/if:pos_map[dum11[1]] == gposx/assign:p1 {lead}
the index with pos p1 is contravariant

## TensMul.contract_metric#for:gposx in gpos/if:len(dum1) == 2/if:not antisym/if:pos_map[dum11[1]] == gposx/else/assign:p1 {lead}
the index with pos p1 is covariant

## TensMul.contract_metric#for:gposx in gpos/if:len(dum1) == 2/if:not antisym/else/if:pos_map[dum10[1]] == gposx {lead}
change the sign to bring the indices of the metric to contravariant
form; change the sign if dum10 has the metric index in position 0

## TensMul.contract_metric#for:gposx in gpos/if:len(dum1) == 2/if:not antisym/else/if:pos_map[dum10[1]] == gposx/assign:p0 {lead}
the index with pos p0 is contravariant

## TensMul.contract_metric#for:gposx in gpos/if:len(dum1) == 2/if:not antisym/else/if:pos_map[dum10[1]] == gposx/else/assign:p0 {lead}
the index with pos p0 is covariant

## TensMul.contract_metric#for:gposx in gpos/if:len(dum1) == 2/if:not antisym/else/if:pos_map[dum11[1]] == gposx/assign:p1 {lead}
the index with pos p1 is contravariant

## TensMul.contract_metric#for:gposx in gpos/if:len(dum1) == 2/if:not antisym/else/if:pos_map[dum11[1]] == gposx/else/assign:p1 {lead}
the index with pos p1 is covariant

## TensMul.contract_metric#for:gposx in gpos/if:len(dum1) == 2/elif:len(dum1) == 1/if:not antisym/if:pos_map[dp0] == pos_map[dp1]/assign:typ {lead}
g(i, -i)

## TensMul.contract_metric#for:gposx in gpos/if:len(dum1) == 2/elif:len(dum1) == 1/if:not antisym/if:pos_map[dp0] == pos_map[dp1]/else/if:pos_map[dp0] == gposx {lead}
g(i0, i1)*p(-i1)

## TensMul.contract_metric#for:gposx in gpos/if:len(dum1) == 2/elif:len(dum1) == 1/if:not antisym/else/if:pos_map[dp0] == pos_map[dp1]/assign:typ {lead}
g(i, -i)

## TensMul.contract_metric#for:gposx in gpos/if:len(dum1) == 2/elif:len(dum1) == 1/if:not antisym/else/if:pos_map[dp0] == pos_map[dp1]/if:dp0 < dp1/assign:sign {lead}
g(i, -i) = -D with antisymmetric metric

## TensMul.contract_metric#for:gposx in gpos/if:len(dum1) == 2/elif:len(dum1) == 1/if:not antisym/else/if:pos_map[dp0] == pos_map[dp1]/else/if:pos_map[dp0] == gposx {lead}
g(i0, i1)*p(-i1)

## TensMul.contract_metric#assign:shift {lead}
shift positions:

## TensMul.__call__#if:len({i if i.is_up else -i for i in indices}) != len(indices) {lead}
object is rebuilt in order to make sure that all contracted indices
get recognized as dummies, but only if there are contracted indices.

## TensMul._eval_partial_derivative#assign:terms {lead}
Evaluation like Mul

## TensMul._eval_partial_derivative#for:i, arg in enumerate(self.args)/if:isinstance(arg, TensExpr) {lead}
checking whether some tensor instance is differentiated
or some other thing is necessary, but ugly

## TensMul._eval_partial_derivative#for:i, arg in enumerate(self.args)/if:isinstance(arg, TensExpr)/else/if:s._diff_wrt {lead}
do not call diff is s is no symbol

## TensorElement.__new__#if:not isinstance(expr, Tensor)/if:not isinstance(expr, TensExpr) {lead}
remap

## TensorElement.dum#return {lead}
TODO: inherit dummies from expr

## TensorElement._replace_indices#return {lead}
TODO: can be improved:

## canon_bp {doc}

    Butler-Portugal canonicalization. See ``tensor_can.py`` from the
    combinatorics module for the details.
    

## tensor_mul {doc}

    product of tensors
    

## riemann_cyclic_replace {doc}

    replace Riemann tensor with an equivalent expression

    ``R(m,n,p,q) -> 2/3*R(m,n,p,q) - 1/3*R(m,q,n,p) + 1/3*R(m,p,n,q)``

    

## get_lines {doc}

    Returns ``(lines, traces, rest)`` for an index type,
    where ``lines`` is the list of list of positions of a matrix line,
    ``traces`` is the list of list of traced matrix lines,
    ``rest`` is the rest of the elements ot the tensor.
    

## get_lines#assign:lines {lead}
dum = ex.dum

## get_lines#for:p0, p1, c0, c1 in ex.dum_in_args {lead}
indices_to_args_pos = ex._get_indices_to_args_pos()
TODO: add a dum_to_components_map ?

## get_lines#for:p0, p1, c0, c1 in ex.dum_in_args/if:ta0.index(p0) == ta1.index(p1)/raise:NotImplementedError {lead}
case gamma(i,s0,-s1) in c0, gamma(j,-s0,s2) in c1;
to deal with this case one could add to the position
a flag for transposition;
one could write [(c0, False), (c1, True)]

## get_lines#for:p0, p1, c0, c1 in ex.dum_in_args/assign:ta0~2 {lead}
if p0 == ta0[1] then G in pos c0 is mult on the right by G in c1
if p0 == ta0[0] then G in pos c1 is mult on the right by G in c0

## perm2tensor {doc}

    Returns the tensor corresponding to the permutation ``g``

    For further details, see the method in ``TIDS`` with the same name.
    
