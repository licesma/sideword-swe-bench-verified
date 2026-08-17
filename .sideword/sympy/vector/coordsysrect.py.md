---
style: plain
---

## CoordSys3D {doc}

    Represents a coordinate system in 3-D space.
    

## CoordSys3D.__new__ {doc}

        The orientation/location parameters are necessary if this system
        is being defined at a certain orientation or location wrt another.

        Parameters
        ==========

        name : str
            The name of the new CoordSys3D instance.

        transformation : Lambda, Tuple, str
            Transformation defined by transformation equations or chosen
            from predefined ones.

        location : Vector
            The position vector of the new system's origin wrt the parent
            instance.

        rotation_matrix : SymPy ImmutableMatrix
            The rotation matrix of the new coordinate system with respect
            to the parent. In other words, the output of
            new_system.rotation_matrix(parent).

        parent : CoordSys3D
            The coordinate system wrt which the orientation/location
            (or both) is being defined.

        vector_names, variable_names : iterable(optional)
            Iterables of 3 strings each, with custom names for base
            vectors and base scalars of the new system respectively.
            Used for simple str printing.

        

## CoordSys3D.__new__#if:rotation_matrix is None {lead}
If orientation information has been provided, store
the rotation matrix accordingly

## CoordSys3D.__new__#if:parent is not None~1 {lead}
If location information is not given, adjust the default
location as Vector.zero

## CoordSys3D.__new__#if:parent is not None~1/if:location is None/else/for:x in location.free_symbols {lead}
Check that location does not contain base
scalars

## CoordSys3D.__new__#if:parent is not None~2 {lead}
All systems that are defined as 'roots' are unequal, unless
they have the same name.
Systems defined at same orientation/position wrt the same
'parent' are equal, irrespective of the name.
This is true even if the same orientation is provided via
different methods like Axis/Body/Space/Quaternion.
However, coincident systems may be seen as unequal if
positioned/oriented wrt different parents, even though
they may actually be 'coincident' wrt the root system.

## CoordSys3D.__new__#assign:obj._name {post}
Initialize the base vectors

## CoordSys3D.__new__#call:_check_strings~2 {lead}
Initialize the base scalars

## CoordSys3D.__new__#assign:obj._parent {lead}
Assign params

## CoordSys3D.__new__#return {lead}
Return the instance

## CoordSys3D._check_orthogonality {doc}

        Helper method for _connect_to_cartesian. It checks if
        set of transformation equations create orthogonal curvilinear
        coordinate system

        Parameters
        ==========

        equations : Lambda
            Lambda of transformation equations

        

## CoordSys3D._set_inv_trans_equations {doc}

        Store information about inverse transformation equations for
        pre-defined coordinate systems.

        Parameters
        ==========

        curv_coord_name : str
            Name of coordinate system

        

## CoordSys3D._calculate_inv_trans_equations {doc}

        Helper method for set_coordinate_type. It calculates inverse
        transformation equations for given transformations equations.

        

## CoordSys3D._get_lame_coeff {doc}

        Store information about Lame coefficients for pre-defined
        coordinate systems.

        Parameters
        ==========

        curv_coord_name : str
            Name of coordinate system

        

## CoordSys3D._calculate_lame_coeff {doc}

        It calculates Lame coefficients
        for given transformations equations.

        Parameters
        ==========

        equations : Lambda
            Lambda of transformation equations.

        

## CoordSys3D._inverse_rotation_matrix {doc}

        Returns inverse rotation matrix.
        

## CoordSys3D._get_transformation_lambdas {doc}

        Store information about transformation equations for pre-defined
        coordinate systems.

        Parameters
        ==========

        curv_coord_name : str
            Name of coordinate system

        

## CoordSys3D._rotation_trans_equations {doc}

        Returns the transformation equations obtained from rotation matrix.

        Parameters
        ==========

        matrix : Matrix
            Rotation matrix

        equations : tuple
            Transformation equations

        

## CoordSys3D.rotation_matrix#if:other == self {lead}
Handle special cases

## CoordSys3D.rotation_matrix#assign:rootindex, path {lead}
Else, use tree to calculate position

## CoordSys3D.orient_new#if:isinstance(orienters, Orienter)/assign:final_matrix {lead}
TODO: trigsimp is needed here so that the matrix becomes
canonical (scalar_map also calls trigsimp; without this, you can
end up with the same CoordinateSystem that compares differently
due to a differently formatted matrix). However, this is
probably not so good for performance.

## CoordSys3D.__init__#pass {lead}
Dummy initializer for setting docstring

## <module>#import:sympy.vector.vector {lead}
Delayed import to avoid cyclic import problems:
