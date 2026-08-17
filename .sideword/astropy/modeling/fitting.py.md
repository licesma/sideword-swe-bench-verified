---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

This module implements classes (called Fitters) which combine optimization
algorithms (typically from `scipy.optimize`) with statistic functions to perform
fitting. Fitters are implemented as callable classes. In addition to the data
to fit, the ``__call__`` method takes an instance of
`~astropy.modeling.core.FittableModel` as input, and returns a copy of the
model with its parameters determined by the optimizer.

Optimization algorithms, called "optimizers" are implemented in
`~astropy.modeling.optimizers` and statistic functions are in
`~astropy.modeling.statistic`. The goal is to provide an easy to extend
framework and allow users to easily create new fitters by combining statistics
with optimizers.

There are two exceptions to the above scheme.
`~astropy.modeling.fitting.LinearLSQFitter` uses Numpy's `~numpy.linalg.lstsq`
function.  `~astropy.modeling.fitting.LevMarLSQFitter` uses
`~scipy.optimize.leastsq` which combines optimization and statistic in one
implementation.


## <module>#try {lead}
Check pkg_resources exists

## STATISTICS {lead}
Statistic functions implemented in `astropy.modeling.statistic.py

## OPTIMIZERS {lead}
Optimizers implemented in `astropy.modeling.optimizers.py

## ModelsError {doc}
Base class for model exceptions

## ModelLinearityError {doc}
 Raised when a non-linear model is passed to a linear fitter.

## UnsupportedConstraintError {doc}

    Raised when a fitter does not support a type of constraint.
    

## _FitterMeta {doc}

    Currently just provides a registry for all Fitter classes.
    

## fitter_unit_support {doc}

    This is a decorator that can be used to add support for dealing with
    quantities to any __call__ method on a fitter which may not support
    quantities itself. This is done by temporarily removing units from all
    parameters then adding them back once the fitting has completed.
    

## fitter_unit_support.wrapper#if:data_has_units or model_has_units/if:model._supports_unit_fitting/assign:input_units_equivalencies {lead}
We now combine any instance-level input equivalencies with user
specified ones at call-time.

## fitter_unit_support.wrapper#if:data_has_units or model_has_units/if:model._supports_unit_fitting/if:model.input_units is not None {lead}
If input_units is defined, we transform the input data into those
expected by the model. We hard-code the input names 'x', and 'y'
here since FittableModel instances have input names ('x',) or
('x', 'y')

## fitter_unit_support.wrapper#if:data_has_units or model_has_units/if:model._supports_unit_fitting/assign:model {lead}
We now strip away the units from the parameters, taking care to
first convert any parameters to the units that correspond to the
input units (to make sure that initial guesses on the parameters)
are in the right unit system

## fitter_unit_support.wrapper#if:data_has_units or model_has_units/if:model._supports_unit_fitting/assign:add_back_units {lead}
We strip away the units from the input itself

## fitter_unit_support.wrapper#if:data_has_units or model_has_units/if:model._supports_unit_fitting/if:z is None {lead}
We run the fitting

## fitter_unit_support.wrapper#if:data_has_units or model_has_units/if:model._supports_unit_fitting/if:add_back_units {lead}
And finally we add back units to the parameters

## Fitter {doc}

    Base class for all fitters.

    Parameters
    ----------
    optimizer : callable
        A callable implementing an optimization algorithm
    statistic : callable
        Statistic function
    

## Fitter._opt_method {lead}
a callable class

## Fitter.objective_function {doc}

        Function to minimize.

        Parameters
        ----------
        fps : list
            parameters returned by the fitter
        args : list
            [model, [other_args], [input coordinates]]
            other_args may include weights or any other quantities specific for
            a statistic

        Notes
        -----
        The list of arguments (args) is set in the `__call__` method.
        Fitters may overwrite this method, e.g. when statistic functions
        require other arguments.

        

## Fitter.__call__ {doc}

        This method performs the actual fitting and modifies the parameter list
        of a model.

        Fitter subclasses should implement this method.
        

## LinearLSQFitter {lead}
TODO: I have ongoing branch elsewhere that's refactoring this module so that
all the fitter classes in here are Fitter subclasses.  In the meantime we
need to specify that _FitterMeta is its metaclass.

## LinearLSQFitter {doc}

    A class performing a linear least square fitting.

    Uses `numpy.linalg.lstsq` to do the fitting.
    Given a model and data, fits the model to the data and changes the
    model's parameters. Keeps a dictionary of auxiliary fitting information.

    Notes
    -----
    Note that currently LinearLSQFitter does not support compound models.
    

## LinearLSQFitter._map_domain_window {doc}

        Maps domain into window for a polynomial model which has these
        attributes.
        

## LinearLSQFitter.__call__ {doc}

        Fit data to this model.

        Parameters
        ----------
        model : `~astropy.modeling.FittableModel`
            model to fit to x, y, z
        x : array
            Input coordinates
        y : array-like
            Input coordinates
        z : array-like (optional)
            Input coordinates.
            If the dependent (``y`` or ``z``) co-ordinate values are provided
            as a `numpy.ma.MaskedArray`, any masked points are ignored when
            fitting. Note that model set fitting is significantly slower when
            there are masked points (not just an empty mask), as the matrix
            equation has to be solved for each model separately when their
            co-ordinate grids differ.
        weights : array (optional)
            Weights for fitting.
            For data with Gaussian uncertainties, the weights should be
            1/sigma.
        rcond :  float, optional
            Cut-off ratio for small singular values of ``a``.
            Singular values are set to zero if they are smaller than ``rcond``
            times the largest singular value of ``a``.
        equivalencies : list or None, optional and keyword-only argument
            List of *additional* equivalencies that are should be applied in
            case x, y and/or z have units. Default is None.

        Returns
        -------
        model_copy : `~astropy.modeling.FittableModel`
            a copy of the input model with parameters set by the fitter
        

## LinearLSQFitter.__call__#if:has_fixed~1/assign:fixparam_indices {lead}
The list of fixed params is the complement of those being fitted:

## LinearLSQFitter.__call__#if:has_fixed~1/assign:fixparams {lead}
Construct matrix of user-fixed parameters that can be dotted with
the corresponding fit_deriv() terms, to evaluate corrections to
the dependent variable in order to fit only the remaining terms:

## LinearLSQFitter.__call__#if:len(farg) == 2/if:hasattr(model_copy, 'domain') {lead}
map domain into window

## LinearLSQFitter.__call__#if:len(farg) == 2/else/if:hasattr(model_copy, 'x_domain') {lead}
map domain into window

## LinearLSQFitter.__call__#if:len(farg) == 2/else/if:len(model_copy) > 1/assign:model_axis {lead}
Just to be explicit (rather than baking in False == 0):

## LinearLSQFitter.__call__#if:len(farg) == 2/else/if:len(model_copy) > 1/if:z.ndim > 2/assign:rhs~1 {lead}
For higher-dimensional z, flatten all the axes except the
dimension along which models are stacked and transpose so
the model axis is *last* (I think this resolves Erik's
pending generalization from 80a6f25a):

## LinearLSQFitter.__call__#if:len(farg) == 2/else/if:len(model_copy) > 1/if:z.ndim > 2/else/assign:rhs {lead}
This "else" seems to handle the corner case where the
user has already flattened x/y before attempting a 2D fit
but z has a second axis for the model set. NB. This is
~5-10x faster than using rollaxis.

## LinearLSQFitter.__call__#if:model_copy.col_fit_deriv {lead}
If the derivative is defined along rows (as with non-linear models)

## LinearLSQFitter.__call__#if:lhs.ndim > 2 {lead}
Some models (eg. Polynomial1D) don't flatten multi-dimensional inputs
when constructing their Vandermonde matrix, which can lead to obscure
failures below. Ultimately, np.linalg.lstsq can't handle >2D matrices,
so just raise a slightly more informative error when this happens:

## LinearLSQFitter.__call__#if:has_fixed~2 {lead}
Subtract any terms fixed by the user from (a copy of) the RHS, in
order to fit the remaining terms correctly:

## LinearLSQFitter.__call__#if:has_fixed~2/if:model_copy.col_fit_deriv/assign:fixderivs/arg:fixderivs {trail}
as for lhs above

## LinearLSQFitter.__call__#if:has_fixed~2/assign:rhs {trail}
evaluate user-fixed terms

## LinearLSQFitter.__call__#if:sum_of_implicit_terms is not None {lead}
Subtract any terms implicit in the model from the RHS, which, like
user-fixed terms, affect the dependent variable but are not fitted:

## LinearLSQFitter.__call__#if:sum_of_implicit_terms is not None/if:len(model_copy) > 1 {lead}
If we have a model set, the extra axis must be added to
sum_of_implicit_terms as its innermost dimension, to match the
dimensionality of rhs after _convert_input "rolls" it as needed
by np.linalg.lstsq. The vector then gets broadcast to the right
number of sets (columns). This assumes all the models share the
same input co-ordinates, as is currently the case.

## LinearLSQFitter.__call__#if:weights is not None/if:rhs.ndim == 2/assign:rhs {lead}
Don't modify in-place in case rhs was the original dependent
variable array

## LinearLSQFitter.__call__#if:len(model_copy) == 1 or not masked/assign:good {lead}
If we're fitting one or more models over a common set of points,
we only have to solve a single matrix equation, which is an order
of magnitude faster than calling lstsq() once per model below:

## LinearLSQFitter.__call__#if:len(model_copy) == 1 or not masked/assign:good {trail}
latter is a no-op

## LinearLSQFitter.__call__#if:len(model_copy) == 1 or not masked/assign:lacoef, resids, rank, sval {lead}
Solve for one or more models:

## LinearLSQFitter.__call__#if:len(model_copy) == 1 or not masked/else/assign:lacoef {lead}
Where fitting multiple models with masked pixels, initialize an
empty array of coefficients and populate it one model at a time.
The shape matches the number of coefficients from the Vandermonde
matrix and the number of models from the RHS:

## LinearLSQFitter.__call__#if:len(model_copy) == 1 or not masked/else/for:model_rhs, model_lacoef in zip(rhs.T, lacoef.T) {lead}
Loop over the models and solve for each one. By this point, the
model set axis is the second of two. Transpose rather than using,
say, np.moveaxis(array, -1, 0), since it's slightly faster and
lstsq can't handle >2D arrays anyway. This could perhaps be
optimized by collecting together models with identical masks
(eg. those with no rejected points) into one operation, though it
will still be relatively slow when calling lstsq repeatedly.

## LinearLSQFitter.__call__#if:len(model_copy) == 1 or not masked/else/for:model_rhs, model_lacoef in zip(rhs.T, lacoef.T)/assign:good {lead}
Cull masked points on both sides of the matrix equation:

## LinearLSQFitter.__call__#if:len(model_copy) == 1 or not masked/else/for:model_rhs, model_lacoef in zip(rhs.T, lacoef.T)/assign:t_coef, resids, rank, sval {lead}
Solve for this model:

## LinearLSQFitter.__call__#if:hasattr(model_copy, '_order') and rank != model_copy._order {lead}
TODO: Only Polynomial models currently have an _order attribute;
maybe change this to read isinstance(model, PolynomialBase)

## FittingWithOutlierRemoval {doc}

    This class combines an outlier removal technique with a fitting procedure.
    Basically, given a number of iterations ``niter``, outliers are removed
    and fitting is performed for each iteration.

    Parameters
    ----------
    fitter : An Astropy fitter
        An instance of any Astropy fitter, i.e., LinearLSQFitter,
        LevMarLSQFitter, SLSQPLSQFitter, SimplexLSQFitter, JointFitter. For
        model set fitting, this must understand masked input data (as
        indicated by the fitter class attribute ``supports_masked_input``).
    outlier_func : function
        A function for outlier removal.
        If this accepts an ``axis`` parameter like the `numpy` functions, the
        appropriate value will be supplied automatically when fitting model
        sets (unless overridden in ``outlier_kwargs``), to find outliers for
        each model separately; otherwise, the same filtering must be performed
        in a loop over models, which is almost an order of magnitude slower.
    niter : int (optional)
        Number of iterations.
    outlier_kwargs : dict (optional)
        Keyword arguments for outlier_func.
    

## FittingWithOutlierRemoval.__call__ {doc}

        Parameters
        ----------
        model : `~astropy.modeling.FittableModel`
            An analytic model which will be fit to the provided data.
            This also contains the initial guess for an optimization
            algorithm.
        x : array-like
            Input coordinates.
        y : array-like
            Data measurements (1D case) or input coordinates (2D case).
        z : array-like (optional)
            Data measurements (2D case).
        weights : array-like (optional)
            Weights to be passed to the fitter.
        kwargs : dict (optional)
            Keyword arguments to be passed to the fitter.

        Returns
        -------
        filtered_data : numpy.ma.core.MaskedArray
            Data used to perform the fitting after outlier removal.
        fitted_model : `~astropy.modeling.FittableModel`
            Fitted model after outlier removal.
        

## FittingWithOutlierRemoval.__call__#if:len(model) == 1 {lead}
For single models, the data get filtered here at each iteration and
then passed to the fitter, which is the historical behaviour and
works even for fitters that don't understand masked arrays. For model
sets, the fitter must be able to filter masked data internally,
because fitters require a single set of x/y co-ordinates whereas the
eliminated points can vary between models. To avoid this limitation,
we could fall back to looping over individual model fits, but it
would likely be fiddly and involve even more overhead (and the
non-linear fitters don't work with model sets anyway, as of writing).

## FittingWithOutlierRemoval.__call__#if:len(model) == 1/else/assign:model_set_axis {lead}
Fitters use their input model's model_set_axis to determine how
their input data are stacked:

## FittingWithOutlierRemoval.__call__#if:z is None {lead}
Construct input co-ordinate tuples for fitters & models that are
appropriate for the dimensionality being fitted:

## FittingWithOutlierRemoval.__call__#if:model_set_axis is not None {lead}
For model sets, construct a numpy-standard "axis" tuple for the
outlier function, to treat each model separately (if supported):

## FittingWithOutlierRemoval.__call__#if:model_set_axis is not None/if:'axis' not in self.outlier_kwargs {trail}
allow user override

## FittingWithOutlierRemoval.__call__#if:model_set_axis is not None/if:'axis' not in self.outlier_kwargs/assign:self.outlier_kwargs['axis'] {lead}
This also works for False (like model instantiation):

## FittingWithOutlierRemoval.__call__#assign:fitted_model {lead}
Starting fit, prior to iteration and masking:

## FittingWithOutlierRemoval.__call__#for:n in range(self.niter) {lead}
Perform the iterative fitting:
TO DO: add a stopping criterion when results aren't changing?

## FittingWithOutlierRemoval.__call__#for:n in range(self.niter)/assign:model_vals {lead}
(Re-)evaluate the last model:

## FittingWithOutlierRemoval.__call__#for:n in range(self.niter)/if:not loop {lead}
Determine the outliers:

## FittingWithOutlierRemoval.__call__#for:n in range(self.niter)/if:not loop/try {lead}
Pass axis parameter if outlier_func accepts it, otherwise
prepare for looping over models:

## FittingWithOutlierRemoval.__call__#for:n in range(self.niter)/if:not loop/try/except:TypeError {lead}
If this happens to catch an error with a parameter other
than axis, the next attempt will fail accordingly:

## FittingWithOutlierRemoval.__call__#for:n in range(self.niter)/if:not loop/try/except:TypeError/if:model_set_axis is None/else/assign:filtered_data {lead}
Construct MaskedArray to hold filtered values:

## FittingWithOutlierRemoval.__call__#for:n in range(self.niter)/if:not loop/try/except:TypeError/if:model_set_axis is None/else/if:filtered_data.mask is np.ma.nomask {lead}
Make sure the mask is an array, not just nomask:

## FittingWithOutlierRemoval.__call__#for:n in range(self.niter)/if:not loop/try/except:TypeError/if:model_set_axis is None/else/assign:data_T {lead}
Get views transposed appropriately for iteration
over the set (handling data & mask separately due to
NumPy issue #8506):

## FittingWithOutlierRemoval.__call__#for:n in range(self.niter)/if:loop/call:warnings.warn {lead}
Issue speed warning after the fact, so it only shows up when
the TypeError is genuinely due to the axis argument.

## FittingWithOutlierRemoval.__call__#for:n in range(self.niter)/assign:filtered_data {lead}
Recombine newly-masked residuals with model to get masked values:

## FittingWithOutlierRemoval.__call__#for:n in range(self.niter)/if:model_set_axis is None {lead}
Re-fit the data after filtering, passing masked/unmasked values
for single models / sets, respectively:

## LevMarLSQFitter {doc}

    Levenberg-Marquardt algorithm and least squares statistic.

    Attributes
    ----------
    fit_info : dict
        The `scipy.optimize.leastsq` result for the most recent fit (see
        notes).

    Notes
    -----
    The ``fit_info`` dictionary contains the values returned by
    `scipy.optimize.leastsq` for the most recent fit, including the values from
    the ``infodict`` dictionary it returns. See the `scipy.optimize.leastsq`
    documentation for details on the meaning of these values. Note that the
    ``x`` return value is *not* included (as it is instead the parameter values
    of the returned model).

    Additionally, one additional element of ``fit_info`` is computed whenever a
    model is fit, with the key 'param_cov'. The corresponding value is the
    covariance matrix of the parameters as a 2D numpy array.  The order of the
    matrix elements matches the order of the parameters in the fitted model
    (i.e., the same order as ``model.param_names``).
    

## LevMarLSQFitter.objective_function {doc}

        Function to minimize.

        Parameters
        ----------
        fps : list
            parameters returned by the fitter
        args : list
            [model, [weights], [input coordinates]]
        

## LevMarLSQFitter.__call__ {doc}

        Fit data to this model.

        Parameters
        ----------
        model : `~astropy.modeling.FittableModel`
            model to fit to x, y, z
        x : array
           input coordinates
        y : array
           input coordinates
        z : array (optional)
           input coordinates
        weights : array (optional)
            Weights for fitting.
            For data with Gaussian uncertainties, the weights should be
            1/sigma.
        maxiter : int
            maximum number of iterations
        acc : float
            Relative error desired in the approximate solution
        epsilon : float
            A suitable step length for the forward-difference
            approximation of the Jacobian (if model.fjac=None). If
            epsfcn is less than the machine precision, it is
            assumed that the relative errors in the functions are
            of the order of the machine precision.
        estimate_jacobian : bool
            If False (default) and if the model has a fit_deriv method,
            it will be used. Otherwise the Jacobian will be estimated.
            If True, the Jacobian will be estimated in any case.
        equivalencies : list or None, optional and keyword-only argument
            List of *additional* equivalencies that are should be applied in
            case x, y and/or z have units. Default is None.

        Returns
        -------
        model_copy : `~astropy.modeling.FittableModel`
            a copy of the input model with parameters set by the fitter
        

## LevMarLSQFitter.__call__#if:(len(y) > len(init_values)) and cov_x is not None {lead}
now try to compute the true covariance matrix

## LevMarLSQFitter._wrap_deriv {doc}

        Wraps the method calculating the Jacobian of the function to account
        for model constraints.

        `scipy.optimize.leastsq` expects the function derivative to have the
        above signature (parlist, (argtuple)). In order to accommodate model
        constraints, instead of using p directly, we set the parameter list in
        this function.
        

## LevMarLSQFitter._wrap_deriv#if:any(model.fixed.values()) or any(model.tied.values())/call:_fitter_to_model_params {lead}
update the parameters with the current values from the fitter

## SLSQPLSQFitter {doc}

    SLSQP optimization algorithm and least squares statistic.


    Raises
    ------
    ModelLinearityError
        A linear model is passed to a nonlinear fitter

    

## SLSQPLSQFitter.__call__ {doc}

        Fit data to this model.

        Parameters
        ----------
        model : `~astropy.modeling.FittableModel`
            model to fit to x, y, z
        x : array
            input coordinates
        y : array
            input coordinates
        z : array (optional)
            input coordinates
        weights : array (optional)
            Weights for fitting.
            For data with Gaussian uncertainties, the weights should be
            1/sigma.
        kwargs : dict
            optional keyword arguments to be passed to the optimizer or the statistic

        verblevel : int
            0-silent
            1-print summary upon completion,
            2-print summary after each iteration
        maxiter : int
            maximum number of iterations
        epsilon : float
            the step size for finite-difference derivative estimates
        acc : float
            Requested accuracy
        equivalencies : list or None, optional and keyword-only argument
            List of *additional* equivalencies that are should be applied in
            case x, y and/or z have units. Default is None.

        Returns
        -------
        model_copy : `~astropy.modeling.FittableModel`
            a copy of the input model with parameters set by the fitter
        

## SimplexLSQFitter {doc}


    Simplex algorithm and least squares statistic.

    Raises
    ------
    ModelLinearityError
        A linear model is passed to a nonlinear fitter

    

## SimplexLSQFitter.__call__ {doc}

        Fit data to this model.

        Parameters
        ----------
        model : `~astropy.modeling.FittableModel`
            model to fit to x, y, z
        x : array
            input coordinates
        y : array
            input coordinates
        z : array (optional)
            input coordinates
        weights : array (optional)
            Weights for fitting.
            For data with Gaussian uncertainties, the weights should be
            1/sigma.
        kwargs : dict
            optional keyword arguments to be passed to the optimizer or the statistic

        maxiter : int
            maximum number of iterations
        acc : float
            Relative error in approximate solution
        equivalencies : list or None, optional and keyword-only argument
            List of *additional* equivalencies that are should be applied in
            case x, y and/or z have units. Default is None.

        Returns
        -------
        model_copy : `~astropy.modeling.FittableModel`
            a copy of the input model with parameters set by the fitter
        

## JointFitter {doc}

    Fit models which share a parameter.

    For example, fit two gaussians to two data sets but keep
    the FWHM the same.

    Parameters
    ----------
    models : list
        a list of model instances
    jointparameters : list
        a list of joint parameters
    initvals : list
        a list of initial values
    

## JointFitter.modeldims {lead}
a list of model.n_inputs

## JointFitter.ndim {lead}
sum all model dimensions

## JointFitter.objective_function {doc}

        Function to minimize.

        Parameters
        ----------
        fps : list
            the fitted parameters - result of an one iteration of the
            fitting algorithm
        args : dict
            tuple of measured and input coordinates
            args is always passed as a tuple from optimize.leastsq
        

## JointFitter.objective_function#assign:jointfitparams {lead}
make a separate list of the joint fitted parameters

## JointFitter.objective_function#for:model in self.models/assign:numfp {lead}
separate each model separately fitted parameters

## JointFitter.objective_function#for:model in self.models/assign:mparams {lead}
recreate the model parameters

## JointFitter.objective_function#for:model in self.models/for:param_name in model.param_names/if:param_name in joint_params/call:mparams.extend {lead}
should do this with slices in case the
parameter is not a number

## JointFitter.__call__ {doc}

        Fit data to these models keeping some of the parameters common to the
        two models.
        

## JointFitter.__call__#assign:jointfitparams {lead}
make a separate list of the joint fitted parameters

## JointFitter.__call__#for:model in self.models/assign:joint_params {lead}
extract each model's fitted parameters

## JointFitter.__call__#for:model in self.models/assign:mparams {lead}
recreate the model parameters

## JointFitter.__call__#for:model in self.models/for:param_name in model.param_names/if:param_name in joint_params/call:mparams.extend {lead}
should do this with slices in case the parameter
is not a number

## _convert_input {doc}
Convert inputs to float arrays.

## _convert_input#if:n_models > 1 {lead}
For compatibility with how the linear fitter code currently expects to
work, shift the dependent variable's axes to the expected locations

## _convert_input#if:n_models > 1/if:z is None/assign:y {lead}
For a 1-D model the y coordinate's model-set-axis is expected to
be last, so that its first dimension is the same length as the x
coordinates.  This is in line with the expectations of
numpy.linalg.lstsq:
http://docs.scipy.org/doc/numpy/reference/generated/numpy.linalg.lstsq.html
That is, each model should be represented by a column.  TODO:
Obviously this is a detail of np.linalg.lstsq and should be
handled specifically by any fitters that use it...

## _convert_input#if:n_models > 1/if:z is None/else/assign:z_shape {lead}
Shape of z excluding model_set_axis

## _fitter_to_model_params {lead}
TODO: These utility functions are really particular to handling
bounds/tied/fixed constraints for scipy.optimize optimizers that do not
support them inherently; this needs to be reworked to be clear about this
distinction (and the fact that these are not necessarily applicable to any
arbitrary fitter--as evidenced for example by the fact that JointFitter has
its own versions of these)
TODO: Most of this code should be entirely rewritten; it should not be as
inefficient as it is.

## _fitter_to_model_params {doc}

    Constructs the full list of model parameters from the fitted and
    constrained parameters.
    

## _fitter_to_model_params#if:not (has_tied or has_fixed or has_bound)/assign:model.parameters {lead}
We can just assign directly

## _fitter_to_model_params#for:idx, name in enumerate(model.param_names)/assign:size {lead}
This is determining which range of fps (the fitted parameters) maps
to parameters of the model

## _fitter_to_model_params#for:idx, name in enumerate(model.param_names)/if:model.bounds[name] != (None, None) {lead}
Check bounds constraints

## _fitter_to_model_params#if:has_tied {lead}
This has to be done in a separate loop due to how tied parameters are
currently evaluated (the fitted parameters need to actually be *set* on
the model first, for use in evaluating the "tied" expression--it might be
better to change this at some point

## _model_to_fit_params {doc}

    Convert a model instance's parameter array to an array that can be used
    with a fitter that doesn't natively support fixed or tied parameters.
    In particular, it removes fixed/tied parameters from the parameter
    array.

    These may be a subset of the model parameters, if some of them are held
    constant or tied.
    

## _validate_constraints {doc}
Make sure model constraints are supported by the current fitter.

## _validate_model {doc}

    Check that model and fitter are compatible and return a copy of the model.
    

## _validate_model#if:model.linear/elif:len(model) != 1/raise:ValueError {lead}
for now only single data sets ca be fitted

## populate_entry_points {doc}

    This injects entry points into the `astropy.modeling.fitting` namespace.
    This provides a means of inserting a fitting routine without requirement
    of it being merged into astropy's core.

    Parameters
    ----------

    entry_points : a list of `~pkg_resources.EntryPoint`
                  entry_points are objects which encapsulate
                  importable objects and are defined on the
                  installation of a package.
    Notes
    -----
    An explanation of entry points can be found `here <http://setuptools.readthedocs.io/en/latest/setuptools.html#dynamic-discovery-of-services-and-plugins>`

    

## populate_entry_points#for:entry_point in entry_points/try/except:Exception/call:warnings.warn {lead}
This stops the fitting from choking if an entry_point produces an error.

## <module>#if:HAS_PKG {lead}
this is so fitting doesn't choke if pkg_resources doesn't exist
