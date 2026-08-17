---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

This module defines base classes for all models.  The base class of all
models is `~astropy.modeling.Model`. `~astropy.modeling.FittableModel` is
the base class for all fittable models. Fittable models can be linear or
nonlinear in a regression analysis sense.

All models provide a `__call__` method which performs the transformation in
a purely mathematical way, i.e. the models are unitless.  Model instances can
represent either a single model, or a "model set" representing multiple copies
of the same type of model, but with potentially different values of the
parameters in each model making up the set.


## ModelDefinitionError {doc}
Used for incorrect models definitions

## _model_oper {doc}

    Returns a function that evaluates a given Python arithmetic operator
    between two models.  The operator should be given as a string, like ``'+'``
    or ``'**'``.

    Any additional keyword arguments passed in are passed to
    `_CompoundModelMeta._from_operator`.
    

## _model_oper#return {lead~1}
Note: Originally this used functools.partial, but that won't work when
used in the class definition of _CompoundModelMeta since
_CompoundModelMeta has not been defined yet.

## _model_oper#return {lead~2}
Perform an arithmetic operation on two models.

## _ModelMeta {doc}

    Metaclass for Model.

    Currently just handles auto-generating the param_names list based on
    Parameter descriptors declared at the class-level of Model subclasses.
    

## _ModelMeta._parameters_ {lead}
Default empty dict for _parameters_, which will be empty on model
classes that don't have any Parameters

## _ModelMeta.__new__#if:'_is_dynamic' not in members {lead}
See the docstring for _is_dynamic above

## _ModelMeta.__init__#call:super().__init__ {lead}
Make sure OrderedDescriptorContainer gets to run before doing
anything else

## _ModelMeta.__init__#if:cls._parameters_/if:hasattr(cls, '_param_names')/assign:cls._param_names {lead}
Slight kludge to support compound models, where
cls.param_names is a property; could be improved with a
little refactoring but fine for now

## _ModelMeta.__repr__ {doc}

        Custom repr for Model subclasses.
        

## _ModelMeta._repr_pretty_ {doc}

        Repr for IPython's pretty printer.

        By default IPython "pretty prints" classes, so we need to implement
        this so that IPython displays the custom repr for Models.
        

## _ModelMeta.__reduce__#if:not cls._is_dynamic/return {lead}
Just return a string specifying where the class can be imported
from

## _ModelMeta.__reduce__#if:not cls._is_dynamic/else/for:key in list(members) {lead}
Delete any ABC-related attributes--these will be restored when
the class is reconstructed:

## _ModelMeta.__reduce__#if:not cls._is_dynamic/else/for:key in ('__init__', '__call__') {lead}
Delete custom __init__ and __call__ if they exist:

## _ModelMeta.name {doc}

        The name of this model class--equivalent to ``cls.__name__``.

        This attribute is provided for symmetry with the `Model.name` attribute
        of model instances.
        

## _ModelMeta._is_concrete {doc}

        A class-level property that determines whether the class is a concrete
        implementation of a Model--i.e. it is not some abstract base class or
        internal implementation detail (i.e. begins with '_').
        

## _ModelMeta.rename#if:hasattr(cls, '__qualname__')/if:new_cls.__module__ == '__main__'/assign:new_cls.__qualname__ {lead}
__main__ is not added to a class's qualified name

## _ModelMeta._create_inverse_property#if:inverse is None or cls.__bases__[0] is object/return {lead}
The latter clause is the prevent the below code from running on
the Model base class, which implements the default getter and
setter for .inverse

## _ModelMeta._create_inverse_property#if:isinstance(inverse, property)/assign:inverse {lead}
We allow the @property decorator to be omitted entirely from
the class definition, though its use should be encouraged for
clarity

## _ModelMeta._create_inverse_property#assign:cls._inverse {lead}
Store the inverse getter internally, then delete the given .inverse
attribute so that cls.inverse resolves to Model.inverse instead

## _ModelMeta._create_bounding_box_property {doc}

        Takes any bounding_box defined on a concrete Model subclass (either
        as a fixed tuple or a property or method) and wraps it in the generic
        getter/setter interface for the bounding_box attribute.
        

## _ModelMeta._create_bounding_box_property#assign:bounding_box {lead}
TODO: Much of this is verbatim from _create_inverse_property--I feel
like there could be a way to generify properties that work this way,
but for the time being that would probably only confuse things more.

## _ModelMeta._create_bounding_box_property#if:not callable(bounding_box)/try {lead}
See if it's a hard-coded bounding_box (as a sequence) and
normalize it

## _ModelMeta._create_bounding_box_property#if:not callable(bounding_box)/else/if:len(sig.parameters) > 1 {lead}
May be a method that only takes 'self' as an argument (like a
property, but the @property decorator was forgotten)
TODO: Maybe warn in the above case?

However, if the method takes additional arguments then this is a
parameterized bounding box and should be callable

## _ModelMeta._create_bounding_box_property#assign:cls._bounding_box {lead}
See the Model.bounding_box getter definition for how this attribute
is used

## _ModelMeta._create_bounding_box_subclass {doc}

        For Models that take optional arguments for defining their bounding
        box, we create a subclass of _BoundingBox with a ``__call__`` method
        that supports those additional arguments.

        Takes the function's Signature as an argument since that is already
        computed in _create_bounding_box_property, so no need to duplicate that
        effort.
        

## _ModelMeta._create_bounding_box_subclass.__call__ {lead}
TODO: Might be convenient if calling the bounding box also
automatically sets the _user_bounding_box.  So that

   >>> model.bounding_box(arg=1)

in addition to returning the computed bbox, also sets it, so that
it's a shortcut for

   >>> model.bounding_box = model.bounding_box(arg=1)

Not sure if that would be non-obvious / confusing though...

## _ModelMeta._create_bounding_box_subclass#for:idx, param in enumerate(sig.parameters.values())/if:idx == 0/continue {lead}
Presumed to be a 'self' argument

## _ModelMeta._handle_special_methods.update_wrapper {lead}
Handle init creation from inputs

## _ModelMeta._handle_special_methods.update_wrapper#assign:wrapper.__module__ {lead}
Set up the new __call__'s metadata attributes as though it were
manually defined in the class definition
A bit like functools.update_wrapper but uses the class instead of
the wrapped function

## _ModelMeta._handle_special_methods.__call__ {lead}
Don't create a custom __call__ for classes that already have one
explicitly defined (this includes the Model base class, and any
other classes that manually override __call__

## _ModelMeta._handle_special_methods.__call__ {doc}
Evaluate this model on the supplied inputs.

## _ModelMeta._handle_special_methods#if:'__call__' not in members and 'inputs' in members and isinstance(members['inputs'], tuple)/assign:inputs {lead}
When called, models can take two optional keyword arguments:

* model_set_axis, which indicates (for multi-dimensional input)
  which axis is used to indicate different models

* equivalencies, a dictionary of equivalencies to be applied to
  the input values, where each key should correspond to one of
  the inputs.

The following code creates the __call__ function with these
two keyword arguments.

## _ModelMeta._handle_special_methods#if:'__call__' not in members and 'inputs' in members and isinstance(members['inputs'], tuple)/call:update_wrapper {lead}
The following makes it look like __call__ was defined in the class

## _ModelMeta._handle_special_methods#if:'__init__' not in members and not inspect.isabstract(cls) and cls._parameters_/if:all(p.default is not None for p in cls._parameters_.values()) {lead}
If *all* the parameters have default values we can make them
keyword arguments; otherwise they must all be positional arguments

## _ModelMeta._handle_special_methods#if:'__init__' not in members and not inspect.isabstract(cls) and cls._parameters_/if:all(p.default is not None for p in cls._parameters_.values())/for:param_name in cls.param_names/if:unit is not None {lead}
If the unit was specified in the parameter but the default
is not a Quantity, attach the unit to the default.

## _ModelMeta.__add__ {lead}
*** Arithmetic operators for creating compound models ***

## _ModelMeta._format_cls_repr {lead}
*** Other utilities ***

## _ModelMeta._format_cls_repr {doc}

        Internal implementation of ``__repr__``.

        This is separated out for ease of use by subclasses that wish to
        override the default ``__repr__`` while keeping the same basic
        formatting.
        

## _ModelMeta._format_cls_repr#assign:parts {lead}
For the sake of familiarity start the output with the standard class
__repr__

## _ModelMeta._format_cls_repr#try/except:Exception/return {lead}
If any of the above formatting fails fall back on the basic repr
(this is particularly useful in debugging)

## Model._inverse {lead}
By default models either use their own inverse property or have no
inverse at all, but users may also assign a custom inverse to a model,
optionally; in that case it is of course up to the user to determine
whether their inverse is *actually* an inverse to the model they assign
it to.

## Model._n_models {lead}
Default n_models attribute, so that __len__ is still defined even when a
model hasn't completed initialization yet

## Model._input_units_strict {lead}
New classes can set this as a boolean value.
It is converted to a dictionary mapping input name to a boolean value.

## Model._input_units_allow_dimensionless {lead}
Allow dimensionless input (and corresponding output). If this is True,
input values to evaluate will gain the units specified in input_units. If
this is a dictionary then it should map input name to a bool to allow
dimensionless numbers for that input.
Only has an effect if input_units is defined.

## Model.input_units_equivalencies {lead}
Default equivalencies to apply to input values. If set, this should be a
dictionary where each key is a string that corresponds to one of the
model inputs. Only has an effect if input_units is defined.

## Model.__init__#call:self._initialize_parameters {lead}
Remaining keyword args are either parameter values or invalid
Parameter values must be passed in as keyword arguments in order to
distinguish them

## Model._initialize_unit_support {doc}

        Convert self._input_units_strict and
        self.input_units_allow_dimensionless to dictionaries
        mapping input name to a boolena value.
        

## Model.input_units_strict~1 {doc}

        Enforce strict units on inputs to evaluate. If this is set to True,
        input values to evaluate will be in the exact units specified by
        input_units. If the input quantities are convertible to input_units,
        they are converted. If this is a dictionary then it should map input
        name to a bool to set strict input units for that parameter.
        

## Model.input_units_allow_dimensionless~1 {doc}

        Allow dimensionless input (and corresponding output). If this is True,
        input values to evaluate will gain the units specified in input_units. If
        this is a dictionary then it should map input name to a bool to allow
        dimensionless numbers for that input.
        Only has an effect if input_units is defined.
        

## Model.__call__ {doc}

        Evaluate this model using the given input(s) and the parameter values
        that were specified when the model was instantiated.
        

## Model.__call__#assign:inputs_are_quantity {lead}
Check whether any of the inputs are quantities

## Model.__call__#if:with_bbox/if:self.n_inputs > 1 and bbox is not None/assign:bbox {lead}
bounding_box is in python order - convert it to the order of the inputs

## Model.__call__#if:with_bbox/if:bbox is None/else/assign:nan_ind {lead}
indices where input is outside the bbox
have a value of 1 in ``nan_ind``

## Model.__call__#if:with_bbox/if:bbox is None/else/for:ind, inp in enumerate(inputs)/assign:axis_ind~1 {lead}
Pass an ``out`` array so that ``axis_ind`` is array for scalars as well.

## Model.__call__#if:with_bbox/if:bbox is None/else/assign:valid_ind {lead}
get an array with indices of valid inputs

## Model.__call__#if:with_bbox/if:bbox is None/else/assign:args {lead}
inputs holds only inputs within the bbox

## Model.__call__#if:with_bbox/if:bbox is None/else/for:input in inputs/if:not input.shape/if:nan_ind {lead}
shape is ()

## Model.__call__#if:with_bbox/if:bbox is None/else/assign:result {lead}
combine the valid results with the ``fill_value`` values
outside the bbox

## Model.__call__#if:with_bbox/if:bbox is None/else/for:ind, r in enumerate(valid_result)/if:not result[ind].shape/assign:result[ind] {lead}
shape is ()

## Model.__call__#if:with_bbox/if:bbox is None/else/if:self.n_outputs == 1~2 {lead}
format output

## Model.__add__ {lead}
*** Arithmetic operators for creating compound models ***

## Model.name~1#decorator:property {lead}
*** Properties ***

## Model.name~1 {doc}
User-provided name for this model instance.

## Model.name~2 {doc}
Assign a (new) name to this model.

## Model.n_inputs {doc}

        The number of inputs to this model.

        Equivalent to ``len(model.inputs)``.
        

## Model.n_outputs {doc}

        The number of outputs from this model.

        Equivalent to ``len(model.outputs)``.
        

## Model.model_set_axis {doc}

        The index of the model set axis--that is the axis of a parameter array
        that pertains to which model a parameter value pertains to--as
        specified when the model was initialized.

        See the documentation on `Model Sets
        <http://docs.astropy.org/en/stable/modeling/models.html#model-sets>`_
        for more details.
        

## Model.param_sets {doc}

        Return parameters as a pset.

        This is a list with one item per parameter set, which is an array of
        that parameter's values across all parameter sets, with the last axis
        associated with the parameter set.
        

## Model.parameters~1 {doc}

        A flattened array of all parameter values in all parameter sets.

        Fittable parameters maintain this list and fitters modify it.
        

## Model.parameters~1#if:not self.param_names {lead}
Currently the sequence of a model's parameters must be contiguous
within the _parameters array (which may be a view of a larger array,
for example when taking a sub-expression of a compound model), so
the assumption here is reliable:

## Model.parameters~1#if:not self.param_names/return {lead}
Trivial, but not unheard of

## Model.parameters~2 {doc}

        Assigning to this attribute updates the parameters array rather than
        replacing it.
        

## Model.fixed {doc}

        A `dict` mapping parameter names to their fixed constraint.
        

## Model.tied {doc}

        A `dict` mapping parameter names to their tied constraint.
        

## Model.bounds {doc}

        A `dict` mapping parameter names to their upper and lower bounds as
        ``(min, max)`` tuples.
        

## Model.eqcons {doc}
List of parameter equality constraints.

## Model.ineqcons {doc}
List of parameter inequality constraints.

## Model.inverse~1 {doc}

        Returns a new `~astropy.modeling.Model` instance which performs the
        inverse transform, if an analytic inverse is defined for this model.

        Even on models that don't have an inverse defined, this property can be
        set with a manually-defined inverse, such a pre-computed or
        experimentally determined inverse (often given as a
        `~astropy.modeling.polynomial.PolynomialModel`, but not by
        requirement).

        A custom inverse can be deleted with ``del model.inverse``.  In this
        case the model's inverse is reset to its default, if a default exists
        (otherwise the default is to raise `NotImplementedError`).

        Note to authors of `~astropy.modeling.Model` subclasses:  To define an
        inverse for a model simply override this property to return the
        appropriate model representing the inverse.  The machinery that will
        make the inverse manually-overridable is added automatically by the
        base class.
        

## Model.inverse~3 {doc}

        Resets the model's inverse to its default (if one exists, otherwise
        the model will have no inverse).
        

## Model.has_user_inverse {doc}

        A flag indicating whether or not a custom inverse model has been
        assigned to this model by a user, via assignment to ``model.inverse``.
        

## Model.bounding_box~1#if:self._user_bounding_box is not None/elif:isinstance(self._bounding_box, _BoundingBox)/return {lead}
This typically implies a hard-coded bounding box.  This will
probably be rare, but it is an option

## Model.bounding_box~1#if:self._user_bounding_box is not None/else/assign:bounding_box {lead}
The only other allowed possibility is that it's a _BoundingBox
subclass, so we call it with its default arguments and return an
instance of it (that can be called to recompute the bounding box
with any optional parameters)
(In other words, in this case self._bounding_box is a *class*)

## Model.bounding_box~2 {doc}

        Assigns the bounding box limits.
        

## Model.bounding_box~2#if:bounding_box is None/assign:bounding_box {lead}
We use this to explicitly set an unimplemented bounding box (as
opposed to no user bounding box defined)

## Model.has_user_bounding_box {doc}

        A flag indicating whether or not a custom bounding_box has been
        assigned to this model by a user, via assignment to
        ``model.bounding_box``.
        

## Model.separable {doc}
 A flag indicating whether a model is separable.

## Model.without_units_for_data {lead}
*** Public methods ***

## Model.without_units_for_data {doc}

        Return an instance of the model for which the parameter values have been
        converted to the right units for the data, then the units have been
        stripped away.

        The input and output Quantity objects should be given as keyword
        arguments.

        Notes
        -----

        This method is needed in order to be able to fit models with units in
        the parameters, since we need to temporarily strip away the units from
        the model during the fitting (which might be done by e.g. scipy
        functions).

        The units that the parameters should be converted to are not necessarily
        the units of the input data, but are derived from them. Model subclasses
        that want fitting to work in the presence of quantities need to define a
        _parameter_units_for_data_units method that takes the input and output
        units (as two dictionaries) and returns a dictionary giving the target
        units for each parameter.
        

## Model.with_units_from_data {doc}

        Return an instance of the model which has units for which the parameter
        values are compatible with the data units specified.

        The input and output Quantity objects should be given as keyword
        arguments.

        Notes
        -----

        This method is needed in order to be able to fit models with units in
        the parameters, since we need to temporarily strip away the units from
        the model during the fitting (which might be done by e.g. scipy
        functions).

        The units that the parameters will gain are not necessarily the units of
        the input data, but are derived from them. Model subclasses that want
        fitting to work in the presence of quantities need to define a
        _parameter_units_for_data_units method that takes the input and output
        units (as two dictionaries) and returns a dictionary giving the target
        units for each parameter.
        

## Model.with_units_from_data#for:name, unit in parameter_units.items() {lead}
We are adding units to parameters that already have a value, but we
don't want to convert the parameter, just add the unit directly, hence
the call to _set_unit.

## Model._has_units#for:param in self.param_names {lead}
Returns True if any of the parameters have units

## Model._supports_unit_fitting#return {lead}
If the model has a '_parameter_units_for_data_units' method, this
indicates that we have enough information to strip the units away
and add them back after fitting, when fitting quantities

## Model.evaluate {doc}
Evaluate the model on some input variables.

## Model.sum_of_implicit_terms {doc}

        Evaluate the sum of any implicit model terms on some input variables.
        This includes any fixed terms used in evaluating a linear model that
        do not have corresponding parameters exposed to the user. The
        prototypical case is `astropy.modeling.functional_models.Shift`, which
        corresponds to a function y = a + bx, where b=1 is intrinsically fixed
        by the type of model, such that sum_of_implicit_terms(x) == x. This
        method is needed by linear fitters to correct the dependent variable
        for the implicit term(s) when solving for the remaining terms
        (ie. a = y - bx).
        

## Model.render {doc}

        Evaluate a model at fixed positions, respecting the ``bounding_box``.

        The key difference relative to evaluating the model directly is that
        this method is limited to a bounding box if the `Model.bounding_box`
        attribute is set.

        Parameters
        ----------
        out : `numpy.ndarray`, optional
            An array that the evaluated model will be added to.  If this is not
            given (or given as ``None``), a new array will be created.
        coords : array-like, optional
            An array to be used to translate from the model's input coordinates
            to the ``out`` array. It should have the property that
            ``self(coords)`` yields the same shape as ``out``.  If ``out`` is
            not specified, ``coords`` will be used to determine the shape of the
            returned array. If this is not provided (or None), the model will be
            evaluated on a grid determined by `Model.bounding_box`.

        Returns
        -------
        out : `numpy.ndarray`
            The model added to ``out`` if  ``out`` is not ``None``, or else a
            new array from evaluating the model over ``coords``.
            If ``out`` and ``coords`` are both `None`, the returned array is
            limited to the `Model.bounding_box` limits. If
            `Model.bounding_box` is `None`, ``arr`` or ``coords`` must be passed.

        Raises
        ------
        ValueError
            If ``coords`` are not given and the the `Model.bounding_box` of this
            model is not set.

        Examples
        --------
        :ref:`bounding-boxes`
        

## Model.render#if:ndim == 1 {lead}
for consistent indexing

## Model.render#if:coords is not None/assert:len(coords) == ndim {lead}
Check dimensions match out and model

## Model.render#if:bbox is not None/assign:pd {lead}
assures position is at center pixel, important when using add_array

## Model.input_units~1 {doc}

        This property is used to indicate what units or sets of units the
        evaluate method expects, and returns a dictionary mapping inputs to
        units (or `None` if any units are accepted).

        Model sub-classes can also use function annotations in evaluate to
        indicate valid input units, in which case this property should
        not be overriden since it will return the input units based on the
        annotations.
        

## Model.input_units~1#if:hasattr(self, '_input_units')/elif:hasattr(self.evaluate, '__annotations__')/if:annotations/return {lead}
If there are not annotations for all inputs this will error.

## Model.input_units~1#if:hasattr(self, '_input_units')/else/return {lead}
None means any unit is accepted

## Model.return_units~1 {doc}

        This property is used to indicate what units or sets of units the output
        of evaluate should be in, and returns a dictionary mapping outputs to
        units (or `None` if any units are accepted).

        Model sub-classes can also use function annotations in evaluate to
        indicate valid output units, in which case this property should not be
        overriden since it will return the return units based on the
        annotations.
        

## Model.return_units~1#if:hasattr(self, '_return_units')/else/return {lead}
None means any unit is accepted

## Model.prepare_inputs {doc}

        This method is used in `~astropy.modeling.Model.__call__` to ensure
        that all the inputs to the model can be broadcast into compatible
        shapes (if one or both of them are input as arrays), particularly if
        there are more than one parameter sets. This also makes sure that (if
        applicable) the units of the input will be compatible with the evaluate
        method.
        

## Model.prepare_inputs#if:model_set_axis is None {lead}
When we instantiate the model class, we make sure that __call__ can
take the following two keyword arguments: model_set_axis and
equivalencies.

## Model.prepare_inputs#if:model_set_axis is None/assign:model_set_axis {lead}
By default the model_set_axis for the input is assumed to be the
same as that for the parameters the model was defined with
TODO: Ensure that negative model_set_axis arguments are respected

## Model.prepare_inputs#if:n_models == 1 {lead}
The input formatting required for single models versus a multiple
model set are different enough that they've been split into separate
subroutines

## Model._validate_input_units#assign:name {post}
Check that the units are correct, if applicable

## Model._validate_input_units#if:self.input_units is not None/assign:input_units_equivalencies {lead}
We combine any instance-level input equivalencies with user
specified ones at call-time.

## Model._validate_input_units#if:self.input_units is not None/for:i in range(len(inputs)) {lead}
We now iterate over the different inputs and make sure that their
units are consistent with those specified in input_units.

## Model._validate_input_units#if:self.input_units is not None/for:i in range(len(inputs))/if:isinstance(inputs[i], Quantity)/if:inputs[i].unit.is_equivalent(input_unit, equivalencies=input_units_equivalencies[input_name]) {lead}
We check for consistency of the units with input_units,
taking into account any equivalencies

## Model._validate_input_units#if:self.input_units is not None/for:i in range(len(inputs))/if:isinstance(inputs[i], Quantity)/if:inputs[i].unit.is_equivalent(input_unit, equivalencies=input_units_equivalencies[input_name])/if:len(input_units_equivalencies) > 0 or self.input_units_strict[input_name] {lead}
If equivalencies have been specified, we need to
convert the input to the input units - this is because
some equivalencies are non-linear, and we need to be
sure that we evaluate the model in its own frame
of reference. If input_units_strict is set, we also
need to convert to the input units.

## Model._validate_input_units#if:self.input_units is not None/for:i in range(len(inputs))/if:isinstance(inputs[i], Quantity)/if:inputs[i].unit.is_equivalent(input_unit, equivalencies=input_units_equivalencies[input_name])/else/if:input_unit is dimensionless_unscaled {lead}
We consider the following two cases separately so as
to be able to raise more appropriate/nicer exceptions

## Model._validate_input_units#if:self.input_units is not None/for:i in range(len(inputs))/if:isinstance(inputs[i], Quantity)/else/if:not self.input_units_allow_dimensionless[input_name] and input_unit is not dimensionless_unscaled and input_unit is not None {lead}
If we allow dimensionless input, we add the units to the
input values without conversion, otherwise we raise an
exception.

## Model._process_output_units#if:self.return_units and inputs_are_quantity/if:self.n_outputs == 1 and not isiterable(self.return_units) {lead}
We allow a non-iterable unit only if there is one output

## Model.copy {doc}

        Return a copy of this model.

        Uses a deep copy so that all model attributes, including parameter
        values, are copied as well.
        

## Model.deepcopy {doc}

        Return a deep copy of this model.

        

## Model.rename {doc}

        Return a copy of this model with a new name.
        

## Model.n_submodels {doc}

        Return the number of components in a single model, which is
        obviously 1.
        

## Model._from_existing#decorator:sharedmethod {lead}
*** Internal methods ***

## Model._from_existing {doc}

        Creates a new instance of ``cls`` that shares its underlying parameter
        values with an existing model instance given by ``existing``.

        This is used primarily by compound models to return a view of an
        individual component of a compound model.  ``param_names`` should be
        the names of the parameters in the *existing* model to use as the
        parameters in this new model.  Its length should equal the number of
        parameters this model takes, so that it can map parameters on the
        existing model to parameters on this model one-to-one.
        

## Model._from_existing#if:isinstance(self, type) {lead}
Basically this is an alternative __init__

## Model._from_existing#if:isinstance(self, type)/assign:needs_initialization {lead}
self is a class, not an instance

## Model._from_existing#assign:constraints {lead}
This is basically an alternative _initialize_constraints

## Model._from_existing#for:param_a, param_b in aliases.items()/assign:self._param_metrics[param_a] {lead}
Take the param metrics info for the giving parameters in the
existing model, and hand them to the appropriate parameters in
the new model

## Model._initialize_constraints {doc}

        Pop parameter constraint values off the keyword arguments passed to
        `Model.__init__` and store them in private instance attributes.
        

## Model._initialize_constraints#if:hasattr(self, '_constraints')/return {lead}
Skip constraint initialization if it has already been handled via
an alternate initialization

## Model._initialize_constraints#for:constraint in self.parameter_constraints {lead}
Pop any constraints off the keyword arguments

## Model._initialize_constraints#for:constraint in self.parameter_constraints/for:param_name in self.param_names {lead}
Update with default parameter constraints

## Model._initialize_constraints#for:constraint in self.parameter_constraints/for:param_name in self.param_names/assign:value {lead}
Parameters don't have all constraint types

## Model._initialize_parameters {doc}

        Initialize the _parameters array that stores raw parameter values for
        all parameter sets for use with vectorized fitting algorithms; on
        FittableModels the _param_name attributes actually just reference
        slices of this array.
        

## Model._initialize_parameters#if:hasattr(self, '_parameters')/return {lead}
Skip parameter initialization if it has already been handled via
an alternate initialization

## Model._initialize_parameters#if:model_set_axis is None/if:n_models is not None and n_models > 1/assign:model_set_axis {lead}
Default to zero

## Model._initialize_parameters#if:model_set_axis is None/if:n_models is not None and n_models > 1/else/assign:model_set_axis {lead}
Otherwise disable

## Model._initialize_parameters#assign:params {lead}
Process positional arguments by matching them up with the
corresponding parameters in self.param_names--if any also appear as
keyword arguments this presents a conflict

## Model._initialize_parameters#for:idx, arg in enumerate(args)/if:arg is None/continue {lead}
A value of None implies using the default value, if exists

## Model._initialize_parameters#for:idx, arg in enumerate(args)/assign:params[self.param_names[idx]] {lead}
We use quantity_asanyarray here instead of np.asanyarray because
if any of the arguments are quantities, we need to return a
Quantity object not a plain Numpy array.

## Model._initialize_parameters#for:param_name in self.param_names {lead}
At this point the only remaining keyword arguments should be
parameter names; any others are in error.

## Model._initialize_parameters#for:param_name in self.param_names/if:param_name in kwargs/assign:params[param_name] {lead}
We use quantity_asanyarray here instead of np.asanyarray because
if any of the arguments are quantities, we need to return a
Quantity object not a plain Numpy array.

## Model._initialize_parameters#if:kwargs/for:kwarg in kwargs {lead}
If any keyword arguments were left over at this point they are
invalid--the base class should only be passed the parameter
values, constraints, and param_dim

## Model._initialize_parameters#if:kwargs/for:kwarg in kwargs/raise:TypeError {lead}
Just raise an error on the first unrecognized argument

## Model._initialize_parameters#if:model_set_axis is not False and n_models != 1 and params {lead}
Determine the number of model sets: If the model_set_axis is
None then there is just one parameter set; otherwise it is determined
by the size of that axis on the first parameter--if the other
parameters don't have the right number of axes or the sizes of their
model_set_axis don't match an error is raised

## Model._initialize_parameters#if:model_set_axis is not False and n_models != 1 and params/for:name, value in params.items()/if:n_models is None/assign:n_models {lead}
Use the dimensions of the first parameter to determine
the number of model sets

## Model._initialize_parameter_values#assign:param_metrics {lead}
self._param_metrics should have been initialized in
self._initialize_parameters

## Model._initialize_parameter_values#for:name in self.param_names/if:params.get(name) is None/if:default is None/raise:TypeError {lead}
No value was supplied for the parameter and the
parameter does not have a default, therefore the model
is underspecified

## Model._initialize_parameter_values#for:name, value in params.items() {lead}
Now set the parameter values (this will also fill
self._parameters)
TODO: This is a bit ugly, but easier to deal with than how this was
done previously.  There's still lots of opportunity for refactoring
though, in particular once we move the _get/set_model_value methods
out of Parameter and into Model (renaming them
_get/set_parameter_value)

## Model._initialize_parameter_values#for:name, value in params.items()/assign:param_descr {lead}
value here may be a Quantity object.

## Model._initialize_parameter_values#for:name in params {lead}
Finally validate all the parameters; we do this last so that
validators that depend on one of the other parameters' values will
work

## Model._check_param_broadcast {doc}

        This subroutine checks that all parameter arrays can be broadcast
        against each other, and determines the shapes parameters must have in
        order to broadcast correctly.

        If model_set_axis is None this merely checks that the parameters
        broadcast and returns an empty dict if so.  This mode is only used for
        single model sets.
        

## Model._check_param_broadcast#for:name in self.param_names/if:name not in params {lead}
Previously this just used iteritems(params), but we loop over all
param_names instead just to ensure some determinism in the
ordering behavior

## Model._check_param_broadcast#for:name in self.param_names/assign:param_shape {lead}
We've already checked that each parameter array is compatible in
the model_set_axis dimension, but now we need to check the
dimensions excluding that axis
Split the array dimensions into the axes before model_set_axis
and after model_set_axis

## Model._check_param_broadcast#for:name in self.param_names/if:max_ndim is not None and param_ndim < max_ndim/assign:new_axes {lead}
All arrays have the same number of dimensions up to the
model_set_axis dimension, but after that they may have a
different number of trailing axes.  The number of trailing
axes must be extended for mutual compatibility.  For example
if max_ndim = 3 and model_set_axis = 0, an array with the
shape (2, 2) must be extended to (2, 1, 2).  However, an
array with shape (2,) is extended to (2, 1).

## Model._check_param_broadcast#for:name in self.param_names/if:max_ndim is not None and param_ndim < max_ndim/if:model_set_axis < 0/assign:broadcast_shape {lead}
Just need to prepend axes to make up the difference

## Model._check_param_broadcast#try {lead}
Now check mutual broadcastability of all shapes

## Model._param_sets {doc}

        Implementation of the Model.param_sets property.

        This internal implementation has a ``raw`` argument which controls
        whether or not to return the raw parameter values (i.e. the values that
        are actually stored in the ._parameters array, as opposed to the values
        displayed to users.  In most cases these are one in the same but there
        are currently a few exceptions.

        Note: This is notably an overcomplicated device and may be removed
        entirely in the near future.
        

## Model._param_sets#for:name in self.param_names/if:len(self) == 1/assign:value {lead}
Add a single param set axis to the parameter's value (thus
converting scalars to shape (1,) array values) for
consistency

## Model._param_sets#if:len(set(shapes)) != 1 or units/assign:psets {lead}
If the parameters are not all the same shape, converting to an
array is going to produce an object array
However the way Numpy creates object arrays is tricky in that it
will recurse into array objects in the list and break them up
into separate objects.  Doing things this way ensures a 1-D
object array the elements of which are the individual parameter
arrays.  There's not much reason to do this over returning a list
except for consistency

## Model._param_sets#return {lead}
TODO: Returning an array from this method may be entirely pointless
for internal use--perhaps only the external param_sets method should
return an array (and just for backwards compat--I would prefer to
maybe deprecate that method)

## Model._format_repr {doc}

        Internal implementation of ``__repr__``.

        This is separated out for ease of use by subclasses that wish to
        override the default ``__repr__`` while keeping the same basic
        formatting.
        

## Model._format_repr#assign:parts {lead}
TODO: I think this could be reworked to preset model sets better

## Model._format_str {doc}

        Internal implementation of ``__str__``.

        This is separated out for ease of use by subclasses that wish to
        override the default ``__str__`` while keeping the same basic
        formatting.
        

## Model._format_str#if:columns/for:name in self.param_names {lead}
Set units on the columns

## FittableModel {doc}

    Base class for models that can be fitted using the built-in fitting
    algorithms.
    

## FittableModel.fit_deriv {lead}
derivative with respect to parameters

## FittableModel.col_fit_deriv {lead}
Flag that indicates if the model derivatives with respect to parameters
are given in columns or rows

## Fittable1DModel {doc}

    Base class for one-dimensional fittable models.

    This class provides an easier interface to defining new models.
    Examples can be found in `astropy.modeling.functional_models`.
    

## Fittable2DModel {doc}

    Base class for two-dimensional fittable models.

    This class provides an easier interface to defining new models.
    Examples can be found in `astropy.modeling.functional_models`.
    

## _make_arithmetic_operator.op {lead}
We don't bother with tuple unpacking here for efficiency's sake, but for
documentation purposes:

    f_eval, f_n_inputs, f_n_outputs = f

and similarly for g

## _composition_operator#return {lead}
We don't bother with tuple unpacking here for efficiency's sake, but for
documentation purposes:

    f_eval, f_n_inputs, f_n_outputs = f

and similarly for g

## _join_operator#return {lead}
We don't bother with tuple unpacking here for efficiency's sake, but for
documentation purposes:

    f_eval, f_n_inputs, f_n_outputs = f

and similarly for g

## BINARY_OPERATORS {lead}
TODO: Support a couple unary operators--at least negation?

## _CompoundModelMeta._param_map {lead}
_param_map is a mapping of the compound model's generated param names to
the parameters of submodels they are associated with.  The values in this
mapping are (idx, name) tuples were idx is the index of the submodel this
parameter is associated with, and name is the same parameter's name on
the submodel
In principle this will allow compound models to give entirely new names
to parameters that don't have to be the same as their original names on
the submodels, but right now that isn't taken advantage of

## _CompoundModelMeta._slice_offset {post}
When taking slices of a compound model, this keeps track of how offset
the first model in the slice is from the first model in the original
compound model it was taken from

## _CompoundModelMeta._param_map_inverse {lead}
This just inverts _param_map, swapping keys with values.  This is also
useful to have.

## _CompoundModelMeta.__getattr__#if:cls._tree is not None and attr in cls.param_names {lead}
Make sure the _tree attribute is set; otherwise we are not looking up
an attribute on a concrete compound model class and should just raise
the AttributeError

## _CompoundModelMeta.__repr__#if:cls._tree is None/return {lead}
This case is mostly for debugging purposes

## _CompoundModelMeta.__dir__ {doc}

        Returns a list of attributes defined on a compound model, including
        all of its parameters.
        

## _CompoundModelMeta.__reduce__#if:isinstance(rv, tuple)/with:suppress(KeyError) {lead}
Delete _evaluate from the members dict

## _CompoundModelMeta.evaluate {lead}
TODO: Maybe we could use make_function_with_signature for evaluate, but
it's probably not worth it (and I'm not sure what the limit is on number
of function arguments/local variables but we could break that limit for
complicated compound models...

## _CompoundModelMeta._from_operator#decorator:classmethod {lead}
TODO: This supports creating a new compound model from two existing
compound models (or normal models) and a single operator.  However, it
ought also to be possible to create a new model from an *entire*
expression, represented as a sequence of operators and their operands (or
an exiting ExpressionTree) and build that into a compound model without
creating an intermediate _CompoundModel class for every single operator
in the expression.  This will prove to be a useful optimization in many
cases

## _CompoundModelMeta._from_operator {doc}

        Given a Python operator (represented by a string, such as ``'+'``
        or ``'*'``, and two model classes or instances, return a new compound
        model that evaluates the given operator on the outputs of the left and
        right input models.

        If either of the input models are a model *class* (i.e. a subclass of
        `~astropy.modeling.Model`) then the returned model is a new subclass of
        `~astropy.modeling.Model` that may be instantiated with any parameter
        values.  If both input models are *instances* of a model, a new class
        is still created, but this method returns an *instance* of that class,
        taking the parameter values from the parameters of the input model
        instances.

        If given, the ``additional_members`` `dict` may provide additional
        class members that should be added to the generated
        `~astropy.modeling.Model` subclass. Some members that are generated by
        this method should not be provided by ``additional_members``. These
        include ``_tree``, ``inputs``, ``outputs``, ``linear``,
        ``standard_broadcasting``, and ``__module__`. This is currently for
        internal use only.
        

## _CompoundModelMeta._from_operator#assign:children {lead}
Note, currently this only supports binary operators, but could be
easily extended to support unary operators (namely '-') if/when
needed

## _CompoundModelMeta._from_operator#if:operator in ('|', '+', '-')/else/assign:linear {lead}
Which is not to say it is *definitely* not linear but it would be
trickier to determine

## _CompoundModelMeta._from_operator#assign:members {lead}
Note: If any other members are added here, make sure to mention them
in the docstring of this method.

## _CompoundModelMeta._from_operator#call:members.update/arg:{ '_tree': tree, '_is_dynamic': True, 'inputs': inputs, 'outputs': outputs, 'linear': linear, 'standard_broadcasting': standard_broadcasting, '__module__': str(modname)}/key:_is_dynamic {trail}
See docs for _ModelMeta._is_dynamic

## _CompoundModelMeta._from_operator#if:isinstance(left, Model) and isinstance(right, Model)/assign:instance {lead}
Both models used in the operator were already instantiated models,
not model *classes*.  As such it's not particularly useful to return
the class itself, but to instead produce a new instance:

## _CompoundModelMeta._from_operator#if:isinstance(left, Model) and isinstance(right, Model)/assign:instance._user_inverse {lead}
Workaround for https://github.com/astropy/astropy/issues/3542
TODO: Any effort to restructure the tree-like data structure for
compound models should try to obviate this workaround--if
intermediate compound models are stored in the tree as well then
we can immediately check for custom inverses on sub-models when
computing the inverse

## _CompoundModelMeta._from_operator#return {lead}
Otherwise return the new uninstantiated class itself

## _CompoundModelMeta._check_inputs_and_outputs#if:operator == '|' {lead}
TODO: These aren't the full rules for handling inputs and outputs, but
this will handle most basic cases correctly

## _CompoundModelMeta._check_inputs_and_outputs#if:operator == '|'/else/assign:inputs {lead}
Without loss of generality

## _CompoundModelMeta._make_user_inverse {doc}

        Generates an inverse `Model` for this `_CompoundModel` when either
        model in the operation has a *custom inverse* that was manually
        assigned by the user.

        If either model has a custom inverse, and in particular if another
        `_CompoundModel` has a custom inverse, then none of that model's
        sub-models should be considered at all when computing the inverse.
        So in that case we just compute the inverse ahead of time and set
        it as the new compound model's custom inverse.

        Note, this use case only applies when combining model instances,
        since model classes don't currently have a notion of a "custom
        inverse" (though it could probably be supported by overriding the
        class's inverse property).

        TODO: Consider fixing things so the aforementioned class-based case
        works as well.  However, for the present purposes this is good enough.
        

## _CompoundModelMeta._make_user_inverse#if:not (operator in ('&', '|') and (left._user_inverse or right._user_inverse))/return {lead}
These are the only operators that support an inverse right now

## _CompoundModelMeta._make_user_inverse#try/except:NotImplementedError/return {lead}
If either inverse is undefined then just return False; this
means the normal _CompoundModel.inverse routine will fail
naturally anyways, since it requires all sub-models to have
an inverse defined

## _CompoundModelMeta._get_submodels {lead}
TODO: Perhaps, just perhaps, the post-order (or ???-order) ordering of
leaf nodes is something the ExpressionTree class itself could just know

## _CompoundModelMeta._get_submodels#if:cls._submodels is not None {lead}
Would make this a lazyproperty but those don't currently work with
type objects

## _CompoundModelMeta._init_param_descriptors#for:param_name in cls.param_names {lead}
Accessing cls.param_names will implicitly call _init_param_names if
needed and thus also set up the _param_map; I'm not crazy about that
design but it stands for now

## _CompoundModelMeta._init_param_descriptors#for:param_name in cls.param_names/if:isinstance(submodel, Model)/assign:default {lead}
Take the parameter's default from the model's value for that
parameter

## _CompoundModelMeta._init_param_descriptors#for:param_name in cls.param_names/assign:constraints {lead}
Copy constraints

## _CompoundModelMeta._init_param_descriptors#for:param_name in cls.param_names/assign:new_param {lead}
Note: Parameter.copy() returns a new unbound Parameter, never
a bound Parameter even if submodel is a Model instance (as
opposed to a Model subclass)

## _CompoundModelMeta._init_param_names {doc}

        This subroutine is solely for setting up the ``param_names`` attribute
        itself.

        See ``_init_param_descriptors`` for the full parameter setup.
        

## _CompoundModelMeta._init_param_names#assign:names {lead}
Currently this skips over Model *instances* in the expression tree;
basically these are treated as constants and do not add
fittable/tunable parameters to the compound model.
TODO: I'm not 100% happy with this design, and maybe we need some
interface for distinguishing fittable/settable parameters with
*constant* parameters (which would be distinct from parameters with
fixed constraints since they're permanently locked in place). But I'm
not sure if this is really the best way to treat the issue.

## _CompoundModelMeta._init_param_names#assign:param_suffix {lead}
Start counting the suffix indices to put on parameter names from the
slice_offset.  Usually this will just be zero, but for compound
models that were sliced from another compound model this may be > 0

## _CompoundModelMeta._init_param_names#for:idx, model in enumerate(cls._get_submodels())/if:not model.param_names/continue {lead}
Skip models that don't have parameters in the numbering
TODO: Reevaluate this if it turns out to be confusing, though
parameter-less models are not very common in practice (there
are a few projections that don't take parameters)

## _CompoundModelMeta._init_param_names#for:idx, model in enumerate(cls._get_submodels())/for:param_name in model.param_names/assign:name {lead}
This is sort of heuristic, but we want to check that
model.param_name *actually* returns a Parameter descriptor,
and that the model isn't some inconsistent type that happens
to have a param_names attribute but does not actually
implement settable parameters.
In the future we can probably remove this check, but this is
here specifically to support the legacy compat
_CompositeModel which can be considered a pathological case
in the context of the new framework
if not isinstance(getattr(model, param_name, None),
                 Parameter):
   break

## _CompoundModelMeta._format_expression#return {lead}
TODO: At some point might be useful to make a public version of this,
albeit with more formatting options

## _CompoundModelMeta._normalize_index {doc}

        Converts an index given to __getitem__ to either an integer, or
        a slice with integer start and stop values.

        If the length of the slice is exactly 1 this converts the index to a
        simple integer lookup.

        Negative integers are converted to positive integers.
        

## _CompoundModelMeta._normalize_index.check_for_negative_index#if:index < 0/if:new_index < 0/raise:IndexError {lead}
If still < 0 then this is an invalid index

## _CompoundModelMeta._normalize_index#if:isinstance(index, str)/elif:isinstance(index, slice)/if:index.step not in (1, None)/raise:ValueError {lead}
In principle it could be but I can scarcely imagine a case
where it would be useful.  If someone can think of one then
we can enable it.

## _CompoundModelMeta._get_slice {doc}

        Return a new model build from a sub-expression of the expression
        represented by this model.

        Right now this is highly inefficient, as it creates a new temporary
        model for each operator that appears in the sub-expression.  It would
        be better if this just built a new expression tree, and the new model
        instantiated directly from that tree.

        Once tree -> model instantiation is possible this should be fixed to
        use that instead.
        

## _CompoundModelMeta._model_evaluate_getter.evaluate_wrapper {lead}
If model is not an instance, we need to instantiate it to make sure
that we can call _validate_input_units (since e.g. input_units can
be an instance property).

## _CompoundModelMeta._model_evaluate_getter.f~2 {lead}
Where previously model was a class, now make an instance

## _CompoundModel._generate_input_output_units_dict {doc}

        This method is used to transform dict or bool settings from
        submodels into a single dictionary for the composite model,
        taking into account renaming of input parameters.
        

## _CompoundModel._generate_input_output_units_dict#if:d {trail}
Note that if d is empty, we just return None

## _CompoundModel.__getattr__#assign:value {lead}
This __getattr__ is necessary, because _CompoundModelMeta creates
Parameter descriptors *lazily*--they do not exist in the class
__dict__ until one of them has been accessed.
However, this is at odds with how Python looks up descriptors (see
(https://docs.python.org/3/reference/datamodel.html#invoking-descriptors)
which is to look directly in the class __dict__
This workaround allows descriptors to work correctly when they are
not initially found in the class __dict__

## _CompoundModel.__getattr__#if:hasattr(value, '__get__')/assign:value {lead}
Object is a descriptor, so we should really return the result of
its __get__

## _CompoundModel.inverse#decorator:property {lead}
TODO: The way this works is highly inefficient--the inverse is created by
making a new model for each operator in the compound model, which could
potentially mean creating a large number of temporary throwaway model
classes.  This can definitely be optimized in the future by implementing
a way to construct a single model class from an existing tree

## _CompoundModel.inverse#assign:operators['|'] {lead}
Reverse the order of compositions

## _CompoundModel.inverse.getter#try/return {lead}
By indexing on self[] this will return an instance of the
model, with all the appropriate parameters set, which is
currently required to return an inverse

## _CompoundModel.deepcopy {doc}

        Return a deep copy of a compound model.
        

## _custom_model_wrapper {doc}

    Internal implementation `custom_model`.

    When `custom_model` is called as a function its arguments are passed to
    this function, and the result of this function is returned.

    When `custom_model` is used as a decorator a partial evaluation of this
    function is returned by `custom_model`.
    

## _custom_model_wrapper#if:inputs {lead}
TODO: Maybe have a clever scheme for default output name?

## render_model {doc}

    Evaluates a model on an input array. Evaluation is limited to
    a bounding box if the `Model.bounding_box` attribute is set.

    Parameters
    ----------
    model : `Model`
        Model to be evaluated.
    arr : `numpy.ndarray`, optional
        Array on which the model is evaluated.
    coords : array-like, optional
        Coordinate arrays mapping to ``arr``, such that
        ``arr[coords] == arr``.

    Returns
    -------
    array : `numpy.ndarray`
        The model evaluated on the input ``arr`` or a new array from ``coords``.
        If ``arr`` and ``coords`` are both `None`, the returned array is
        limited to the `Model.bounding_box` limits. If
        `Model.bounding_box` is `None`, ``arr`` or ``coords`` must be passed.

    Examples
    --------
    :ref:`bounding-boxes`
    

## render_model#if:model.n_inputs == 1 {lead}
for consistent indexing

## render_model#if:arr is not None/if:arr.ndim != model.n_inputs {lead}
Check dimensions match model

## render_model#if:coords is not None/assign:coords {lead}
Check dimensions match arr and model

## render_model#if:bbox is not None/assign:pd {lead}
assures position is at center pixel, important when using add_array

## _prepare_inputs_single_model#for:idx, _input in enumerate(inputs)/if:not input_shape {lead}
Ensure that array scalars are always upgrade to 1-D arrays for the
sake of consistency with how parameters work.  They will be cast back
to scalars at the end

## _prepare_inputs_single_model#if:model.n_outputs > model.n_inputs/if:len(set(broadcasts)) > 1/else/assign:extra_outputs {lead}
Extend the broadcasts list to include shapes for all outputs

## _prepare_inputs_single_model#if:model.n_outputs > model.n_inputs/if:len(set(broadcasts)) > 1/else/if:not broadcasts/call:broadcasts.append {lead}
If there were no inputs then the broadcasts list is empty
just add a None since there is no broadcasting of outputs and
inputs necessary (see _prepare_outputs_single_model)

## _prepare_outputs_single_model#for:idx, output in enumerate(outputs)/if:broadcast_shape is not None/if:not broadcast_shape/assign:outputs[idx] {lead}
Shape is (), i.e. a scalar should be returned

## _prepare_inputs_model_set#for:idx, _input in enumerate(inputs)/if:n_models > 1 and model_set_axis is not False/assign:input_shape {lead}
Use the shape of the input *excluding* the model axis

## _prepare_inputs_model_set#for:idx, _input in enumerate(inputs)/assign:input_ndim {lead}
We've now determined that, excluding the model_set_axis, the
input can broadcast with all the parameters

## _prepare_inputs_model_set#for:idx, _input in enumerate(inputs)/if:model_set_axis is False/if:len(max_param_shape) > input_ndim/assign:n_new_axes {lead}
Just needs to prepend new axes to the input

## _prepare_outputs_model_set#if:model_set_axis is None or model_set_axis is False {lead}
If model_set_axis = False was passed then use
model._model_set_axis to format the output.

## _validate_input_shapes {doc}

    Perform basic validation of model inputs--that they are mutually
    broadcastable and that they have the minimum dimensions for the given
    model_set_axis.

    If validation succeeds, returns the total shape that will result from
    broadcasting the input arrays with each other.
    

## _validate_input_shapes#if:not (validate_broadcasting or check_model_set_axis)/return {lead}
Nothing else needed here

## _validate_input_shapes#for:idx, _input in enumerate(inputs)/if:input_shape and check_model_set_axis {lead}
Ensure that the input's model_set_axis matches the model's
n_models

## _validate_input_shapes#for:idx, _input in enumerate(inputs)/if:input_shape and check_model_set_axis/if:len(input_shape) < model_set_axis + 1 {lead}
Note: Scalar inputs *only* get a pass on this

## _validate_input_shapes#for:idx, _input in enumerate(inputs)/if:input_shape and check_model_set_axis/if:len(input_shape) < model_set_axis + 1/elif:input_shape[model_set_axis] != n_models/try/except:IndexError/assign:argname {lead}
the case of model.inputs = ()
