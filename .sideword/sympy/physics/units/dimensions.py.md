---
style: plain
---

## <module> {doc}

Definition of physical dimensions.

Unit systems will be constructed on top of these dimensions.

Most of the examples in the doc use MKS system and are presented from the
computer point of view: from a human point, adding length to time is not legal
in MKS but it is in natural system; for a computer in natural system there is
no time dimension (but a velocity dimension instead) - in the basis - so the
question of adding time to length has no meaning.


## Dimension.is_positive {lead}
make sqrt(M**2) --> M

## Dimension.__str__ {doc}

        Display the string representation of the dimension.
        

## Dimension._register_as_base_dim#assign:d {lead}
Horrible code:

## Dimension.__add__ {doc}
Define the addition for Dimension.

        Addition of dimension has a sense only if the second object is
        the same dimension (we don't add length to time).
        

## Dimension.__sub__#return {lead}
there is no notion of ordering (or magnitude) among dimension,
subtraction is equivalent to addition when the operation is legal

## Dimension.is_dimensionless {doc}

        Check if the dimension object really has a dimension.

        A dimension should have at least one component with non-zero power.
        

## Dimension.has_integer_powers {doc}

        Check if the dimension object has only integer powers.

        All the dimension powers should be integers, but rational powers may
        appear in intermediate steps. This method may be used to check that the
        final result is well-defined.
        

## length {lead}
base dimensions (MKS)

## current {lead}
base dimensions (MKSA not in MKS)

## temperature {lead}
other base dimensions:

## velocity {lead}
derived dimensions (MKS)

## voltage {lead}
derived dimensions (MKSA not in MKS)

## information {lead}
Dimensions in information theory:

## DimensionSystem {lead}
Create dimensions according the the base units in MKSA.
For other unit systems, they can be derived by transforming the base
dimensional dependency dictionary.

## DimensionSystem {doc}

    DimensionSystem represents a coherent set of dimensions.

    The constructor takes three parameters:

    - base dimensions;
    - derived dimensions: these are defined in terms of the base dimensions
      (for example velocity is defined from the division of length by time);
    - dependency of dimensions: how the derived dimensions depend
      on the base dimensions.

    Optionally either the ``derived_dims`` or the ``dimensional_dependencies``
    may be omitted.
    

## DimensionSystem.__new__#assign:dimensional_dependencies~2 {lead}
Make sure everything is a SymPy type:

## DimensionSystem.__new__#for:dim in derived_dims/if:dim.name not in dimensional_dependencies/assign:dimensional_dependencies[dim] {lead}
TODO: should this raise a warning?

## DimensionSystem._get_dimensional_dependencies_for_name#if:name.is_Function/if:isinstance(result, Dimension) {post}
TODO shall we consider a result that is not a dimension?
return Dimension._get_dimensional_dependencies_for_name(result)

## DimensionSystem.sort_dims {doc}

        Useless method, kept for compatibility with previous versions.

        DO NOT USE.

        Sort dimensions given in argument using their str function.

        This function will ensure that we get always the same tuple for a given
        set of dimensions.
        

## DimensionSystem.__getitem__ {doc}

        Useless method, kept for compatibility with previous versions.

        DO NOT USE.

        Shortcut to the get_dim method, using key access.
        

## DimensionSystem.__getitem__#if:d is None {lead}
TODO: really want to raise an error?

## DimensionSystem.__call__ {doc}

        Useless method, kept for compatibility with previous versions.

        DO NOT USE.

        Wrapper to the method print_dim_base
        

## DimensionSystem.is_dimensionless {doc}

        Check if the dimension object really has a dimension.

        A dimension should have at least one component with non-zero power.
        

## DimensionSystem.list_can_dims {doc}

        Useless method, kept for compatibility with previous versions.

        DO NOT USE.

        List all canonical dimension names.
        

## DimensionSystem.inv_can_transf_matrix {doc}

        Useless method, kept for compatibility with previous versions.

        DO NOT USE.

        Compute the inverse transformation matrix from the base to the
        canonical dimension basis.

        It corresponds to the matrix where columns are the vector of base
        dimensions in canonical basis.

        This matrix will almost never be used because dimensions are always
        defined with respect to the canonical basis, so no work has to be done
        to get them in this basis. Nonetheless if this matrix is not square
        (or not invertible) it means that we have chosen a bad basis.
        

## DimensionSystem.can_transf_matrix {doc}

        Useless method, kept for compatibility with previous versions.

        DO NOT USE.

        Return the canonical transformation matrix from the canonical to the
        base dimension basis.

        It is the inverse of the matrix computed with inv_can_transf_matrix().
        

## DimensionSystem.can_transf_matrix#return {lead}
TODO: the inversion will fail if the system is inconsistent, for
     example if the matrix is not a square

## DimensionSystem.dim_can_vector {doc}

        Useless method, kept for compatibility with previous versions.

        DO NOT USE.

        Dimensional representation in terms of the canonical base dimensions.
        

## DimensionSystem.dim_vector {doc}

        Useless method, kept for compatibility with previous versions.

        DO NOT USE.


        Vector representation in terms of the base dimensions.
        

## DimensionSystem.print_dim_base {doc}

        Give the string expression of a dimension in term of the basis symbols.
        

## DimensionSystem.dim {doc}

        Useless method, kept for compatibility with previous versions.

        DO NOT USE.

        Give the dimension of the system.

        That is return the number of dimensions forming the basis.
        

## DimensionSystem.is_consistent {doc}

        Useless method, kept for compatibility with previous versions.

        DO NOT USE.

        Check if the system is well defined.
        

## DimensionSystem.is_consistent#return {lead}
not enough or too many base dimensions compared to independent
dimensions
in vector language: the set of vectors do not form a basis

## dimsys_MKS#arg:[ length, mass, time, ]/item:length {lead}
Dimensional dependencies for MKS base dimensions

## dimsys_MKS#arg:dimensional_dependencies/arg:velocity {lead}
Dimensional dependencies for derived dimensions

## dimsys_MKSA#arg:[ current, ]/item:current {lead}
Dimensional dependencies for base dimensions (MKSA not in MKS)

## dimsys_MKSA#arg:new_dim_deps/arg:voltage {lead}
Dimensional dependencies for derived dimensions

## dimsys_SI#arg:[ temperature, amount_of_substance, luminous_intensity, ]/item:temperature {lead}
Dimensional dependencies for other base dimensions:
