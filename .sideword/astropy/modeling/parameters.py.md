---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

This module defines classes that deal with parameters.

It is unlikely users will need to work with these classes directly,
unless they define their own models.


## ParameterError {doc}
Generic exception class for all exceptions pertaining to Parameters.

## InputParameterError {doc}
Used for incorrect input parameter values and definitions.

## ParameterDefinitionError {doc}
Exception in declaration of class-level Parameters.

## _tofloat {doc}
Convert a parameter to float or float array.

## _tofloat#if:isiterable(value)/try/except:(TypeError, ValueError)/raise:InputParameterError {lead}
catch arrays with strings or user errors like different
types of parameters in a parameter set

## _tofloat#if:isiterable(value)/elif:isinstance(value, Quantity)/pass {lead}
Quantities are fine as is

## _tofloat#if:isiterable(value)/elif:isinstance(value, np.ndarray)/assign:value {lead}
A scalar/dimensionless array

## _binary_arithmetic_operation {lead}
Helpers for implementing operator overloading on Parameter

## Parameter {doc}

    Wraps individual parameters.

    Since 4.0 Parameters are no longer descriptors and are based on a new
    implementation of the Parameter class. Parameters now  (as of 4.0) store
    values locally (as instead previously in the associated model)

    This class represents a model's parameter (in a somewhat broad sense). It
    serves a number of purposes:

    1) A type to be recognized by models and treated specially at class
    initialization (i.e., if it is found that there is a class definition
    of a Parameter, the model initializer makes a copy at the instance level).

    2) Managing the handling of allowable parameter values and once defined,
    ensuring updates are consistent with the Parameter definition. This
    includes the optional use of units and quantities as well as transforming
    values to an internally consistent representation (e.g., from degrees to
    radians through the use of getters and setters).

    3) Holding attributes of parameters relevant to fitting, such as whether
    the parameter may be varied in fitting, or whether there are constraints
    that must be satisfied.



    See :ref:`astropy:modeling-parameters` for more details.

    Parameters
    ----------
    name : str
        parameter name

        .. warning::

            The fact that `Parameter` accepts ``name`` as an argument is an
            implementation detail, and should not be used directly.  When
            defining a new `Model` class, parameter names are always
            automatically defined by the class attribute they're assigned to.
    description : str
        parameter description
    default : float or array
        default value to use for this parameter
    unit : `~astropy.units.Unit`
        if specified, the parameter will be in these units, and when the
        parameter is updated in future, it should be set to a
        :class:`~astropy.units.Quantity` that has equivalent units.
    getter : callable
        a function that wraps the raw (internal) value of the parameter
        when returning the value through the parameter proxy (eg. a
        parameter may be stored internally as radians but returned to the
        user as degrees). The internal value is what is used for computations
        while the proxy value is what users will interact with (passing and viewing).
    setter : callable
        a function that wraps any values assigned to this parameter; should
        be the inverse of getter
    fixed : bool
        if True the parameter is not varied during fitting
    tied : callable or False
        if callable is supplied it provides a way to link the value of this
        parameter to another parameter (or some other arbitrary function)
    min : float
        the lower bound of a parameter
    max : float
        the upper bound of a parameter
    bounds : tuple
        specify min and max as a single tuple--bounds may not be specified
        simultaneously with min or max
    mag : bool
        Specify if the unit of the parameter can be a Magnitude unit or not
    

## Parameter.__init__#if:isinstance(default, Quantity) {lead}
We only need to perform this check on unbound parameters

## Parameter._internal_unit {lead}
Internal units correspond to raw_units held by the model in the
previous implementation. The private _getter and _setter methods
use this to convert to and from the public unit defined for the
parameter.

## Parameter.__init__#if:bounds is not None {lead}
NOTE: These are *default* constraints--on model instances constraints
are taken from the model if set, otherwise the defaults set here are
used

## Parameter.__getitem__#if:len(value.shape) == 0/assign:value {lead}
Wrap the value in a list so that getitem can work for sensible
indices like [0] and [-1]

## Parameter.__setitem__#assign:oldvalue {lead}
Get the existing value and check whether it even makes sense to
apply this index

## Parameter.__setitem__#if:isinstance(key, slice)/else/try/except:IndexError/raise:InputParameterError {trail}
likely wrong

## Parameter.__repr__#for:cons in self.constraints/if:val not in (None, False, (None, None))/assign:args {lead}
Maybe non-obvious, but False is the default for the fixed and
tied constraints

## Parameter.name {doc}
Parameter name.

## Parameter.default {doc}
Parameter default value.

## Parameter.value~1 {doc}
The unadorned value proxied by this parameter.

## Parameter.value~1#if:self._getter is None and self._setter is None/else/if:self.internal_unit {lead}
This new implementation uses the names of internal_unit
in place of raw_unit used previously. The contrast between
internal values and units is that between the public
units that the parameter advertises to what it actually
uses internally.

## Parameter.unit~1 {doc}

        The unit attached to this parameter, if any.

        On unbound parameters (i.e. parameters accessed through the
        model class, rather than a model instance) this is the required/
        default unit for the parameter.
        

## Parameter.internal_unit~1 {doc}

        Return the internal unit the parameter uses for the internal value stored.
        

## Parameter.internal_unit~2 {doc}

        Set the unit the parameter will convert the supplied value to the
        representation used internally.
        

## Parameter.input_unit {doc}
Unit for the input value.

## Parameter.quantity~1 {doc}

        This parameter, as a :class:`~astropy.units.Quantity` instance.
        

## Parameter.shape~1 {doc}
The shape of this parameter's value array.

## Parameter.size {doc}
The size of this parameter's value array.

## Parameter.std~1 {doc}
Standard deviation, if available from fit.

## Parameter.fixed~1 {doc}

        Boolean indicating if the parameter is kept fixed during fitting.
        

## Parameter.fixed~2 {doc}
Fix a parameter.

## Parameter.tied~1 {doc}

        Indicates that this parameter is linked to another one.

        A callable which provides the relationship of the two parameters.
        

## Parameter.tied~2 {doc}
Tie a parameter.

## Parameter.bounds~1 {doc}
The minimum and maximum values of a parameter as a tuple.

## Parameter.bounds~2 {doc}
Set the minimum and maximum values of a parameter from a tuple.

## Parameter.min~1 {doc}
A value used as a lower bound when fitting a parameter.

## Parameter.min~2 {doc}
Set a minimum value of a parameter.

## Parameter.max~1 {doc}
A value used as an upper bound when fitting a parameter.

## Parameter.max~2 {doc}
Set a maximum value of a parameter.

## Parameter.validator {doc}

        Used as a decorator to set the validator method for a `Parameter`.
        The validator method validates any value set for that parameter.
        It takes two arguments--``self``, which refers to the `Model`
        instance (remember, this is a method defined on a `Model`), and
        the value being set for this parameter.  The validator method's
        return value is ignored, but it may raise an exception if the value
        set on the parameter is invalid (typically an `InputParameterError`
        should be raised, though this is not currently a requirement).

        

## Parameter.validate {doc}
Run the validator on this parameter.

## Parameter.copy {doc}

        Make a copy of this `Parameter`, overriding any of its core attributes
        in the process (or an exact copy).

        The arguments to this method are the same as those for the `Parameter`
        initializer.  This simply returns a new `Parameter` instance with any
        or all of the attributes overridden, and so returns the equivalent of:

        .. code:: python

            Parameter(self.name, self.description, ...)

        

## Parameter.copy#for:key, value in kwargs.items()/if:value is None/if:key in ("min", "max") {lead}
Annoying special cases for min/max where are just aliases for
the components of bounds

## Parameter.model~1 {doc}
Return the model this  parameter is associated with.

## Parameter._raw_value {doc}

        Currently for internal use only.

        Like Parameter.value but does not pass the result through
        Parameter.getter.  By design this should only be used from bound
        parameters.

        This will probably be removed are retweaked at some point in the
        process of rethinking how parameter values are stored/updated.
        

## Parameter._create_value_wrapper {doc}
Wraps a getter/setter function to support optionally passing in
        a reference to the model object as the second argument.
        If a model is tied to this parameter and its getter/setter supports
        a second argument then this creates a partial function using the model
        instance as the second argument.
        

## Parameter._create_value_wrapper#if:isinstance(wrapper, np.ufunc)/elif:wrapper is None/return {lead}
Just allow non-wrappers to fall through silently, for convenience

## Parameter._create_value_wrapper#if:isinstance(wrapper, np.ufunc)/else/if:nargs == 1/elif:nargs == 2/if:model is not None/assign:model_arg {lead}
Don't make a partial function unless we're tied to a
specific model instance

## Parameter.__array__#assign:arr {lead}
Make np.asarray(self) work a little more straightforwardly

## param_repr_oneline {doc}

    Like array_repr_oneline but works on `Parameter` objects and supports
    rendering parameters with units like quantities.
    

## _wrap_ufunc._wrapper {doc}

        Wrap ufuncs to support passing in units
            raw_unit is the unit of the value
            orig_unit is the value after the ufunc has been applied
            it is assumed ufunc(raw_unit) == orig_unit
        
