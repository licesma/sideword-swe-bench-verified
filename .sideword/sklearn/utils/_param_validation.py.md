---
style: numpy
---

## InvalidParameterError {doc}
Custom exception to be raised when the parameter of a class/method/function
    does not have a valid type or value.
    

## InvalidParameterError {post}
Inherits from ValueError and TypeError to keep backward compatibility.

## validate_parameter_constraints {doc}
Validate types and values of given parameters.

    Parameters
    ----------
    parameter_constraints : dict or {"no_validation"}
        If "no_validation", validation is skipped for this parameter.

        If a dict, it must be a dictionary `param_name: list of constraints`.
        A parameter is valid if it satisfies one of the constraints from the list.
        Constraints can be:
        - an Interval object, representing a continuous or discrete range of numbers
        - the string "array-like"
        - the string "sparse matrix"
        - the string "random_state"
        - callable
        - None, meaning that None is a valid value for the parameter
        - any type, meaning that any instance of this type is valid
        - an Options object, representing a set of elements of a given type
        - a StrOptions object, representing a set of strings
        - the string "boolean"
        - the string "verbose"
        - the string "cv_object"
        - the string "missing_values"
        - a HasMethods object, representing method(s) an object must have
        - a Hidden object, representing a constraint not meant to be exposed to the user

    params : dict
        A dictionary `param_name: param_value`. The parameters to validate against the
        constraints.

    caller_name : str
        The name of the estimator or function or method that called this function.
    

## validate_parameter_constraints#for:param_name, param_val in params.items()/if:param_name not in parameter_constraints {lead}
We allow parameters to not have a constraint so that third party estimators
can inherit from sklearn estimators without having to necessarily use the
validation tools.

## validate_parameter_constraints#for:param_name, param_val in params.items()/for:constraint in constraints/if:constraint.is_satisfied_by(param_val)/break {lead}
this constraint is satisfied, no need to check further.

## validate_parameter_constraints#for:param_name, param_val in params.items()/for:constraint in constraints/if:constraint.is_satisfied_by(param_val) {post}
No constraint is satisfied, raise with an informative message.

## validate_parameter_constraints#for:param_name, param_val in params.items()/for:constraint in constraints/else/assign:constraints {lead}
Ignore constraints that we don't want to expose in the error message,
i.e. options that are for internal purpose or not officially supported.

## make_constraint {doc}
Convert the constraint into the appropriate Constraint object.

    Parameters
    ----------
    constraint : object
        The constraint to convert.

    Returns
    -------
    constraint : instance of _Constraint
        The converted constraint.
    

## validate_params {doc}
Decorator to validate types and values of functions and methods.

    Parameters
    ----------
    parameter_constraints : dict
        A dictionary `param_name: list of constraints`. See the docstring of
        `validate_parameter_constraints` for a description of the accepted constraints.

        Note that the *args and **kwargs parameters are not validated and must not be
        present in the parameter_constraints dictionary.

    Returns
    -------
    decorated_function : function or method
        The decorated function.
    

## validate_params.decorator#call:setattr {lead}
The dict of parameter constraints is set as an attribute of the function
to make it possible to dynamically introspect the constraints for
automatic testing.

## validate_params.decorator.wrapper#assign:params~1 {lead}
Map *args/**kwargs to the function signature

## validate_params.decorator.wrapper#assign:to_ignore~1 {lead}
ignore self/cls and positional/keyword markers

## validate_params.decorator.wrapper#try/except:InvalidParameterError/assign:msg {lead}
When the function is just a wrapper around an estimator, we allow
the function to delegate validation to the estimator, but we replace
the name of the estimator by the name of the function in the error
message to avoid confusion.

## _type_name {doc}
Convert type into human readable string.

## _Constraint {doc}
Base class for the constraint objects.

## _Constraint.is_satisfied_by {doc}
Whether or not a value satisfies the constraint.

        Parameters
        ----------
        val : object
            The value to check.

        Returns
        -------
        is_satisfied : bool
            Whether or not the constraint is satisfied by this value.
        

## _Constraint.__str__ {doc}
A human readable representational string of the constraint.

## _InstancesOf {doc}
Constraint representing instances of a given type.

    Parameters
    ----------
    type : type
        The valid type.
    

## _NoneConstraint {doc}
Constraint representing the None singleton.

## _NanConstraint {doc}
Constraint representing the indicator `np.nan`.

## _PandasNAConstraint {doc}
Constraint representing the indicator `pd.NA`.

## Options {doc}
Constraint representing a finite set of instances of a given type.

    Parameters
    ----------
    type : type

    options : set
        The set of valid scalars.

    deprecated : set or None, default=None
        A subset of the `options` to mark as deprecated in the string
        representation of the constraint.
    

## Options._mark_if_deprecated {doc}
Add a deprecated mark to an option if needed.

## StrOptions {doc}
Constraint representing a finite set of strings.

    Parameters
    ----------
    options : set of str
        The set of valid strings.

    deprecated : set of str or None, default=None
        A subset of the `options` to mark as deprecated in the string
        representation of the constraint.
    

## Interval {doc}
Constraint representing a typed interval.

    Parameters
    ----------
    type : {numbers.Integral, numbers.Real}
        The set of numbers in which to set the interval.

    left : float or int or None
        The left bound of the interval. None means left bound is -∞.

    right : float, int or None
        The right bound of the interval. None means right bound is +∞.

    closed : {"left", "right", "both", "neither"}
        Whether the interval is open or closed. Possible choices are:

        - `"left"`: the interval is closed on the left and open on the right.
          It is equivalent to the interval `[ left, right )`.
        - `"right"`: the interval is closed on the right and open on the left.
          It is equivalent to the interval `( left, right ]`.
        - `"both"`: the interval is closed.
          It is equivalent to the interval `[ left, right ]`.
        - `"neither"`: the interval is open.
          It is equivalent to the interval `( left, right )`.

    Notes
    -----
    Setting a bound to `None` and setting the interval closed is valid. For instance,
    strictly speaking, `Interval(Real, 0, None, closed="both")` corresponds to
    `[0, +∞) U {+∞}`.
    

## _ArrayLikes {doc}
Constraint representing array-likes

## _SparseMatrices {doc}
Constraint representing sparse matrices.

## _Callables {doc}
Constraint representing callables.

## _RandomStates {doc}
Constraint representing random states.

    Convenience class for
    [Interval(Integral, 0, 2**32 - 1, closed="both"), np.random.RandomState, None]
    

## _Booleans {doc}
Constraint representing boolean likes.

    Convenience class for
    [bool, np.bool_, Integral (deprecated)]
    

## _Booleans.is_satisfied_by#if:isinstance(val, Integral) and not isinstance(val, bool) {lead}
TODO(1.4) remove support for Integral.

## _VerboseHelper {doc}
Helper constraint for the verbose parameter.

    Convenience class for
    [Interval(Integral, 0, None, closed="left"), bool, numpy.bool_]
    

## _MissingValues {doc}
Helper constraint for the `missing_values` parameters.

    Convenience for
    [
        Integral,
        Interval(Real, None, None, closed="both"),
        str,
        None,
        _NanConstraint(),
        _PandasNAConstraint(),
    ]
    

## _MissingValues._constraints#item:Interval(Real, None, None, closed="both") {lead}
we use an interval of Real to ignore np.nan that has its own constraint

## HasMethods {doc}
Constraint representing objects that expose specific methods.

    It is useful for parameters following a protocol and where we don't want to impose
    an affiliation to a specific module or class.

    Parameters
    ----------
    methods : str or list of str
        The method(s) that the object is expected to expose.
    

## _IterablesNotString {doc}
Constraint representing iterables that are not strings.

## _CVObjects {doc}
Constraint representing cv objects.

    Convenient class for
    [
        Interval(Integral, 2, None, closed="left"),
        HasMethods(["split", "get_n_splits"]),
        _IterablesNotString(),
        None,
    ]
    

## Hidden {doc}
Class encapsulating a constraint not meant to be exposed to the user.

    Parameters
    ----------
    constraint : str or _Constraint instance
        The constraint to be used internally.
    

## generate_invalid_param_val {doc}
Return a value that does not satisfy the constraint.

    Raises a NotImplementedError if there exists no invalid value for this constraint.

    This is only useful for testing purpose.

    Parameters
    ----------
    constraint : _Constraint instance
        The constraint to generate a value for.

    constraints : list of _Constraint instances or None, default=None
        The list of all constraints for this parameter. If None, the list only
        containing `constraint` is used.

    Returns
    -------
    val : object
        A value that does not satisfy the constraint.
    

## generate_invalid_param_val#assign:constraints {lead}
constraint is an interval

## _generate_invalid_param_val_interval {doc}
Return a value that does not satisfy an interval constraint.

    Generating an invalid value for an integer interval depends on the other constraints
    since an int is a real, meaning that it can be valid for a real interval.
    Assumes that there can be at most 2 interval constraints: one integer interval
    and/or one real interval.

    This is only useful for testing purpose.

    Parameters
    ----------
    interval : Interval instance
        The interval to generate a value for.

    constraints : list of _Constraint instances
        The list of all constraints for this parameter.

    Returns
    -------
    val : object
        A value that does not satisfy the interval constraint.
    

## _generate_invalid_param_val_interval#if:interval.type is Real/if:interval.left is None and interval.right is None {lead}
generate a non-integer value such that it can't be valid even if there's also
an integer interval constraint.

## _generate_invalid_param_val_interval#if:interval.type is Real/if:interval.left is not None/else {trail}
right is not None

## _generate_invalid_param_val_interval#if:interval.type is Real/else {trail}
interval.type is Integral

## _generate_invalid_param_val_interval#if:interval.type is Real/else/assign:real_intervals {lead}
We need to check if there's also a real interval constraint to generate a
value that is not valid for any of the 2 interval constraints.

## _generate_invalid_param_val_interval#if:interval.type is Real/else/if:real_interval is None/if:interval.left is not None {lead}
Only the integer interval constraint -> easy

## _generate_invalid_param_val_interval#if:interval.type is Real/else/if:real_interval is None/if:interval.left is not None/else {trail}
interval.right is not None

## _generate_invalid_param_val_interval#if:interval.type is Real/else/assign:int_left {lead~1}
There's also a real interval constraint. Try to find a value left to both or
right to both or in between them.

## _generate_invalid_param_val_interval#if:interval.type is Real/else/assign:int_left {lead~2}
redefine left and right bounds to be smallest and largest valid integers in
both intervals.

## _generate_invalid_param_val_interval#if:interval.type is Real/else/if:int_left is not None and real_left is not None/return {lead}
there exists an int left to both intervals

## _generate_invalid_param_val_interval#if:interval.type is Real/else/if:int_right is not None and real_right is not None/return {lead}
there exists an int right to both intervals

## _generate_invalid_param_val_interval#if:interval.type is Real/else/if:int_left is not None/if:real_right is not None and int_left - real_right >= 2/return {lead}
there exists an int between the 2 intervals

## _generate_invalid_param_val_interval#if:interval.type is Real/else/if:int_left is not None/else {trail}
int_right is not None

## _generate_invalid_param_val_interval#if:interval.type is Real/else/if:int_left is not None/else/if:real_left is not None and real_left - int_right >= 2/return {lead}
there exists an int between the 2 intervals

## generate_valid_param {doc}
Return a value that does satisfy a constraint.

    This is only useful for testing purpose.

    Parameters
    ----------
    constraint : Constraint instance
        The constraint to generate a value for.

    Returns
    -------
    val : object
        A value that does satisfy the constraint.
    

## generate_valid_param#if:isinstance(constraint, _InstancesOf)/if:constraint.type is np.ndarray/return {lead}
special case for ndarray since it can't be instantiated without arguments

## generate_valid_param#if:isinstance(constraint, _InstancesOf)/if:constraint.type in (Integral, Real)/return {lead}
special case for Integral and Real since they are abstract classes

## generate_valid_param#if:isinstance(constraint, Options) {trail}
includes StrOptions
