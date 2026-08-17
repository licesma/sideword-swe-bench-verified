---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

This module defines two classes that deal with parameters.

It is unlikely users will need to work with these classes directly, unless they
define their own models.


## ParameterError {doc}
Generic exception class for all exceptions pertaining to Parameters.

## InputParameterError {doc}
Used for incorrect input parameter values and definitions.

## ParameterDefinitionError {doc}
Exception in declaration of class-level Parameters.

## _tofloat {doc}
Convert a parameter to float or float array

## _tofloat#if:isiterable(value)/try/except:(TypeError, ValueError)/raise:InputParameterError {lead}
catch arrays with strings or user errors like different
types of parameters in a parameter set

## _tofloat#if:isiterable(value)/elif:isinstance(value, Quantity)/pass {lead}
Quantities are fine as is

## _tofloat#if:isiterable(value)/elif:isinstance(value, np.ndarray)/assign:value {lead}
A scalar/dimensionless array

## _binary_arithmetic_operation {lead}
Helpers for implementing operator overloading on Parameter

## _binary_comparison_operation.wrapper#if:self._model is None/if:op is operator.lt/return {lead}
Because OrderedDescriptor uses __lt__ to work, we need to
call the super method, but only when not bound to an instance
anyways

## Parameter {doc}

    Wraps individual parameters.

    This class represents a model's parameter (in a somewhat broad sense).  It
    acts as both a descriptor that can be assigned to a class attribute to
    describe the parameters accepted by an individual model (this is called an
    "unbound parameter"), or it can act as a proxy for the parameter values on
    an individual model instance (called a "bound parameter").

    Parameter instances never store the actual value of the parameter directly.
    Rather, each instance of a model stores its own parameters parameter values
    in an array.  A *bound* Parameter simply wraps the value in a Parameter
    proxy which provides some additional information about the parameter such
    as its constraints.  In other words, this is a high-level interface to a
    model's adjustable parameter values.

    *Unbound* Parameters are not associated with any specific model instance,
    and are merely used by model classes to determine the names of their
    parameters and other information about each parameter such as their default
    values and default constraints.

    See :ref:`modeling-parameters` for more details.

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
        user as degrees)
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
    model : `Model` instance
        binds the the `Parameter` instance to a specific model upon
        instantiation; this should only be used internally for creating bound
        Parameters, and should not be used for `Parameter` descriptors defined
        as class attributes
    

## Parameter._class_attribute_ {lead}
Settings for OrderedDescriptor

## Parameter.__init__#if:model is None and isinstance(default, Quantity) {lead}
We only need to perform this check on unbound parameters

## Parameter.__init__#if:bounds is not None {lead}
NOTE: These are *default* constraints--on model instances constraints
are taken from the model if set, otherwise the defaults set here are
used

## Parameter._getter {lead}
The getter/setter functions take one or two arguments: The first
argument is always the value itself (either the value returned or the
value being set).  The second argument is optional, but if present
will contain a reference to the model object tied to a parameter (if
it exists)

## Parameter.__init__#if:model is not None {lead}
Only Parameters declared as class-level descriptors require
and ordering ID

## Parameter.__get__#assign:parameter {lead}
All of the Parameter.__init__ work should already have been done for
the class-level descriptor; we can skip that stuff and just copy the
existing __dict__ and then bind to the model instance

## Parameter.__set__#assign:param_unit {lead}
Check that units are compatible with default or units already set

## Parameter.__set__#if:param_unit is None/else/if:not isinstance(value, Quantity)/else/assign:obj._param_metrics[self.name]['orig_unit'] {lead}
We need to make sure we update the unit because the units are
then dropped from the value below.

## Parameter.__set__#if:self._validator is not None {lead}
Call the validator before the setter

## Parameter.__getitem__#if:len(self._model) == 1/assign:value {lead}
Wrap the value in a list so that getitem can work for sensible
indices like [0] and [-1]

## Parameter.__setitem__#assign:oldvalue {lead}
Get the existing value and check whether it even makes sense to
apply this index

## Parameter.__setitem__#if:isinstance(key, slice) {lead}
if n_models == 1:
   # Convert the single-dimension value to a list to allow some slices
   # that would be compatible with a length-1 array like [:] and [0:]
   oldvalue = [oldvalue]

## Parameter.__repr__#for:cons in self.constraints/if:val not in (None, False, (None, None))/assign:args {lead}
Maybe non-obvious, but False is the default for the fixed and
tied constraints

## Parameter.name {doc}
Parameter name

## Parameter.default {doc}
Parameter default value

## Parameter.default#assign:n_models {lead}
Otherwise the model we are providing for has more than one parameter
sets, so ensure that the default is repeated the correct number of
times along the model_set_axis if necessary

## Parameter.default#assign:default~3 {lead}
Now roll the new axis into its correct position if necessary

## Parameter.default#assign:default~4 {lead}
Finally repeat the last newly-added axis to match n_models

## Parameter.default#return {lead}
NOTE: Regardless of what order the last two steps are performed in,
the resulting array will *look* the same, but only if the repeat is
performed last will it result in a *contiguous* array

## Parameter.value~1 {doc}
The unadorned value proxied by this parameter.

## Parameter.unit~1 {doc}

        The unit attached to this parameter, if any.

        On unbound parameters (i.e. parameters accessed through the
        model class, rather than a model instance) this is the required/
        default unit for the parameter.
        

## Parameter.unit~1#if:self._model is None/else/return {lead}
orig_unit may be undefined early on in model instantiation

## Parameter.quantity~1 {doc}

        This parameter, as a :class:`~astropy.units.Quantity` instance.
        

## Parameter.shape {doc}
The shape of this parameter's value array.

## Parameter.shape#if:len(self._model) > 1/assign:model_axis {lead}
If we are dealing with a model *set* the shape is the shape of
the parameter within a single model in the set

## Parameter.shape#if:len(self._model) > 1/if:model_axis < 0/assign:shape {post}
When a model set is initialized, the dimension of the parameters
is increased by model_set_axis+1. To find the shape of a parameter
within a single model the extra dimensions need to be removed first.
The following dimension shows the number of models.
The rest of the shape tuple represents the shape of the parameter
in a single model.

## Parameter.size {doc}
The size of this parameter's value array.

## Parameter.size#return {lead}
TODO: Rather than using self.value this could be determined from the
size of the parameter in _param_metrics

## Parameter.fixed~1 {doc}

        Boolean indicating if the parameter is kept fixed during fitting.
        

## Parameter.fixed~2 {doc}
Fix a parameter

## Parameter.tied~1 {doc}

        Indicates that this parameter is linked to another one.

        A callable which provides the relationship of the two parameters.
        

## Parameter.tied~2 {doc}
Tie a parameter

## Parameter.bounds~1 {doc}
The minimum and maximum values of a parameter as a tuple

## Parameter.bounds~2 {doc}
Set the minimum and maximum values of a parameter from a tuple

## Parameter.min~1 {doc}
A value used as a lower bound when fitting a parameter

## Parameter.min~2 {doc}
Set a minimum value of a parameter

## Parameter.max~1 {doc}
A value used as an upper bound when fitting a parameter

## Parameter.max~2 {doc}
Set a maximum value of a parameter.

## Parameter.validator.validator~1 {lead}
For unbound parameters return the validator setter

## Parameter.validator.validator~2 {lead}
Return the validator method, bound to the Parameter instance with
the name "validator"

## Parameter.copy {doc}

        Make a copy of this `Parameter`, overriding any of its core attributes
        in the process (or an exact copy).

        The arguments to this method are the same as those for the `Parameter`
        initializer.  This simply returns a new `Parameter` instance with any
        or all of the attributes overridden, and so returns the equivalent of:

        .. code:: python

            Parameter(self.name, self.description, ...)

        

## Parameter.copy#for:key, value in kwargs.items()/if:value is None/if:key in ('min', 'max') {lead}
Annoying special cases for min/max where are just aliases for
the components of bounds

## Parameter._raw_value {doc}

        Currently for internal use only.

        Like Parameter.value but does not pass the result through
        Parameter.getter.  By design this should only be used from bound
        parameters.

        This will probably be removed are retweaked at some point in the
        process of rethinking how parameter values are stored/updated.
        

## Parameter._bind {doc}

        Bind the `Parameter` to a specific `Model` instance; don't use this
        directly on *unbound* parameters, i.e. `Parameter` descriptors that
        are defined in class bodies.
        

## Parameter._get_model_value {lead}
TODO: These methods should probably be moved to the Model class, since it
has entirely to do with details of how the model stores parameters.
Parameter should just act as a user front-end to this.

## Parameter._get_model_value {doc}

        This method implements how to retrieve the value of this parameter from
        the model instance.  See also `Parameter._set_model_value`.

        These methods take an explicit model argument rather than using
        self._model so that they can be used from unbound `Parameter`
        instances.
        

## Parameter._get_model_value#if:not hasattr(model, '_parameters')/raise:AttributeError {lead}
The _parameters array hasn't been initialized yet; just translate
this to an AttributeError

## Parameter._get_model_value#assign:param_metrics {lead}
Use the _param_metrics to extract the parameter value from the
_parameters array

## Parameter._set_model_value {doc}

        This method implements how to store the value of a parameter on the
        model instance.

        Currently there is only one storage mechanism (via the ._parameters
        array) but other mechanisms may be desireable, in which case really the
        model class itself should dictate this and *not* `Parameter` itself.
        

## Parameter._set_model_value._update_parameter_value#assign:param_metrics {lead}
TODO: Maybe handle exception on invalid input shape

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
    
