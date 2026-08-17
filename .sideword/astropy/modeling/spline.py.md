---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}
Spline models and fitters.

## _Spline {doc}
Base class for spline models.

## _Spline.__init__#call:self._create_optional_inputs {lead}
Hack to allow an optional model argument

## _Spline.param_names {doc}

        Coefficient names generated based on the spline's degree and
        number of knots.
        

## _Spline.evaluate {doc}
Extract the optional kwargs passed to call.

## _Spline.evaluate#for:arg in self.optional_inputs/if:arg in kwargs/assign:optional_inputs[arg] {lead}
Options passed in

## _Spline.evaluate#for:arg in self.optional_inputs/if:arg in kwargs/elif:getattr(self, attribute) is not None/assign:optional_inputs[arg] {lead}
No options passed in and Options set

## _Spline.evaluate#for:arg in self.optional_inputs/if:arg in kwargs/else/assign:optional_inputs[arg] {lead}
No options passed in and No options set

## _Spline.__call__ {doc}

        Make model callable to model evaluation.
        

## _Spline.__call__#assign:kwargs {lead}
Hack to allow an optional model argument

## _Spline._create_parameter {doc}

        Create a spline parameter linked to an attribute array.

        Parameters
        ----------
        name : str
            Name for the parameter
        index : int
            The index of the parameter in the array
        attr : str
            The name for the attribute array
        fixed : optional, bool
            If the parameter should be fixed or not
        

## _Spline._create_parameter#param:self {post}
Hack to allow parameters and attribute array to freely exchange values
  _getter forces reading value from attribute array
  _setter forces setting value to attribute array

## _Spline._create_parameter#assign:param.model {lead}
setter/getter wrapper for parameters in this case require the
parameter to have a reference back to its parent model

## _Spline._create_parameter#assign:self.__dict__[name] {lead}
Add parameter to model

## _Spline._create_parameters {doc}

        Create a spline parameters linked to an attribute array for all
        elements in that array.

        Parameters
        ----------
        base_name : str
            Base name for the parameters
        attr : str
            The name for the attribute array
        fixed : optional, bool
            If the parameters should be fixed or not
        

## _Spline._init_spline#call:self._initialize_parameters {lead}
fill _parameters and related attributes

## _Spline._init_spline#assign:_ {lead}
Calling this will properly fill the _parameter vector, which is
  used directly sometimes without being properly filled.

## Spline1D.t~1 {doc}

        The knots vector.
        

## Spline1D.t_interior {doc}

        The interior knots.
        

## Spline1D.c~1 {doc}

        The coefficients vector.
        

## Spline1D.degree {doc}

        The degree of the spline polynomials.
        

## Spline1D.tck~1 {doc}

        Scipy 'tck' tuple representation.
        

## Spline1D.tck~2#assign:_ {lead}
Calling this will properly fill the _parameter vector, which is
  used directly sometimes without being properly filled.

## Spline1D.bspline~1 {doc}

        Scipy bspline object representation.
        

## Spline1D.knots {doc}

        Dictionary of knot parameters.
        

## Spline1D.user_knots~1 {doc}
If the knots have been supplied by the user.

## Spline1D.coeffs {doc}

        Dictionary of coefficient parameters.
        

## Spline1D._init_knots#expr:self.bspline {lead}
check that knots form a viable spline

## Spline1D._init_coeffs#expr:self.bspline {lead}
check that coeffs form a viable spline

## Spline1D.evaluate {doc}

        Evaluate the spline.

        Parameters
        ----------
        x :
            (positional) The points where the model is evaluating the spline at
        nu : optional
            (kwarg) The derivative of the spline for evaluation, 0 <= nu <= degree + 1.
            Default: 0.
        

## Spline1D.derivative {doc}

        Create a spline that is the derivative of this one.

        Parameters
        ----------
        nu : int, optional
            Derivative order, default is 1.
        

## Spline1D.antiderivative {doc}

        Create a spline that is an antiderivative of this one.

        Parameters
        ----------
        nu : int, optional
            Antiderivative order, default is 1.

        Notes
        -----
        Assumes constant of integration is 0
        

## _SplineFitter {doc}

    Base Spline Fitter.
    

## SplineInterpolateFitter {doc}

    Fit an interpolating spline.
    

## SplineSmoothingFitter {doc}

    Fit a smoothing spline.
    

## SplineExactKnotsFitter {doc}

    Fit a spline using least-squares regression.
    

## SplineSplrepFitter {doc}

    Fit a spline using the `scipy.interpolate.splrep` function interface.
    
