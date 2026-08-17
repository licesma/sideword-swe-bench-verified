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


## _model_oper {doc}

    Returns a function that evaluates a given Python arithmetic operator
    between two models.  The operator should be given as a string, like ``'+'``
    or ``'**'``.
    

## ModelDefinitionError {doc}
Used for incorrect models definitions.

## _ModelMeta {doc}

    Metaclass for Model.

    Currently just handles auto-generating the param_names list based on
    Parameter descriptors declared at the class-level of Model subclasses.
    

## _ModelMeta.__new__ {lead}
Default empty dict for _parameters_, which will be empty on model
classes that don't have any Parameters

## _ModelMeta.__new__#if:'_is_dynamic' not in members {lead}
See the docstring for _is_dynamic above

## _ModelMeta.__new__#for:base in bases {lead}
Need to walk each base MRO to collect all parameter names

## _ModelMeta.__new__#for:base in bases/for:tbase in base.__mro__/if:issubclass(tbase, Model)/assign:param_names {lead}
Preserve order of definitions

## _ModelMeta.__new__#assign:param_names~2 {lead}
Remove duplicates (arising from redefinition in subclass).

## _ModelMeta.__new__#if:cls._parameters_/if:hasattr(cls, '_param_names')/assign:cls._param_names {lead}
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

## _ModelMeta.__reduce__#for:key in list(members) {lead}
Delete any ABC-related attributes--these will be restored when
the class is reconstructed:

## _ModelMeta.__reduce__#for:key in ('__init__', '__call__') {lead}
Delete custom __init__ and __call__ if they exist:

## _ModelMeta.name {doc}

        The name of this model class--equivalent to ``cls.__name__``.

        This attribute is provided for symmetry with the `Model.name` attribute
        of model instances.
        

## _ModelMeta._is_concrete {doc}

        A class-level property that determines whether the class is a concrete
        implementation of a Model--i.e. it is not some abstract base class or
        internal implementation detail (i.e. begins with '_').
        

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

However, if the method takes additional arguments then this is a
parameterized bounding box and should be callable

## _ModelMeta._create_bounding_box_property#assign:cls._bounding_box {lead}
See the Model.bounding_box getter definition for how this attribute
is used

## _ModelMeta._create_bounding_box_subclass {doc}

        For Models that take optional arguments for defining their bounding
        box, we create a subclass of ModelBoundingBox with a ``__call__`` method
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

## _ModelMeta._handle_special_methods#if:'__call__' not in members and 'n_inputs' in members and isinstance(members['n_inputs'], int) and members['n_inputs'] > 0/assign:args {lead}
When called, models can take two optional keyword arguments:

* model_set_axis, which indicates (for multi-dimensional input)
  which axis is used to indicate different models

* equivalencies, a dictionary of equivalencies to be applied to
  the input values, where each key should correspond to one of
  the inputs.

The following code creates the __call__ function with these
two keyword arguments.

## _ModelMeta._handle_special_methods#if:'__call__' not in members and 'n_inputs' in members and isinstance(members['n_inputs'], int) and members['n_inputs'] > 0/call:update_wrapper {lead}
The following makes it look like __call__
was defined in the class

## _ModelMeta._handle_special_methods#if:'__init__' not in members and not inspect.isabstract(cls) and cls._parameters_/if:all(p.default is not None for p in pdict.values()) {lead~1}
Build list of all parameters including inherited ones

## _ModelMeta._handle_special_methods#if:'__init__' not in members and not inspect.isabstract(cls) and cls._parameters_/if:all(p.default is not None for p in pdict.values()) {lead~2}
If *all* the parameters have default values we can make them
keyword arguments; otherwise they must all be positional
arguments

## _ModelMeta._handle_special_methods#if:'__init__' not in members and not inspect.isabstract(cls) and cls._parameters_/if:all(p.default is not None for p in pdict.values())/for:param_name, param_val in pdict.items()/if:unit is not None {lead}
If the unit was specified in the parameter but the
default is not a Quantity, attach the unit to the
default.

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

## Model._cov_matrix {lead}
Covariance matrix can be set by fitter if available.
If cov_matrix is available, then std will set as well

## Model.__init__#assign:mro {lead}
add parameters to instance level by walking MRO list

## Model.__init__#call:self._initialize_parameters {lead}
Remaining keyword args are either parameter values or invalid
Parameter values must be passed in as keyword arguments in order to
distinguish them

## Model._default_inputs_outputs#if:self.n_inputs == 1 and self.n_outputs == 1/else/try/except:TypeError/assign:self._inputs {lead}
self.n_inputs and self.n_outputs are properties
This is the case when subclasses of Model do not define
``n_inputs``, ``n_outputs``, ``inputs`` or ``outputs``.

## Model._initialize_setters {doc}

        This exists to inject defaults for settable properties for models
        originating from `custom_model`.
        

## Model.n_inputs#if:hasattr(self.__class__, 'n_inputs') and isinstance(self.__class__.n_inputs, property) {lead}
TODO: remove the code in the ``if`` block when support
for models with ``inputs`` as class variables is removed.

## Model.n_outputs#if:hasattr(self.__class__, 'n_outputs') and isinstance(self.__class__.n_outputs, property) {lead}
TODO: remove the code in the ``if`` block when support
for models with ``outputs`` as class variables is removed.

## Model._calculate_separability_matrix {doc}

        This is a hook which customises the behavior of modeling.separable.

        This allows complex subclasses to customise the separability matrix.
        If it returns `NotImplemented` the default behavior is used.
        

## Model._initialize_unit_support {doc}

        Convert self._input_units_strict and
        self.input_units_allow_dimensionless to dictionaries
        mapping input name to a boolean value.
        

## Model.input_units_strict {doc}

        Enforce strict units on inputs to evaluate. If this is set to True,
        input values to evaluate will be in the exact units specified by
        input_units. If the input quantities are convertible to input_units,
        they are converted. If this is a dictionary then it should map input
        name to a bool to set strict input units for that parameter.
        

## Model.input_units_allow_dimensionless {doc}

        Allow dimensionless input (and corresponding output). If this is True,
        input values to evaluate will gain the units specified in input_units. If
        this is a dictionary then it should map input name to a bool to allow
        dimensionless numbers for that input.
        Only has an effect if input_units is defined.
        

## Model.uses_quantity {doc}

        True if this model has been created with `~astropy.units.Quantity`
        objects or if there are no parameters.

        This can be used to determine if this model should be evaluated with
        `~astropy.units.Quantity` or regular floats.
        

## Model.__setattr__#if:param_names is not None and attr in self.param_names/assign:eshape {lead}
check consistency with previous shape and size

## Model._pre_evaluate {doc}

        Model specific input setup that needs to occur prior to model evaluation
        

## Model._pre_evaluate#assign:inputs, broadcasted_shapes {lead}
Broadcast inputs into common size

## Model._pre_evaluate#assign:parameters {lead}
Setup actual model evaluation method

## Model.get_bounding_box {doc}

        Return the ``bounding_box`` of a model if it exists or ``None``
        otherwise.

        Parameters
        ----------
        with_bbox :
            The value of the ``with_bounding_box`` keyword argument
            when calling the model. Default is `True` for usage when
            looking up the model's ``bounding_box`` without risk of error.
        

## Model._argnames {doc}
The inputs used to determine input_shape for bounding_box evaluation

## Model._validate_input_shape {doc}

        Perform basic validation of a single model input's shape
            -- it has the minimum dimensions for the given model_set_axis

        Returns the shape of the input if validation succeeds.
        

## Model._validate_input_shape#if:input_shape and check_model_set_axis {lead}
Ensure that the input's model_set_axis matches the model's
n_models

## Model._validate_input_shape#if:input_shape and check_model_set_axis/if:len(input_shape) < model_set_axis + 1 {lead}
Note: Scalar inputs *only* get a pass on this

## Model._validate_input_shape#if:input_shape and check_model_set_axis/if:input_shape[model_set_axis] != self._n_models/try/except:IndexError/assign:argname {lead}
the case of model.inputs = ()

## Model._validate_input_shapes {doc}

        Perform basic validation of model inputs
            --that they are mutually broadcastable and that they have
            the minimum dimensions for the given model_set_axis.

        If validation succeeds, returns the total shape that will result from
        broadcasting the input arrays with each other.
        

## Model.input_shape {doc}
Get input shape for bounding_box evaluation

## Model._generic_evaluate {doc}

        Generic model evaluation routine
            Selects and evaluates model with or without bounding_box enforcement
        

## Model._generic_evaluate#assign:bbox {lead}
Evaluate the model using the prepared evaluation method either
  enforcing the bounding_box or not.

## Model._post_evaluate {doc}

        Model specific post evaluation processing of outputs
        

## Model.__call__ {doc}

        Evaluate this model using the given input(s) and the parameter values
        that were specified when the model was instantiated.
        

## Model.__call__#assign:args, kwargs {lead}
Turn any keyword arguments into positional arguments.

## Model.__call__#assign:with_bbox {lead}
Read model evaluation related parameters

## Model.__call__#assign:evaluate, inputs, broadcasted_shapes, kwargs {lead}
prepare for model evaluation (overridden in CompoundModel)

## Model.__call__#return {lead}
post-process evaluation results (overridden in CompoundModel)

## Model._get_renamed_inputs_as_positional._keyword2positional#param:kwargs {post}
Inputs were passed as keyword (not positional) arguments.
Because the signature of the ``__call__`` is defined at
the class level, the name of the inputs cannot be changed at
the instance level and the old names are always present in the
signature of the method. In order to use the new names of the
inputs, the old names are taken out of ``kwargs``, the input
values are sorted in the order of self.inputs and passed as
positional arguments to ``__call__``.

## Model._get_renamed_inputs_as_positional._keyword2positional#assign:keys {lead}
These are the keys that are always present as keyword arguments.

## Model._get_renamed_inputs_as_positional._keyword2positional#assign:allkeys {lead}
kwargs contain the names of the new inputs + ``keys``

## Model._get_renamed_inputs_as_positional._keyword2positional#for:key in allkeys {lead}
Remove the names of the new inputs from kwargs and save them
to a dict ``new_inputs``.

## Model._get_renamed_inputs_as_positional#if:n_args == 0/assign:new_args {lead}
Create positional arguments from the keyword arguments in ``new_inputs``.

## Model._get_renamed_inputs_as_positional#if:n_args == 0/elif:n_args != self.n_inputs/assign:args {lead}
Some inputs are passed as positional, others as keyword arguments.

## Model._get_renamed_inputs_as_positional#if:n_args == 0/elif:n_args != self.n_inputs/assign:new_args {lead}
Create positional arguments from the keyword arguments in ``new_inputs``.

## Model.name~1#decorator:property {lead}
*** Properties ***

## Model.name~1 {doc}
User-provided name for this model instance.

## Model.name~2 {doc}
Assign a (new) name to this model.

## Model.model_set_axis {doc}

        The index of the model set axis--that is the axis of a parameter array
        that pertains to which model a parameter value pertains to--as
        specified when the model was initialized.

        See the documentation on :ref:`astropy:modeling-model-sets`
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
        

## Model.sync_constraints~1 {doc}

        This is a boolean property that indicates whether or not accessing constraints
        automatically check the constituent models current values. It defaults to True
        on creation of a model, but for fitting purposes it should be set to False
        for performance reasons.
        

## Model.fixed {doc}

        A ``dict`` mapping parameter names to their fixed constraint.
        

## Model.bounds {doc}

        A ``dict`` mapping parameter names to their upper and lower bounds as
        ``(min, max)`` tuples or ``[min, max]`` lists.
        

## Model.tied {doc}

        A ``dict`` mapping parameter names to their tied constraint.
        

## Model.eqcons {doc}
List of parameter equality constraints.

## Model.ineqcons {doc}
List of parameter inequality constraints.

## Model.has_inverse {doc}

        Returns True if the model has an analytic or user
        inverse defined.
        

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
        

## Model.bounding_box~1#if:self._user_bounding_box is not None/elif:isinstance(self._bounding_box, ModelBoundingBox)/return {lead}
This typically implies a hard-coded bounding box.  This will
probably be rare, but it is an option

## Model.bounding_box~1#if:self._user_bounding_box is not None/else/assign:bounding_box {lead}
The only other allowed possibility is that it's a ModelBoundingBox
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
        

## Model.cov_matrix~1 {doc}

        Fitter should set covariance matrix, if available.
        

## Model.cov_matrix~2#if:type(cov) == list {trail}
model set

## Model.stds~1 {doc}

        Standard deviation of parameters, if covariance matrix is available.
        

## Model.separable {doc}
 A flag indicating whether a model is separable.

## Model.without_units_for_data {lead}
*** Public methods ***

## Model.without_units_for_data {doc}

        Return an instance of the model for which the parameter values have
        been converted to the right units for the data, then the units have
        been stripped away.

        The input and output Quantity objects should be given as keyword
        arguments.

        Notes
        -----

        This method is needed in order to be able to fit models with units in
        the parameters, since we need to temporarily strip away the units from
        the model during the fitting (which might be done by e.g. scipy
        functions).

        The units that the parameters should be converted to are not
        necessarily the units of the input data, but are derived from them.
        Model subclasses that want fitting to work in the presence of
        quantities need to define a ``_parameter_units_for_data_units`` method
        that takes the input and output units (as two dictionaries) and
        returns a dictionary giving the target units for each parameter.

        

## Model.output_units {doc}

        Return a dictionary of output units for this model given a dictionary
        of fitting inputs and outputs

        The input and output Quantity objects should be given as keyword
        arguments.

        Notes
        -----

        This method is needed in order to be able to fit models with units in
        the parameters, since we need to temporarily strip away the units from
        the model during the fitting (which might be done by e.g. scipy
        functions).

        This method will force extra model evaluations, which maybe computationally
        expensive. To avoid this, one can add a return_units property to the model,
        see :ref:`astropy:models_return_units`.
        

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

        The units that the parameters will gain are not necessarily the units
        of the input data, but are derived from them. Model subclasses that
        want fitting to work in the presence of quantities need to define a
        ``_parameter_units_for_data_units`` method that takes the input and output
        units (as two dictionaries) and returns a dictionary giving the target
        units for each parameter.
        

## Model.with_units_from_data#for:name, unit in parameter_units.items() {lead}
We are adding units to parameters that already have a value, but we
don't want to convert the parameter, just add the unit directly,
hence the call to ``_set_unit``.

## Model._has_units#for:param in self.param_names {lead}
Returns True if any of the parameters have units

## Model._supports_unit_fitting#return {lead}
If the model has a ``_parameter_units_for_data_units`` method, this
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
            not specified, ``coords`` will be used to determine the shape of
            the returned array. If this is not provided (or None), the model
            will be evaluated on a grid determined by `Model.bounding_box`.

        Returns
        -------
        out : `numpy.ndarray`
            The model added to ``out`` if  ``out`` is not ``None``, or else a
            new array from evaluating the model over ``coords``.
            If ``out`` and ``coords`` are both `None`, the returned array is
            limited to the `Model.bounding_box` limits. If
            `Model.bounding_box` is `None`, ``arr`` or ``coords`` must be
            passed.

        Raises
        ------
        ValueError
            If ``coords`` are not given and the the `Model.bounding_box` of
            this model is not set.

        Examples
        --------
        :ref:`astropy:bounding-boxes`
        

## Model.render#if:ndim == 1 {lead}
for consistent indexing

## Model.render#if:coords is not None/assert:len(coords) == ndim {lead}
Check dimensions match out and model

## Model.render#if:bbox is not None/assign:pd {lead}
Assures position is at center pixel,
important when using add_array.

## Model.input_units {doc}

        This property is used to indicate what units or sets of units the
        evaluate method expects, and returns a dictionary mapping inputs to
        units (or `None` if any units are accepted).

        Model sub-classes can also use function annotations in evaluate to
        indicate valid input units, in which case this property should
        not be overridden since it will return the input units based on the
        annotations.
        

## Model.input_units#if:hasattr(self, '_input_units')/elif:hasattr(self.evaluate, '__annotations__')/if:annotations/return {lead}
If there are not annotations for all inputs this will error.

## Model.input_units#if:hasattr(self, '_input_units')/else/return {lead}
None means any unit is accepted

## Model.return_units {doc}

        This property is used to indicate what units or sets of units the
        output of evaluate should be in, and returns a dictionary mapping
        outputs to units (or `None` if any units are accepted).

        Model sub-classes can also use function annotations in evaluate to
        indicate valid output units, in which case this property should not be
        overridden since it will return the return units based on the
        annotations.
        

## Model.return_units#if:hasattr(self, '_return_units')/else/return {lead}
None means any unit is accepted

## Model._prepare_inputs_single_model#for:idx, _input in enumerate(inputs)/if:not input_shape {lead}
Ensure that array scalars are always upgrade to 1-D arrays for the
sake of consistency with how parameters work.  They will be cast back
to scalars at the end

## Model._prepare_inputs_single_model#if:self.n_outputs > self.n_inputs/if:not broadcasts/call:broadcasts.append {lead}
If there were no inputs then the broadcasts list is empty
just add a None since there is no broadcasting of outputs and
inputs necessary (see _prepare_outputs_single_self)

## Model._remove_axes_from_shape {doc}

        Given a shape tuple as the first input, construct a new one by  removing
        that particular axis from the shape and all preceeding axes. Negative axis
        numbers are permittted, where the axis is relative to the last axis.
        

## Model._prepare_inputs_model_set#assign:model_set_axis_param {trail}
needed to reshape param

## Model._prepare_inputs_model_set#for:idx, _input in enumerate(inputs)/if:self._n_models > 1 and model_set_axis_input is not False/assign:input_shape {lead}
Use the shape of the input *excluding* the model axis

## Model._prepare_inputs_model_set#for:idx, _input in enumerate(inputs)/assign:input_ndim {lead}
We've now determined that, excluding the model_set_axis, the
input can broadcast with all the parameters

## Model._prepare_inputs_model_set#for:idx, _input in enumerate(inputs)/if:model_set_axis_input is False/if:len(max_param_shape) > input_ndim/assign:n_new_axes {lead}
Just needs to prepend new axes to the input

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

## Model.prepare_inputs#if:self._n_models == 1 {lead}
The input formatting required for single models versus a multiple
model set are different enough that they've been split into separate
subroutines

## Model._validate_input_units#assign:name {post}
Check that the units are correct, if applicable

## Model._validate_input_units#if:self.input_units is not None/if:inputs_map {lead}
If a leaflist is provided that means this is in the context of
a compound model and it is necessary to create the appropriate
alias for the input coordinate name for the equivalencies dict

## Model._validate_input_units#if:self.input_units is not None/assign:input_units_equivalencies {lead}
We combine any instance-level input equivalencies with user
specified ones at call-time.

## Model._validate_input_units#if:self.input_units is not None/for:i in range(len(inputs)) {lead}
We now iterate over the different inputs and make sure that their
units are consistent with those specified in input_units.

## Model._validate_input_units#if:self.input_units is not None/for:i in range(len(inputs))/if:isinstance(inputs[i], Quantity)/if:inputs[i].unit.is_equivalent( input_unit, equivalencies=input_units_equivalencies[input_name]) {lead}
We check for consistency of the units with input_units,
taking into account any equivalencies

## Model._validate_input_units#if:self.input_units is not None/for:i in range(len(inputs))/if:isinstance(inputs[i], Quantity)/if:inputs[i].unit.is_equivalent( input_unit, equivalencies=input_units_equivalencies[input_name])/if:len(input_units_equivalencies) > 0 or self.input_units_strict[input_name] {lead}
If equivalencies have been specified, we need to
convert the input to the input units - this is
because some equivalencies are non-linear, and
we need to be sure that we evaluate the model in
its own frame of reference. If input_units_strict
is set, we also need to convert to the input units.

## Model._validate_input_units#if:self.input_units is not None/for:i in range(len(inputs))/if:isinstance(inputs[i], Quantity)/if:inputs[i].unit.is_equivalent( input_unit, equivalencies=input_units_equivalencies[input_name])/else/if:input_unit is dimensionless_unscaled {lead}
We consider the following two cases separately so as
to be able to raise more appropriate/nicer exceptions

## Model._validate_input_units#if:self.input_units is not None/for:i in range(len(inputs))/if:isinstance(inputs[i], Quantity)/else/if:not self.input_units_allow_dimensionless[input_name] and input_unit is not dimensionless_unscaled and input_unit is not None {lead}
If we allow dimensionless input, we add the units to the
input values without conversion, otherwise we raise an
exception.

## Model._process_output_units#if:self.return_units and inputs_are_quantity/if:self.n_outputs == 1 and not isiterable(self.return_units) {lead}
We allow a non-iterable unit only if there is one output

## Model._prepare_outputs_model_set#if:model_set_axis is None or model_set_axis is False {lead}
If model_set_axis = False was passed then use
self._model_set_axis to format the output.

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
        

## Model._initialize_constraints {doc}

        Pop parameter constraint values off the keyword arguments passed to
        `Model.__init__` and store them in private instance attributes.
        

## Model._initialize_constraints#for:constraint in self.parameter_constraints {lead}
Pop any constraints off the keyword arguments

## Model._initialize_parameters {doc}

        Initialize the _parameters array that stores raw parameter values for
        all parameter sets for use with vectorized fitting algorithms; on
        FittableModels the _param_name attributes actually just reference
        slices of this array.
        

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

## Model._initialize_parameters#for:idx, arg in enumerate(args)/assign:param_name {lead}
We use quantity_asanyarray here instead of np.asanyarray because
if any of the arguments are quantities, we need to return a
Quantity object not a plain Numpy array.

## Model._initialize_parameters#for:param_name in self.param_names~1 {lead}
At this point the only remaining keyword arguments should be
parameter names; any others are in error.

## Model._initialize_parameters#for:param_name in self.param_names~1/if:param_name in kwargs/assign:value~2 {lead}
We use quantity_asanyarray here instead of np.asanyarray
because if any of the arguments are quantities, we need
to return a Quantity object not a plain Numpy array.

## Model._initialize_parameters#for:param_name in self.param_names~2 {lead}
Now deal with case where param_name is not supplied by args or kwargs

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

## Model._initialize_parameters#if:model_set_axis is not False and n_models != 1 and params/for:name in self.param_names/if:n_models is None/assign:n_models {lead}
Use the dimensions of the first parameter to determine
the number of model sets

## Model._initialize_parameters#for:name in params {lead}
now validate parameters

## Model._initialize_parameter_value {doc}
Mostly deals with consistency checks and determining unit issues.

## Model._initialize_parameter_value#if:value is None {lead}
Use default if value is not provided

## Model._initialize_parameter_value#if:value is None/if:default is None/raise:TypeError {lead}
No value was supplied for the parameter and the
parameter does not have a default, therefore the model
is underspecified

## Model._parameters_to_array#assign:param_metrics {lead}
Now set the parameter values (this will also fill
self._parameters)

## Model._parameters_to_array#for:name in self.param_names {post}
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

## Model._format_repr {doc}

        Internal implementation of ``__repr__``.

        This is separated out for ease of use by subclasses that wish to
        override the default ``__repr__`` while keeping the same basic
        formatting.
        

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

## CompoundModel {doc}

    Base class for compound models.

    While it can be used directly, the recommended way
    to combine models is through the model operators.
    

## CompoundModel.__init__#if:op != 'fix_inputs' and ((left.model_set_axis != right.model_set_axis) or left.model_set_axis) {trail}
not False and not 0

## CompoundModel.__init__#if:op in ['+', '-', '*', '/', '**'] or op in SPECIAL_OPERATORS/elif:op == 'fix_inputs'/assign:self.n_inputs {lead}
Dict keys must match either possible indices
for model on left side, or names for inputs.

## CompoundModel._outputs {lead}
Assign directly to the private attribute (instead of using the setter)
to avoid asserting the new number of outputs matches the old one.

## CompoundModel.__init__#if:op in ['+', '-', '*', '/', '**'] or op in SPECIAL_OPERATORS/elif:op == 'fix_inputs'/for:key in keys/if:np.issubdtype(type(key), np.integer)/elif:isinstance(key, str)/assign:ind {lead}
Check to see it doesn't match positional
specification.

## CompoundModel.__init__#if:op in ['+', '-', '*', '/', '**'] or op in SPECIAL_OPERATORS/elif:op == 'fix_inputs'/call:input_ind.sort {lead}
Remove substituted inputs

## CompoundModel.__init__#if:op in ['+', '-', '*', '/', '**'] or op in SPECIAL_OPERATORS/elif:op == 'fix_inputs'/try {lead}
Now check to see if the input model has bounding_box defined.
If so, remove the appropriate dimensions and set it for this
instance.

## CompoundModel._get_right_inputs_from_args#if:op == '&'/return {lead}
Args expected to look like (*left inputs, *right inputs, *left params, *right params)

## CompoundModel._get_left_params_from_args#if:op == '&'/assign:n_inputs {lead}
Args expected to look like (*left inputs, *right inputs, *left params, *right params)

## CompoundModel._get_right_params_from_args#if:op == '&'/return {lead}
Args expected to look like (*left inputs, *right inputs, *left params, *right params)

## CompoundModel._get_kwarg_model_parameters_as_positional#param:self {post}
could do it with inserts but rebuilding seems like simpilist way

## CompoundModel._get_kwarg_model_parameters_as_positional#if:self.op == "&" {lead}
TODO: Check if any param names are in kwargs maybe as an intersection of sets?

## CompoundModel.submodel_names {doc}
 Return the names of submodels in a ``CompoundModel``.

## CompoundModel.both_inverses_exist {doc}

        if both members of this compound model have inverses return True
        

## CompoundModel._pre_evaluate {doc}

        CompoundModel specific input setup that needs to occur prior to
            model evaluation.

        Note
        ----
            All of the _pre_evaluate for each component model will be
            performed at the time that the individual model is evaluated.
        

## CompoundModel._pre_evaluate#if:'equivalencies' in kwargs {lead}
If equivalencies are provided, necessary to map parameters and pass
the leaflist as a keyword input for use by model evaluation so that
the compound model input names can be matched to the model input
names.

## CompoundModel._pre_evaluate#if:'equivalencies' in kwargs/assign:kwargs['inputs_map'] {lead}
Restructure to be useful for the individual model lookup

## CompoundModel._pre_evaluate.evaluate {lead}
Setup actual model evaluation method

## CompoundModel._argnames {doc}
No inputs should be used to determine input_shape when handling compound models

## CompoundModel._post_evaluate {doc}

        CompoundModel specific post evaluation processing of outputs

        Note
        ----
            All of the _post_evaluate for each component model will be
            performed at the time that the individual model is evaluated.
        

## CompoundModel._evaluate#if:op != 'fix_inputs'/else/assign:kwind {lead}
Turn inputs specified in kw into positional indices.
Names for compound inputs do not propagate to sub models.

## CompoundModel._evaluate#if:op != 'fix_inputs'/else/if:kwind {lead}
Build new argument list
Append keyword specified args first

## CompoundModel._evaluate#if:op != 'fix_inputs'/else/if:subinds/for:ind, val in subargs {lead}
subindsorted, subvalsorted = list(zip(*subargs))
The substitutions must be inserted in order

## CompoundModel.param_names {doc}
 An ordered list of parameter names.

## CompoundModel.__getattr__ {doc}

        If someone accesses an attribute not already defined, map the
        parameters, and then see if the requested attribute is one of
        the parameters
        

## CompoundModel.__getattr__#if:name == '__setstate__' {lead}
The following test is needed to avoid infinite recursion
caused by deepcopy. There may be other such cases discovered.

## CompoundModel.__getitem__#if:isinstance(index, slice)/if:stop == start {lead}
now search for matching node:

## CompoundModel.__getitem__#if:isinstance(index, slice)/if:stop == start {trail}
only single value, get leaf instead in code below

## CompoundModel._str_index_to_int#assign:found {lead}
Search through leaflist for item with that name

## CompoundModel.n_inputs~1 {doc}
 The number of inputs of a model.

## CompoundModel.n_outputs~1 {doc}
 The number of outputs of a model.

## CompoundModel.traverse_postorder {doc}
 Postorder traversal of the CompoundModel tree.

## CompoundModel.fittable {doc}
 Set the fittable attribute on a compound model.

## CompoundModel._map_parameters {doc}

        Map all the constituent model parameters to the compound object,
        renaming as necessary by appending a suffix number.

        This can be an expensive operation, particularly for a complex
        expression tree.

        All the corresponding parameter attributes are created that one
        expects for the Model class.

        The parameter objects that the attributes point to are the same
        objects as in the constiutent models. Changes made to parameter
        values to either are seen by both.

        Prior to calling this, none of the associated attributes will
        exist. This method must be called to make the model usable by
        fitting engines.

        If oldnames=True, then parameters are named as in the original
        implementation of compound models.
        

## CompoundModel._map_parameters#if:self._parameters is not None/return {lead}
do nothing

## CompoundModel.inputs_map {doc}

        Map the names of the inputs to this ExpressionTree to the inputs to the leaf models.
        

## CompoundModel.inputs_map#if:not isinstance(self.op, str) {trail}
If we don't have an operator the mapping is trivial

## CompoundModel.inputs_map#if:not isinstance(self.op, str)/elif:self.op == '&'/for:i, inp in enumerate(self.inputs)/if:i < len(self.left.inputs) {trail}
Get from left

## CompoundModel.inputs_map#if:not isinstance(self.op, str)/elif:self.op == '&'/for:i, inp in enumerate(self.inputs)/if:i < len(self.left.inputs)/else {trail}
Get from right

## CompoundModel.outputs_map {doc}

        Map the names of the outputs to this ExpressionTree to the outputs to the leaf models.
        

## CompoundModel.outputs_map#if:not isinstance(self.op, str) {trail}
If we don't have an operator the mapping is trivial

## CompoundModel.outputs_map#if:not isinstance(self.op, str)/elif:self.op == '&'/for:i, out in enumerate(self.outputs)/if:i < len(self.left.outputs) {trail}
Get from left

## CompoundModel.outputs_map#if:not isinstance(self.op, str)/elif:self.op == '&'/for:i, out in enumerate(self.outputs)/if:i < len(self.left.outputs)/else {trail}
Get from right

## CompoundModel.has_user_bounding_box {doc}

        A flag indicating whether or not a custom bounding_box has been
        assigned to this model by a user, via assignment to
        ``model.bounding_box``.
        

## CompoundModel.render {doc}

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
            not specified, ``coords`` will be used to determine the shape of
            the returned array. If this is not provided (or None), the model
            will be evaluated on a grid determined by `Model.bounding_box`.

        Returns
        -------
        out : `numpy.ndarray`
            The model added to ``out`` if  ``out`` is not ``None``, or else a
            new array from evaluating the model over ``coords``.
            If ``out`` and ``coords`` are both `None`, the returned array is
            limited to the `Model.bounding_box` limits. If
            `Model.bounding_box` is `None`, ``arr`` or ``coords`` must be
            passed.

        Raises
        ------
        ValueError
            If ``coords`` are not given and the the `Model.bounding_box` of
            this model is not set.

        Examples
        --------
        :ref:`astropy:bounding-boxes`
        

## CompoundModel.render#if:ndim == 1 {lead}
for consistent indexing

## CompoundModel.render#if:coords is not None/assert:len(coords) == ndim {lead}
Check dimensions match out and model

## CompoundModel.render#if:bbox is not None/assign:pd {lead}
Assures position is at center pixel, important when using
add_array.

## CompoundModel.replace_submodel {doc}

        Construct a new `~astropy.modeling.CompoundModel` instance from an
        existing CompoundModel, replacing the named submodel with a new model.

        In order to ensure that inverses and names are kept/reconstructed, it's
        necessary to rebuild the CompoundModel from the replaced node all the
        way back to the base. The original CompoundModel is left untouched.

        Parameters
        ----------
        name : str
            name of submodel to be replaced
        model : `~astropy.modeling.Model`
            replacement model
        

## CompoundModel.replace_submodel#if:submodels/if:old_model.n_inputs != model.n_inputs or old_model.n_outputs != model.n_outputs {lead}
Do this check first in order to raise a more helpful Exception,
although it would fail trying to construct the new CompoundModel

## CompoundModel._set_sub_models_and_parameter_units {doc}

        Provides a work-around to properly set the sub models and respective
        parameters's units/values when using ``without_units_for_data``
        or ``without_units_for_data`` methods.
        

## CompoundModel.without_units_for_data {doc}

        See `~astropy.modeling.Model.without_units_for_data` for overview
        of this method.

        Notes
        -----
        This modifies the behavior of the base method to account for the
        case where the sub-models of a compound model have different output
        units. This is only valid for compound * and / compound models as
        in that case it is reasonable to mix the output units. It does this
        by modifying the output units of each sub model by using the output
        units of the other sub model so that we can apply the original function
        and get the desired result.

        Additional data has to be output in the mixed output unit case
        so that the units can be properly rebuilt by
        `~astropy.modeling.CompoundModel.with_units_from_data`.

        Outside the mixed output units, this method is identical to the
        base method.
        

## CompoundModel.with_units_from_data {doc}

        See `~astropy.modeling.Model.with_units_from_data` for overview
        of this method.

        Notes
        -----
        This modifies the behavior of the base method to account for the
        case where the sub-models of a compound model have different output
        units. This is only valid for compound * and / compound models as
        in that case it is reasonable to mix the output units. In order to
        do this it requires some additional information output by
        `~astropy.modeling.CompoundModel.without_units_for_data` passed as
        keyword arguments under the keywords ``_left_kwargs`` and ``_right_kwargs``.

        Outside the mixed output units, this method is identical to the
        base method.
        

## _get_submodel_path {doc}
Find the route down a CompoundModel's tree to the model with the
    specified name (whether it's a leaf or not)

## binary_operation {doc}

    Perform binary operation. Operands may be matching tuples of operands.
    

## get_ops {doc}

    Recursive function to collect operators used.
    

## make_subtree_dict {doc}

    Traverse a tree noting each node by a key that indicates all the
    left/right choices necessary to reach that node. Each key will
    reference a tuple that contains:

    - reference to the compound model for that node.
    - left most index contained within that subtree
       (relative to all indices for the whole tree)
    - right most index contained within that subtree
    

## make_subtree_dict#if:not hasattr(tree, 'isleaf') {lead}
if this is a leaf, just append it to the leaflist

## bind_bounding_box {doc}

    Set a validated bounding box to a model instance.

    Parameters
    ----------
    modelinstance : `~astropy.modeling.Model` instance
        This is the model that the validated bounding box will be set on.
    bounding_box : tuple
        A bounding box tuple, see :ref:`astropy:bounding-boxes` for details
    ignored : list
        List of the inputs to be ignored by the bounding box.
    order : str, optional
        The ordering of the bounding box tuple, can be either ``'C'`` or
        ``'F'``.
    

## bind_compound_bounding_box {doc}

    Add a validated compound bounding box to a model instance.

    Parameters
    ----------
    modelinstance : `~astropy.modeling.Model` instance
        This is the model that the validated compound bounding box will be set on.
    bounding_boxes : dict
        A dictionary of bounding box tuples, see :ref:`astropy:bounding-boxes`
        for details.
    selector_args : list
        List of selector argument tuples to define selection for compound
        bounding box, see :ref:`astropy:bounding-boxes` for details.
    create_selector : callable, optional
        An optional callable with interface (selector_value, model) which
        can generate a bounding box based on a selector value and model if
        there is no bounding box in the compound bounding box listed under
        that selector value. Default is ``None``, meaning new bounding
        box entries will not be automatically generated.
    ignored : list
        List of the inputs to be ignored by the bounding box.
    order : str, optional
        The ordering of the bounding box tuple, can be either ``'C'`` or
        ``'F'``.
    

## _custom_model_inputs {doc}

    Processes the inputs to the `custom_model`'s function into the appropriate
    categories.

    Parameters
    ----------
    func : callable

    Returns
    -------
    inputs : list
        list of evaluation inputs
    special_params : dict
        dictionary of model properties which require special treatment
    settable_params : dict
        dictionary of defaults for settable model properties
    params : dict
        dictionary of model parameters set by `custom_model`'s function
    

## _custom_model_wrapper {doc}

    Internal implementation `custom_model`.

    When `custom_model` is called as a function its arguments are passed to
    this function, and the result of this function is returned.

    When `custom_model` is used as a decorator a partial evaluation of this
    function is returned by `custom_model`.
    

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
        The model evaluated on the input ``arr`` or a new array from
        ``coords``.
        If ``arr`` and ``coords`` are both `None`, the returned array is
        limited to the `Model.bounding_box` limits. If
        `Model.bounding_box` is `None`, ``arr`` or ``coords`` must be passed.

    Examples
    --------
    :ref:`astropy:bounding-boxes`
    

## render_model#if:model.n_inputs == 1 {lead}
for consistent indexing

## render_model#if:arr is not None/if:arr.ndim != model.n_inputs {lead}
Check dimensions match model

## render_model#if:coords is not None/assign:coords {lead}
Check dimensions match arr and model

## render_model#if:bbox is not None/assign:pd {lead}
assures position is at center pixel, important when using add_array

## hide_inverse {doc}

    This is a convenience function intended to disable automatic generation
    of the inverse in compound models by disabling one of the constituent
    model's inverse. This is to handle cases where user provided inverse
    functions are not compatible within an expression.

    Example:
        compound_model.inverse = hide_inverse(m1) + m2 + m3

    This will insure that the defined inverse itself won't attempt to
    build its own inverse, which would otherwise fail in this example
    (e.g., m = m1 + m2 + m3 happens to raises an exception for this
    reason.)

    Note that this permanently disables it. To prevent that either copy
    the model or restore the inverse later.
    
