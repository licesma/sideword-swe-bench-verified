---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}
Mathematical models.

## GAUSSIAN_SIGMA_TO_FWHM {lead}
Note that we define this here rather than using the value defined in
astropy.stats to avoid importing astropy.stats every time astropy.modeling
is loaded.

## Gaussian1D.stddev {lead}
Ensure stddev makes sense if its bounds are not explicitly set.
stddev must be non-zero and positive.

## Gaussian1D.fwhm {doc}
Gaussian full width at half maximum.

## Gaussian1D.evaluate {doc}

        Gaussian1D model function.
        

## Gaussian1D.fit_deriv {doc}

        Gaussian1D model function derivatives.
        

## Gaussian2D {doc}

    Two dimensional Gaussian model.

    Parameters
    ----------
    amplitude : float or `~astropy.units.Quantity`.
        Amplitude (peak value) of the Gaussian.
    x_mean : float or `~astropy.units.Quantity`.
        Mean of the Gaussian in x.
    y_mean : float or `~astropy.units.Quantity`.
        Mean of the Gaussian in y.
    x_stddev : float or `~astropy.units.Quantity` or None.
        Standard deviation of the Gaussian in x before rotating by theta. Must
        be None if a covariance matrix (``cov_matrix``) is provided. If no
        ``cov_matrix`` is given, ``None`` means the default value (1).
    y_stddev : float or `~astropy.units.Quantity` or None.
        Standard deviation of the Gaussian in y before rotating by theta. Must
        be None if a covariance matrix (``cov_matrix``) is provided. If no
        ``cov_matrix`` is given, ``None`` means the default value (1).
    theta : float or `~astropy.units.Quantity`, optional.
        The rotation angle as an angular quantity
        (`~astropy.units.Quantity` or `~astropy.coordinates.Angle`)
        or a value in radians (as a float). The rotation angle
        increases counterclockwise. Must be `None` if a covariance matrix
        (``cov_matrix``) is provided. If no ``cov_matrix`` is given,
        `None` means the default value (0).
    cov_matrix : ndarray, optional
        A 2x2 covariance matrix. If specified, overrides the ``x_stddev``,
        ``y_stddev``, and ``theta`` defaults.

    Notes
    -----
    Either all or none of input ``x, y``, ``[x,y]_mean`` and ``[x,y]_stddev``
    must be provided consistently with compatible units or as unitless numbers.

    Model formula:

        .. math::

            f(x, y) = A e^{-a\left(x - x_{0}\right)^{2}  -b\left(x - x_{0}\right)
            \left(y - y_{0}\right)  -c\left(y - y_{0}\right)^{2}}

    Using the following definitions:

        .. math::
            a = \left(\frac{\cos^{2}{\left (\theta \right )}}{2 \sigma_{x}^{2}} +
            \frac{\sin^{2}{\left (\theta \right )}}{2 \sigma_{y}^{2}}\right)

            b = \left(\frac{\sin{\left (2 \theta \right )}}{2 \sigma_{x}^{2}} -
            \frac{\sin{\left (2 \theta \right )}}{2 \sigma_{y}^{2}}\right)

            c = \left(\frac{\sin^{2}{\left (\theta \right )}}{2 \sigma_{x}^{2}} +
            \frac{\cos^{2}{\left (\theta \right )}}{2 \sigma_{y}^{2}}\right)

    If using a ``cov_matrix``, the model is of the form:
        .. math::
            f(x, y) = A e^{-0.5 \left(
                    \vec{x} - \vec{x}_{0}\right)^{T} \Sigma^{-1} \left(\vec{x} - \vec{x}_{0}
                \right)}

    where :math:`\vec{x} = [x, y]`, :math:`\vec{x}_{0} = [x_{0}, y_{0}]`,
    and :math:`\Sigma` is the covariance matrix:

        .. math::
            \Sigma = \left(\begin{array}{ccc}
            \sigma_x^2               & \rho \sigma_x \sigma_y \\
            \rho \sigma_x \sigma_y   & \sigma_y^2
            \end{array}\right)

    :math:`\rho` is the correlation between ``x`` and ``y``, which should
    be between -1 and +1.  Positive correlation corresponds to a
    ``theta`` in the range 0 to 90 degrees.  Negative correlation
    corresponds to a ``theta`` in the range of 0 to -90 degrees.

    See [1]_ for more details about the 2D Gaussian function.

    See Also
    --------
    Gaussian1D, Box2D, Moffat2D

    References
    ----------
    .. [1] https://en.wikipedia.org/wiki/Gaussian_function
    

## Gaussian2D.__init__#if:cov_matrix is None/else/assign:cov_matrix {lead}
Compute principle coordinate system transformation

## Gaussian2D.__init__#call:kwargs.setdefault {lead}
Ensure stddev makes sense if its bounds are not explicitly set.
stddev must be non-zero and positive.
TODO: Investigate why setting this in Parameter above causes
      convolution tests to hang.

## Gaussian2D.x_fwhm {doc}
Gaussian full width at half maximum in X.

## Gaussian2D.y_fwhm {doc}
Gaussian full width at half maximum in Y.

## Gaussian2D.evaluate {doc}
Two dimensional Gaussian function

## Gaussian2D.fit_deriv {doc}
Two dimensional Gaussian function derivative with respect to parameters

## Gaussian2D._parameter_units_for_data_units#if:inputs_unit[self.inputs[0]] != inputs_unit[self.inputs[1]] {lead}
Note that here we need to make sure that x and y are in the same
units otherwise this can lead to issues since rotation is not well
defined.

## Shift {doc}

    Shift a coordinate.

    Parameters
    ----------
    offset : float
        Offset to add to a coordinate.
    

## Shift.inverse {doc}
One dimensional inverse Shift model function

## Shift.evaluate {doc}
One dimensional Shift model function

## Shift.sum_of_implicit_terms {doc}
Evaluate the implicit term (x) of one dimensional Shift model

## Shift.fit_deriv {doc}
One dimensional Shift model derivative with respect to parameter

## Scale {doc}

    Multiply a model by a dimensionless factor.

    Parameters
    ----------
    factor : float
        Factor by which to scale a coordinate.

    Notes
    -----

    If ``factor`` is a `~astropy.units.Quantity` then the units will be
    stripped before the scaling operation.

    

## Scale.inverse {doc}
One dimensional inverse Scale model function

## Scale.evaluate {doc}
One dimensional Scale model function

## Scale.fit_deriv {doc}
One dimensional Scale model derivative with respect to parameter

## Multiply {doc}

    Multiply a model by a quantity or number.

    Parameters
    ----------
    factor : float
        Factor by which to multiply a coordinate.
    

## Multiply.inverse {doc}
One dimensional inverse multiply model function

## Multiply.evaluate {doc}
One dimensional multiply model function

## Multiply.fit_deriv {doc}
One dimensional multiply model derivative with respect to parameter

## RedshiftScaleFactor {doc}

    One dimensional redshift scale factor model.

    Parameters
    ----------
    z : float
        Redshift value.

    Notes
    -----
    Model formula:

        .. math:: f(x) = x (1 + z)
    

## RedshiftScaleFactor.evaluate {doc}
One dimensional RedshiftScaleFactor model function

## RedshiftScaleFactor.fit_deriv {doc}
One dimensional RedshiftScaleFactor model derivative

## RedshiftScaleFactor.inverse {doc}
Inverse RedshiftScaleFactor model

## Sersic1D {doc}

    One dimensional Sersic surface brightness profile.

    Parameters
    ----------
    amplitude : float
        Surface brightness at r_eff.
    r_eff : float
        Effective (half-light) radius
    n : float
        Sersic Index.

    See Also
    --------
    Gaussian1D, Moffat1D, Lorentz1D

    Notes
    -----
    Model formula:

    .. math::

        I(r)=I_e\exp\left\{-b_n\left[\left(\frac{r}{r_{e}}\right)^{(1/n)}-1\right]\right\}

    The constant :math:`b_n` is defined such that :math:`r_e` contains half the total
    luminosity, and can be solved for numerically.

    .. math::

        \Gamma(2n) = 2\gamma (b_n,2n)

    Examples
    --------
    .. plot::
        :include-source:

        import numpy as np
        from astropy.modeling.models import Sersic1D
        import matplotlib.pyplot as plt

        plt.figure()
        plt.subplot(111, xscale='log', yscale='log')
        s1 = Sersic1D(amplitude=1, r_eff=5)
        r=np.arange(0, 100, .01)

        for n in range(1, 10):
             s1.n = n
             plt.plot(r, s1(r), color=str(float(n) / 15))

        plt.axis([1e-1, 30, 1e-2, 1e3])
        plt.xlabel('log Radius')
        plt.ylabel('log Surface Brightness')
        plt.text(.25, 1.5, 'n=1')
        plt.text(.25, 300, 'n=10')
        plt.xticks([])
        plt.yticks([])
        plt.show()

    References
    ----------
    .. [1] http://ned.ipac.caltech.edu/level5/March05/Graham/Graham2.html
    

## Sersic1D.evaluate {doc}
One dimensional Sersic profile function.

## _Trigonometric1D {doc}

    Base class for one dimensional trigonometric and inverse trigonometric models

    Parameters
    ----------
    amplitude : float
        Oscillation amplitude
    frequency : float
        Oscillation frequency
    phase : float
        Oscillation phase
    

## Sine1D {doc}

    One dimensional Sine model.

    Parameters
    ----------
    amplitude : float
        Oscillation amplitude
    frequency : float
        Oscillation frequency
    phase : float
        Oscillation phase

    See Also
    --------
    ArcSine1D, Cosine1D, Tangent1D, Const1D, Linear1D


    Notes
    -----
    Model formula:

        .. math:: f(x) = A \\sin(2 \\pi f x + 2 \\pi p)

    Examples
    --------
    .. plot::
        :include-source:

        import numpy as np
        import matplotlib.pyplot as plt

        from astropy.modeling.models import Sine1D

        plt.figure()
        s1 = Sine1D(amplitude=1, frequency=.25)
        r=np.arange(0, 10, .01)

        for amplitude in range(1,4):
             s1.amplitude = amplitude
             plt.plot(r, s1(r), color=str(0.25 * amplitude), lw=2)

        plt.axis([0, 10, -5, 5])
        plt.show()
    

## Sine1D.evaluate {doc}
One dimensional Sine model function

## Sine1D.evaluate#assign:argument {lead}
Note: If frequency and x are quantities, they should normally have
inverse units, so that argument ends up being dimensionless. However,
np.sin of a dimensionless quantity will crash, so we remove the
quantity-ness from argument in this case (another option would be to
multiply by * u.rad but this would be slower overall).

## Sine1D.fit_deriv {doc}
One dimensional Sine model derivative

## Sine1D.inverse {doc}
One dimensional inverse of Sine

## Cosine1D {doc}

    One dimensional Cosine model.

    Parameters
    ----------
    amplitude : float
        Oscillation amplitude
    frequency : float
        Oscillation frequency
    phase : float
        Oscillation phase

    See Also
    --------
    ArcCosine1D, Sine1D, Tangent1D, Const1D, Linear1D


    Notes
    -----
    Model formula:

        .. math:: f(x) = A \\cos(2 \\pi f x + 2 \\pi p)

    Examples
    --------
    .. plot::
        :include-source:

        import numpy as np
        import matplotlib.pyplot as plt

        from astropy.modeling.models import Cosine1D

        plt.figure()
        s1 = Cosine1D(amplitude=1, frequency=.25)
        r=np.arange(0, 10, .01)

        for amplitude in range(1,4):
             s1.amplitude = amplitude
             plt.plot(r, s1(r), color=str(0.25 * amplitude), lw=2)

        plt.axis([0, 10, -5, 5])
        plt.show()
    

## Cosine1D.evaluate {doc}
One dimensional Cosine model function

## Cosine1D.evaluate#assign:argument {lead}
Note: If frequency and x are quantities, they should normally have
inverse units, so that argument ends up being dimensionless. However,
np.sin of a dimensionless quantity will crash, so we remove the
quantity-ness from argument in this case (another option would be to
multiply by * u.rad but this would be slower overall).

## Cosine1D.fit_deriv {doc}
One dimensional Cosine model derivative

## Cosine1D.inverse {doc}
One dimensional inverse of Cosine

## Tangent1D {doc}

    One dimensional Tangent model.

    Parameters
    ----------
    amplitude : float
        Oscillation amplitude
    frequency : float
        Oscillation frequency
    phase : float
        Oscillation phase

    See Also
    --------
    Sine1D, Cosine1D, Const1D, Linear1D


    Notes
    -----
    Model formula:

        .. math:: f(x) = A \\tan(2 \\pi f x + 2 \\pi p)

    Note that the tangent function is undefined for inputs of the form
    pi/2 + n*pi for all integers n. Thus thus the default bounding box
    has been restricted to:

        .. math:: [(-1/4 - p)/f, (1/4 - p)/f]

    which is the smallest interval for the tangent function to be continuous
    on.

    Examples
    --------
    .. plot::
        :include-source:

        import numpy as np
        import matplotlib.pyplot as plt

        from astropy.modeling.models import Tangent1D

        plt.figure()
        s1 = Tangent1D(amplitude=1, frequency=.25)
        r=np.arange(0, 10, .01)

        for amplitude in range(1,4):
             s1.amplitude = amplitude
             plt.plot(r, s1(r), color=str(0.25 * amplitude), lw=2)

        plt.axis([0, 10, -5, 5])
        plt.show()
    

## Tangent1D.evaluate {doc}
One dimensional Tangent model function

## Tangent1D.evaluate#assign:argument {lead}
Note: If frequency and x are quantities, they should normally have
inverse units, so that argument ends up being dimensionless. However,
np.sin of a dimensionless quantity will crash, so we remove the
quantity-ness from argument in this case (another option would be to
multiply by * u.rad but this would be slower overall).

## Tangent1D.fit_deriv {doc}
One dimensional Tangent model derivative

## Tangent1D.inverse {doc}
One dimensional inverse of Tangent

## Tangent1D.bounding_box {doc}

        Tuple defining the default ``bounding_box`` limits,
        ``(x_low, x_high)``
        

## _InverseTrigonometric1D {doc}

    Base class for one dimensional inverse trigonometric models
    

## ArcSine1D {doc}

    One dimensional ArcSine model returning values between -pi/2 and pi/2
    only.

    Parameters
    ----------
    amplitude : float
        Oscillation amplitude for corresponding Sine
    frequency : float
        Oscillation frequency for corresponding Sine
    phase : float
        Oscillation phase for corresponding Sine

    See Also
    --------
    Sine1D, ArcCosine1D, ArcTangent1D


    Notes
    -----
    Model formula:

        .. math:: f(x) = ((arcsin(x / A) / 2pi) - p) / f

    The arcsin function being used for this model will only accept inputs
    in [-A, A]; otherwise, a runtime warning will be thrown and the result
    will be NaN. To avoid this, the bounding_box has been properly set to
    accommodate this; therefore, it is recommended that this model always
    be evaluated with the ``with_bounding_box=True`` option.

    Examples
    --------
    .. plot::
        :include-source:

        import numpy as np
        import matplotlib.pyplot as plt

        from astropy.modeling.models import ArcSine1D

        plt.figure()
        s1 = ArcSine1D(amplitude=1, frequency=.25)
        r=np.arange(-1, 1, .01)

        for amplitude in range(1,4):
             s1.amplitude = amplitude
             plt.plot(r, s1(r), color=str(0.25 * amplitude), lw=2)

        plt.axis([-1, 1, -np.pi/2, np.pi/2])
        plt.show()
    

## ArcSine1D.evaluate {doc}
One dimensional ArcSine model function

## ArcSine1D.evaluate#param:x {post}
Note: If frequency and x are quantities, they should normally have
inverse units, so that argument ends up being dimensionless. However,
np.sin of a dimensionless quantity will crash, so we remove the
quantity-ness from argument in this case (another option would be to
multiply by * u.rad but this would be slower overall).

## ArcSine1D.fit_deriv {doc}
One dimensional ArcSine model derivative

## ArcSine1D.bounding_box {doc}

        Tuple defining the default ``bounding_box`` limits,
        ``(x_low, x_high)``
        

## ArcSine1D.inverse {doc}
One dimensional inverse of ArcSine

## ArcCosine1D {doc}

    One dimensional ArcCosine returning values between 0 and pi only.


    Parameters
    ----------
    amplitude : float
        Oscillation amplitude for corresponding Cosine
    frequency : float
        Oscillation frequency for corresponding Cosine
    phase : float
        Oscillation phase for corresponding Cosine

    See Also
    --------
    Cosine1D, ArcSine1D, ArcTangent1D


    Notes
    -----
    Model formula:

        .. math:: f(x) = ((arccos(x / A) / 2pi) - p) / f

    The arccos function being used for this model will only accept inputs
    in [-A, A]; otherwise, a runtime warning will be thrown and the result
    will be NaN. To avoid this, the bounding_box has been properly set to
    accommodate this; therefore, it is recommended that this model always
    be evaluated with the ``with_bounding_box=True`` option.

    Examples
    --------
    .. plot::
        :include-source:

        import numpy as np
        import matplotlib.pyplot as plt

        from astropy.modeling.models import ArcCosine1D

        plt.figure()
        s1 = ArcCosine1D(amplitude=1, frequency=.25)
        r=np.arange(-1, 1, .01)

        for amplitude in range(1,4):
             s1.amplitude = amplitude
             plt.plot(r, s1(r), color=str(0.25 * amplitude), lw=2)

        plt.axis([-1, 1, 0, np.pi])
        plt.show()
    

## ArcCosine1D.evaluate {doc}
One dimensional ArcCosine model function

## ArcCosine1D.evaluate#param:x {post}
Note: If frequency and x are quantities, they should normally have
inverse units, so that argument ends up being dimensionless. However,
np.sin of a dimensionless quantity will crash, so we remove the
quantity-ness from argument in this case (another option would be to
multiply by * u.rad but this would be slower overall).

## ArcCosine1D.fit_deriv {doc}
One dimensional ArcCosine model derivative

## ArcCosine1D.bounding_box {doc}

        Tuple defining the default ``bounding_box`` limits,
        ``(x_low, x_high)``
        

## ArcCosine1D.inverse {doc}
One dimensional inverse of ArcCosine

## ArcTangent1D {doc}

    One dimensional ArcTangent model returning values between -pi/2 and
    pi/2 only.

    Parameters
    ----------
    amplitude : float
        Oscillation amplitude for corresponding Tangent
    frequency : float
        Oscillation frequency for corresponding Tangent
    phase : float
        Oscillation phase for corresponding Tangent

    See Also
    --------
    Tangent1D, ArcSine1D, ArcCosine1D


    Notes
    -----
    Model formula:

        .. math:: f(x) = ((arctan(x / A) / 2pi) - p) / f

    Examples
    --------
    .. plot::
        :include-source:

        import numpy as np
        import matplotlib.pyplot as plt

        from astropy.modeling.models import ArcTangent1D

        plt.figure()
        s1 = ArcTangent1D(amplitude=1, frequency=.25)
        r=np.arange(-10, 10, .01)

        for amplitude in range(1,4):
             s1.amplitude = amplitude
             plt.plot(r, s1(r), color=str(0.25 * amplitude), lw=2)

        plt.axis([-10, 10, -np.pi/2, np.pi/2])
        plt.show()
    

## ArcTangent1D.evaluate {doc}
One dimensional ArcTangent model function

## ArcTangent1D.evaluate#param:x {post}
Note: If frequency and x are quantities, they should normally have
inverse units, so that argument ends up being dimensionless. However,
np.sin of a dimensionless quantity will crash, so we remove the
quantity-ness from argument in this case (another option would be to
multiply by * u.rad but this would be slower overall).

## ArcTangent1D.fit_deriv {doc}
One dimensional ArcTangent model derivative

## ArcTangent1D.inverse {doc}
One dimensional inverse of ArcTangent

## Linear1D {doc}

    One dimensional Line model.

    Parameters
    ----------
    slope : float
        Slope of the straight line

    intercept : float
        Intercept of the straight line

    See Also
    --------
    Const1D

    Notes
    -----
    Model formula:

        .. math:: f(x) = a x + b
    

## Linear1D.evaluate {doc}
One dimensional Line model function

## Linear1D.fit_deriv {doc}
One dimensional Line model derivative with respect to parameters

## Planar2D {doc}

    Two dimensional Plane model.

    Parameters
    ----------
    slope_x : float
        Slope of the plane in X

    slope_y : float
        Slope of the plane in Y

    intercept : float
        Z-intercept of the plane

    Notes
    -----
    Model formula:

        .. math:: f(x, y) = a x + b y + c
    

## Planar2D.evaluate {doc}
Two dimensional Plane model function

## Planar2D.fit_deriv {doc}
Two dimensional Plane model derivative with respect to parameters

## Lorentz1D {doc}

    One dimensional Lorentzian model.

    Parameters
    ----------
    amplitude : float or `~astropy.units.Quantity`.
        Peak value - for a normalized profile (integrating to 1),
        set amplitude = 2 / (np.pi * fwhm)
    x_0 : float or `~astropy.units.Quantity`.
        Position of the peak
    fwhm : float or `~astropy.units.Quantity`.
        Full width at half maximum (FWHM)

    See Also
    --------
    Gaussian1D, Box1D, RickerWavelet1D

    Notes
    -----
    Either all or none of input ``x``, position ``x_0`` and ``fwhm`` must be provided
    consistently with compatible units or as unitless numbers.

    Model formula:

    .. math::

        f(x) = \\frac{A \\gamma^{2}}{\\gamma^{2} + \\left(x - x_{0}\\right)^{2}}

    where :math:`\\gamma` is half of given FWHM.

    Examples
    --------
    .. plot::
        :include-source:

        import numpy as np
        import matplotlib.pyplot as plt

        from astropy.modeling.models import Lorentz1D

        plt.figure()
        s1 = Lorentz1D()
        r = np.arange(-5, 5, .01)

        for factor in range(1, 4):
            s1.amplitude = factor
            plt.plot(r, s1(r), color=str(0.25 * factor), lw=2)

        plt.axis([-5, 5, -1, 4])
        plt.show()
    

## Lorentz1D.evaluate {doc}
One dimensional Lorentzian model function

## Lorentz1D.fit_deriv {doc}
One dimensional Lorentzian model derivative with respect to parameters

## Lorentz1D.bounding_box {doc}
Tuple defining the default ``bounding_box`` limits,
        ``(x_low, x_high)``.

        Parameters
        ----------
        factor : float
            The multiple of FWHM used to define the limits.
            Default is chosen to include most (99%) of the
            area under the curve, while still showing the
            central feature of interest.

        

## Voigt1D {doc}

    One dimensional model for the Voigt profile.

    Parameters
    ----------
    x_0 : float or `~astropy.units.Quantity`
        Position of the peak
    amplitude_L : float or `~astropy.units.Quantity`.
        The Lorentzian amplitude (peak of the associated Lorentz function)
        - for a normalized profile (integrating to 1), set
        amplitude_L = 2 / (np.pi * fwhm_L)
    fwhm_L : float or `~astropy.units.Quantity`
        The Lorentzian full width at half maximum
    fwhm_G : float or `~astropy.units.Quantity`.
        The Gaussian full width at half maximum
    method : str, optional
        Algorithm for computing the complex error function; one of
        'Humlicek2' (default, fast and generally more accurate than ``rtol=3.e-5``) or
        'Scipy', alternatively 'wofz' (requires ``scipy``, almost as fast and
        reference in accuracy).

    See Also
    --------
    Gaussian1D, Lorentz1D

    Notes
    -----
    Either all or none of input ``x``, position ``x_0`` and the ``fwhm_*`` must be provided
    consistently with compatible units or as unitless numbers.
    Voigt function is calculated as real part of the complex error function computed from either
    Humlicek's rational approximations (JQSRT 21:309, 1979; 27:437, 1982) following
    Schreier 2018 (MNRAS 479, 3068; and ``hum2zpf16m`` from his cpfX.py module); or
    `~scipy.special.wofz` (implementing 'Faddeeva.cc').

    Examples
    --------
    .. plot::
        :include-source:

        import numpy as np
        from astropy.modeling.models import Voigt1D
        import matplotlib.pyplot as plt

        plt.figure()
        x = np.arange(0, 10, 0.01)
        v1 = Voigt1D(x_0=5, amplitude_L=10, fwhm_L=0.5, fwhm_G=0.9)
        plt.plot(x, v1(x))
        plt.show()
    

## Voigt1D._wrap_wofz {doc}
Call complex error (Faddeeva) function w(z) implemented by algorithm `method`;
        cache results for consecutive calls from `evaluate`, `fit_deriv`.

## Voigt1D.evaluate {doc}
One dimensional Voigt function scaled to Lorentz peak amplitude.

## Voigt1D.evaluate#return {lead}
The normalised Voigt profile is w.real * self.sqrt_ln2 / (self.sqrt_pi * fwhm_G) * 2 ;
for the legacy definition we multiply with np.pi * fwhm_L / 2 * amplitude_L

## Voigt1D.fit_deriv {doc}
Derivative of the one dimensional Voigt function with respect to parameters.

## Voigt1D.fit_deriv#assign:w {lead}
V * constant from McLean implementation (== their Voigt function)

## Voigt1D.fit_deriv#assign:dwdz {lead}
Schreier (2018) Eq. 6 == (dvdx + 1j * dvdy) / (sqrt(pi) * fwhm_L * amplitude_L)

## Voigt1D._hum2zpf16c {doc}
Complex error function w(z) for z = x + iy combining Humlicek's rational approximations:

        |x| + y > 10:  Humlicek (JQSRT, 1982) rational approximation for region II;
        else:          Humlicek (JQSRT, 1979) rational approximation with n=16 and delta=y0=1.35

        Version using a mask and np.place;
        single complex argument version of Franz Schreier's cpfX.hum2zpf16m.
        Originally licensed under a 3-clause BSD style license - see
        https://atmos.eoc.dlr.de/tools/lbl4IR/cpfX.py
        

## Voigt1D._hum2zpf16c#assign:AA {lead}
Optimized (single fraction) Humlicek region I rational approximation for n=16, delta=1.35

## Voigt1D._hum2zpf16c#assign:AA/arg:[+46236.3358828121, -147726.58393079657j, -206562.80451354137, 281369.1590631087j, +183092.74968253175, -184787.96830696272j, -66155.39578477248, 57778.05827983565j, +11682.770904216826, -9442.402767960672j, -1052.8438624933142, 814.0996198624186j, +45.94499030751872, -34.59751573708725j, -0.7616559377907136, 0.5641895835476449j]/item:-0.7616559377907136 {trail}
1j/sqrt(pi) to the 12. digit

## Voigt1D._hum2zpf16c#if:np.any(z.imag < s)/assign:mask {trail}
returns true for interior points

## Voigt1D._hum2zpf16c#if:np.any(z.imag < s)/assign:Z {lead}
returns small complex array covering only the interior region

## Const1D {doc}

    One dimensional Constant model.

    Parameters
    ----------
    amplitude : float
        Value of the constant function

    See Also
    --------
    Const2D

    Notes
    -----
    Model formula:

        .. math:: f(x) = A

    Examples
    --------
    .. plot::
        :include-source:

        import numpy as np
        import matplotlib.pyplot as plt

        from astropy.modeling.models import Const1D

        plt.figure()
        s1 = Const1D()
        r = np.arange(-5, 5, .01)

        for factor in range(1, 4):
            s1.amplitude = factor
            plt.plot(r, s1(r), color=str(0.25 * factor), lw=2)

        plt.axis([-5, 5, -1, 4])
        plt.show()
    

## Const1D.evaluate {doc}
One dimensional Constant model function

## Const1D.evaluate#if:amplitude.size == 1/assign:x {lead}
This is slightly faster than using ones_like and multiplying

## Const1D.evaluate#if:amplitude.size == 1/else/assign:x {lead}
This case is less likely but could occur if the amplitude
parameter is given an array-like value

## Const1D.fit_deriv {doc}
One dimensional Constant model derivative with respect to parameters

## Const2D {doc}

    Two dimensional Constant model.

    Parameters
    ----------
    amplitude : float
        Value of the constant function

    See Also
    --------
    Const1D

    Notes
    -----
    Model formula:

        .. math:: f(x, y) = A
    

## Const2D.evaluate {doc}
Two dimensional Constant model function

## Const2D.evaluate#if:amplitude.size == 1/assign:x {lead}
This is slightly faster than using ones_like and multiplying

## Const2D.evaluate#if:amplitude.size == 1/else/assign:x {lead}
This case is less likely but could occur if the amplitude
parameter is given an array-like value

## Ellipse2D {doc}

    A 2D Ellipse model.

    Parameters
    ----------
    amplitude : float
        Value of the ellipse.

    x_0 : float
        x position of the center of the disk.

    y_0 : float
        y position of the center of the disk.

    a : float
        The length of the semimajor axis.

    b : float
        The length of the semiminor axis.

    theta : float or `~astropy.units.Quantity`, optional
        The rotation angle as an angular quantity
        (`~astropy.units.Quantity` or `~astropy.coordinates.Angle`)
        or a value in radians (as a float). The rotation angle
        increases counterclockwise from the positive x axis.

    See Also
    --------
    Disk2D, Box2D

    Notes
    -----
    Model formula:

    .. math::

        f(x, y) = \\left \\{
                    \\begin{array}{ll}
                      \\mathrm{amplitude} & : \\left[\\frac{(x - x_0) \\cos
                        \\theta + (y - y_0) \\sin \\theta}{a}\\right]^2 +
                        \\left[\\frac{-(x - x_0) \\sin \\theta + (y - y_0)
                        \\cos \\theta}{b}\\right]^2  \\leq 1 \\\\
                      0 & : \\mathrm{otherwise}
                    \\end{array}
                  \\right.

    Examples
    --------
    .. plot::
        :include-source:

        import numpy as np
        from astropy.modeling.models import Ellipse2D
        from astropy.coordinates import Angle
        import matplotlib.pyplot as plt
        import matplotlib.patches as mpatches
        x0, y0 = 25, 25
        a, b = 20, 10
        theta = Angle(30, 'deg')
        e = Ellipse2D(amplitude=100., x_0=x0, y_0=y0, a=a, b=b,
                      theta=theta.radian)
        y, x = np.mgrid[0:50, 0:50]
        fig, ax = plt.subplots(1, 1)
        ax.imshow(e(x, y), origin='lower', interpolation='none', cmap='Greys_r')
        e2 = mpatches.Ellipse((x0, y0), 2*a, 2*b, theta.degree, edgecolor='red',
                              facecolor='none')
        ax.add_patch(e2)
        plt.show()
    

## Ellipse2D.evaluate {doc}
Two dimensional Ellipse model function.

## Ellipse2D.bounding_box {doc}

        Tuple defining the default ``bounding_box`` limits.

        ``((y_low, y_high), (x_low, x_high))``
        

## Ellipse2D._parameter_units_for_data_units#if:inputs_unit[self.inputs[0]] != inputs_unit[self.inputs[1]] {lead}
Note that here we need to make sure that x and y are in the same
units otherwise this can lead to issues since rotation is not well
defined.

## Disk2D {doc}

    Two dimensional radial symmetric Disk model.

    Parameters
    ----------
    amplitude : float
        Value of the disk function
    x_0 : float
        x position center of the disk
    y_0 : float
        y position center of the disk
    R_0 : float
        Radius of the disk

    See Also
    --------
    Box2D, TrapezoidDisk2D

    Notes
    -----
    Model formula:

        .. math::

            f(r) = \\left \\{
                     \\begin{array}{ll}
                       A & : r \\leq R_0 \\\\
                       0 & : r > R_0
                     \\end{array}
                   \\right.
    

## Disk2D.evaluate {doc}
Two dimensional Disk model function

## Disk2D.bounding_box {doc}

        Tuple defining the default ``bounding_box`` limits.

        ``((y_low, y_high), (x_low, x_high))``
        

## Disk2D._parameter_units_for_data_units#if:inputs_unit[self.inputs[0]] != inputs_unit[self.inputs[1]] {lead}
Note that here we need to make sure that x and y are in the same
units otherwise this can lead to issues since rotation is not well
defined.

## Ring2D {doc}

    Two dimensional radial symmetric Ring model.

    Parameters
    ----------
    amplitude : float
        Value of the disk function
    x_0 : float
        x position center of the disk
    y_0 : float
        y position center of the disk
    r_in : float
        Inner radius of the ring
    width : float
        Width of the ring.
    r_out : float
        Outer Radius of the ring. Can be specified instead of width.

    See Also
    --------
    Disk2D, TrapezoidDisk2D

    Notes
    -----
    Model formula:

        .. math::

            f(r) = \\left \\{
                     \\begin{array}{ll}
                       A & : r_{in} \\leq r \\leq r_{out} \\\\
                       0 & : \\text{else}
                     \\end{array}
                   \\right.

    Where :math:`r_{out} = r_{in} + r_{width}`.
    

## Ring2D.evaluate {doc}
Two dimensional Ring model function.

## Ring2D.bounding_box {doc}

        Tuple defining the default ``bounding_box``.

        ``((y_low, y_high), (x_low, x_high))``
        

## Ring2D._parameter_units_for_data_units#if:inputs_unit[self.inputs[0]] != inputs_unit[self.inputs[1]] {lead}
Note that here we need to make sure that x and y are in the same
units otherwise this can lead to issues since rotation is not well
defined.

## Box1D {doc}

    One dimensional Box model.

    Parameters
    ----------
    amplitude : float
        Amplitude A
    x_0 : float
        Position of the center of the box function
    width : float
        Width of the box

    See Also
    --------
    Box2D, TrapezoidDisk2D

    Notes
    -----
    Model formula:

      .. math::

            f(x) = \\left \\{
                     \\begin{array}{ll}
                       A & : x_0 - w/2 \\leq x \\leq x_0 + w/2 \\\\
                       0 & : \\text{else}
                     \\end{array}
                   \\right.

    Examples
    --------
    .. plot::
        :include-source:

        import numpy as np
        import matplotlib.pyplot as plt

        from astropy.modeling.models import Box1D

        plt.figure()
        s1 = Box1D()
        r = np.arange(-5, 5, .01)

        for factor in range(1, 4):
            s1.amplitude = factor
            s1.width = factor
            plt.plot(r, s1(r), color=str(0.25 * factor), lw=2)

        plt.axis([-5, 5, -1, 4])
        plt.show()
    

## Box1D.evaluate {doc}
One dimensional Box model function

## Box1D.bounding_box {doc}

        Tuple defining the default ``bounding_box`` limits.

        ``(x_low, x_high))``
        

## Box2D {doc}

    Two dimensional Box model.

    Parameters
    ----------
    amplitude : float
        Amplitude
    x_0 : float
        x position of the center of the box function
    x_width : float
        Width in x direction of the box
    y_0 : float
        y position of the center of the box function
    y_width : float
        Width in y direction of the box

    See Also
    --------
    Box1D, Gaussian2D, Moffat2D

    Notes
    -----
    Model formula:

      .. math::

            f(x, y) = \\left \\{
                     \\begin{array}{ll}
            A : & x_0 - w_x/2 \\leq x \\leq x_0 + w_x/2 \\text{ and} \\\\
                & y_0 - w_y/2 \\leq y \\leq y_0 + w_y/2 \\\\
            0 : & \\text{else}
                     \\end{array}
                   \\right.

    

## Box2D.evaluate {doc}
Two dimensional Box model function

## Box2D.bounding_box {doc}

        Tuple defining the default ``bounding_box``.

        ``((y_low, y_high), (x_low, x_high))``
        

## Trapezoid1D {doc}

    One dimensional Trapezoid model.

    Parameters
    ----------
    amplitude : float
        Amplitude of the trapezoid
    x_0 : float
        Center position of the trapezoid
    width : float
        Width of the constant part of the trapezoid.
    slope : float
        Slope of the tails of the trapezoid

    See Also
    --------
    Box1D, Gaussian1D, Moffat1D

    Examples
    --------
    .. plot::
        :include-source:

        import numpy as np
        import matplotlib.pyplot as plt

        from astropy.modeling.models import Trapezoid1D

        plt.figure()
        s1 = Trapezoid1D()
        r = np.arange(-5, 5, .01)

        for factor in range(1, 4):
            s1.amplitude = factor
            s1.width = factor
            plt.plot(r, s1(r), color=str(0.25 * factor), lw=2)

        plt.axis([-5, 5, -1, 4])
        plt.show()
    

## Trapezoid1D.evaluate {doc}
One dimensional Trapezoid model function

## Trapezoid1D.evaluate#assign:x2 {lead}
Compute the four points where the trapezoid changes slope
x1 <= x2 <= x3 <= x4

## Trapezoid1D.evaluate#assign:range_a {lead}
Compute model values in pieces between the change points

## Trapezoid1D.bounding_box {doc}

        Tuple defining the default ``bounding_box`` limits.

        ``(x_low, x_high))``
        

## TrapezoidDisk2D {doc}

    Two dimensional circular Trapezoid model.

    Parameters
    ----------
    amplitude : float
        Amplitude of the trapezoid
    x_0 : float
        x position of the center of the trapezoid
    y_0 : float
        y position of the center of the trapezoid
    R_0 : float
        Radius of the constant part of the trapezoid.
    slope : float
        Slope of the tails of the trapezoid in x direction.

    See Also
    --------
    Disk2D, Box2D
    

## TrapezoidDisk2D.evaluate {doc}
Two dimensional Trapezoid Disk model function

## TrapezoidDisk2D.bounding_box {doc}

        Tuple defining the default ``bounding_box``.

        ``((y_low, y_high), (x_low, x_high))``
        

## TrapezoidDisk2D._parameter_units_for_data_units#if:inputs_unit['x'] != inputs_unit['y'] {lead}
Note that here we need to make sure that x and y are in the same
units otherwise this can lead to issues since rotation is not well
defined.

## RickerWavelet1D {doc}

    One dimensional Ricker Wavelet model (sometimes known as a "Mexican Hat"
    model).

    .. note::

        See https://github.com/astropy/astropy/pull/9445 for discussions
        related to renaming of this model.

    Parameters
    ----------
    amplitude : float
        Amplitude
    x_0 : float
        Position of the peak
    sigma : float
        Width of the Ricker wavelet

    See Also
    --------
    RickerWavelet2D, Box1D, Gaussian1D, Trapezoid1D

    Notes
    -----
    Model formula:

    .. math::

        f(x) = {A \\left(1 - \\frac{\\left(x - x_{0}\\right)^{2}}{\\sigma^{2}}\\right)
        e^{- \\frac{\\left(x - x_{0}\\right)^{2}}{2 \\sigma^{2}}}}

    Examples
    --------
    .. plot::
        :include-source:

        import numpy as np
        import matplotlib.pyplot as plt

        from astropy.modeling.models import RickerWavelet1D

        plt.figure()
        s1 = RickerWavelet1D()
        r = np.arange(-5, 5, .01)

        for factor in range(1, 4):
            s1.amplitude = factor
            s1.width = factor
            plt.plot(r, s1(r), color=str(0.25 * factor), lw=2)

        plt.axis([-5, 5, -2, 4])
        plt.show()
    

## RickerWavelet1D.evaluate {doc}
One dimensional Ricker Wavelet model function

## RickerWavelet1D.bounding_box {doc}
Tuple defining the default ``bounding_box`` limits,
        ``(x_low, x_high)``.

        Parameters
        ----------
        factor : float
            The multiple of sigma used to define the limits.

        

## RickerWavelet2D {doc}

    Two dimensional Ricker Wavelet model (sometimes known as a "Mexican Hat"
    model).

    .. note::

        See https://github.com/astropy/astropy/pull/9445 for discussions
        related to renaming of this model.

    Parameters
    ----------
    amplitude : float
        Amplitude
    x_0 : float
        x position of the peak
    y_0 : float
        y position of the peak
    sigma : float
        Width of the Ricker wavelet

    See Also
    --------
    RickerWavelet1D, Gaussian2D

    Notes
    -----
    Model formula:

    .. math::

        f(x, y) = A \\left(1 - \\frac{\\left(x - x_{0}\\right)^{2}
        + \\left(y - y_{0}\\right)^{2}}{\\sigma^{2}}\\right)
        e^{\\frac{- \\left(x - x_{0}\\right)^{2}
        - \\left(y - y_{0}\\right)^{2}}{2 \\sigma^{2}}}
    

## RickerWavelet2D.evaluate {doc}
Two dimensional Ricker Wavelet model function

## RickerWavelet2D._parameter_units_for_data_units#if:inputs_unit[self.inputs[0]] != inputs_unit[self.inputs[1]] {lead}
Note that here we need to make sure that x and y are in the same
units otherwise this can lead to issues since rotation is not well
defined.

## AiryDisk2D {doc}

    Two dimensional Airy disk model.

    Parameters
    ----------
    amplitude : float
        Amplitude of the Airy function.
    x_0 : float
        x position of the maximum of the Airy function.
    y_0 : float
        y position of the maximum of the Airy function.
    radius : float
        The radius of the Airy disk (radius of the first zero).

    See Also
    --------
    Box2D, TrapezoidDisk2D, Gaussian2D

    Notes
    -----
    Model formula:

        .. math:: f(r) = A \\left[
                \\frac{2 J_1(\\frac{\\pi r}{R/R_z})}{\\frac{\\pi r}{R/R_z}}
            \\right]^2

    Where :math:`J_1` is the first order Bessel function of the first
    kind, :math:`r` is radial distance from the maximum of the Airy
    function (:math:`r = \\sqrt{(x - x_0)^2 + (y - y_0)^2}`), :math:`R`
    is the input ``radius`` parameter, and :math:`R_z =
    1.2196698912665045`).

    For an optical system, the radius of the first zero represents the
    limiting angular resolution and is approximately 1.22 * lambda / D,
    where lambda is the wavelength of the light and D is the diameter of
    the aperture.

    See [1]_ for more details about the Airy disk.

    References
    ----------
    .. [1] https://en.wikipedia.org/wiki/Airy_disk
    

## AiryDisk2D.evaluate {doc}
Two dimensional Airy model function

## AiryDisk2D.evaluate#if:isinstance(r, Quantity)/assign:r {lead}
scipy function cannot handle Quantity, so turn into array.

## AiryDisk2D.evaluate#assign:z~1 {lead}
Since r can be zero, we have to take care to treat that case
separately so as not to raise a numpy warning

## AiryDisk2D.evaluate#if:isinstance(amplitude, Quantity)/assign:z {lead}
make z quantity too, otherwise in-place multiplication fails.

## AiryDisk2D._parameter_units_for_data_units#if:inputs_unit[self.inputs[0]] != inputs_unit[self.inputs[1]] {lead}
Note that here we need to make sure that x and y are in the same
units otherwise this can lead to issues since rotation is not well
defined.

## Moffat1D {doc}

    One dimensional Moffat model.

    Parameters
    ----------
    amplitude : float
        Amplitude of the model.
    x_0 : float
        x position of the maximum of the Moffat model.
    gamma : float
        Core width of the Moffat model.
    alpha : float
        Power index of the Moffat model.

    See Also
    --------
    Gaussian1D, Box1D

    Notes
    -----
    Model formula:

    .. math::

        f(x) = A \\left(1 + \\frac{\\left(x - x_{0}\\right)^{2}}{\\gamma^{2}}\\right)^{- \\alpha}

    Examples
    --------
    .. plot::
        :include-source:

        import numpy as np
        import matplotlib.pyplot as plt

        from astropy.modeling.models import Moffat1D

        plt.figure()
        s1 = Moffat1D()
        r = np.arange(-5, 5, .01)

        for factor in range(1, 4):
            s1.amplitude = factor
            s1.width = factor
            plt.plot(r, s1(r), color=str(0.25 * factor), lw=2)

        plt.axis([-5, 5, -1, 4])
        plt.show()
    

## Moffat1D.fwhm {doc}

        Moffat full width at half maximum.
        Derivation of the formula is available in
        `this notebook by Yoonsoo Bach
        <https://nbviewer.jupyter.org/github/ysbach/AO_2017/blob/master/04_Ground_Based_Concept.ipynb#1.2.-Moffat>`_.
        

## Moffat1D.evaluate {doc}
One dimensional Moffat model function

## Moffat1D.fit_deriv {doc}
One dimensional Moffat model derivative with respect to parameters

## Moffat2D {doc}

    Two dimensional Moffat model.

    Parameters
    ----------
    amplitude : float
        Amplitude of the model.
    x_0 : float
        x position of the maximum of the Moffat model.
    y_0 : float
        y position of the maximum of the Moffat model.
    gamma : float
        Core width of the Moffat model.
    alpha : float
        Power index of the Moffat model.

    See Also
    --------
    Gaussian2D, Box2D

    Notes
    -----
    Model formula:

    .. math::

        f(x, y) = A \\left(1 + \\frac{\\left(x - x_{0}\\right)^{2} +
        \\left(y - y_{0}\\right)^{2}}{\\gamma^{2}}\\right)^{- \\alpha}
    

## Moffat2D.fwhm {doc}

        Moffat full width at half maximum.
        Derivation of the formula is available in
        `this notebook by Yoonsoo Bach
        <https://nbviewer.jupyter.org/github/ysbach/AO_2017/blob/master/04_Ground_Based_Concept.ipynb#1.2.-Moffat>`_.
        

## Moffat2D.evaluate {doc}
Two dimensional Moffat model function

## Moffat2D.fit_deriv {doc}
Two dimensional Moffat model derivative with respect to parameters

## Moffat2D._parameter_units_for_data_units#if:inputs_unit[self.inputs[0]] != inputs_unit[self.inputs[1]] {lead}
Note that here we need to make sure that x and y are in the same
units otherwise this can lead to issues since rotation is not well
defined.

## Sersic2D {doc}

    Two dimensional Sersic surface brightness profile.

    Parameters
    ----------
    amplitude : float
        Surface brightness at r_eff.
    r_eff : float
        Effective (half-light) radius
    n : float
        Sersic Index.
    x_0 : float, optional
        x position of the center.
    y_0 : float, optional
        y position of the center.
    ellip : float, optional
        Ellipticity.
    theta : float or `~astropy.units.Quantity`, optional
        The rotation angle as an angular quantity
        (`~astropy.units.Quantity` or `~astropy.coordinates.Angle`)
        or a value in radians (as a float). The rotation angle
        increases counterclockwise from the positive x axis.

    See Also
    --------
    Gaussian2D, Moffat2D

    Notes
    -----
    Model formula:

    .. math::

        I(x,y) = I(r) = I_e\exp\left\{
                -b_n\left[\left(\frac{r}{r_{e}}\right)^{(1/n)}-1\right]
            \right\}

    The constant :math:`b_n` is defined such that :math:`r_e` contains half the total
    luminosity, and can be solved for numerically.

    .. math::

        \Gamma(2n) = 2\gamma (2n,b_n)

    Examples
    --------
    .. plot::
        :include-source:

        import numpy as np
        from astropy.modeling.models import Sersic2D
        import matplotlib.pyplot as plt

        x,y = np.meshgrid(np.arange(100), np.arange(100))

        mod = Sersic2D(amplitude = 1, r_eff = 25, n=4, x_0=50, y_0=50,
                       ellip=.5, theta=-1)
        img = mod(x, y)
        log_img = np.log10(img)


        plt.figure()
        plt.imshow(log_img, origin='lower', interpolation='nearest',
                   vmin=-1, vmax=2)
        plt.xlabel('x')
        plt.ylabel('y')
        cbar = plt.colorbar()
        cbar.set_label('Log Brightness', rotation=270, labelpad=25)
        cbar.set_ticks([-1, 0, 1, 2], update_ticks=True)
        plt.show()

    References
    ----------
    .. [1] http://ned.ipac.caltech.edu/level5/March05/Graham/Graham2.html
    

## Sersic2D.evaluate {doc}
Two dimensional Sersic profile function.

## Sersic2D._parameter_units_for_data_units#if:inputs_unit[self.inputs[0]] != inputs_unit[self.inputs[1]] {lead}
Note that here we need to make sure that x and y are in the same
units otherwise this can lead to issues since rotation is not well
defined.

## KingProjectedAnalytic1D {doc}

    Projected (surface density) analytic King Model.


    Parameters
    ----------
    amplitude : float
        Amplitude or scaling factor.
    r_core : float
        Core radius (f(r_c) ~ 0.5 f_0)
    r_tide : float
        Tidal radius.


    Notes
    -----

    This model approximates a King model with an analytic function. The derivation of this
    equation can be found in King '62 (equation 14). This is just an approximation of the
    full model and the parameters derived from this model should be taken with caution.
    It usually works for models with a concentration (c = log10(r_t/r_c) parameter < 2.

    Model formula:

    .. math::

        f(x) = A r_c^2  \\left(\\frac{1}{\\sqrt{(x^2 + r_c^2)}} -
        \\frac{1}{\\sqrt{(r_t^2 + r_c^2)}}\\right)^2

    Examples
    --------
    .. plot::
        :include-source:

        import numpy as np
        from astropy.modeling.models import KingProjectedAnalytic1D
        import matplotlib.pyplot as plt

        plt.figure()
        rt_list = [1, 2, 5, 10, 20]
        for rt in rt_list:
            r = np.linspace(0.1, rt, 100)

            mod = KingProjectedAnalytic1D(amplitude = 1, r_core = 1., r_tide = rt)
            sig = mod(r)


            plt.loglog(r, sig/sig[0], label=f"c ~ {mod.concentration:0.2f}")

        plt.xlabel("r")
        plt.ylabel(r"$\\sigma/\\sigma_0$")
        plt.legend()
        plt.show()

    References
    ----------
    .. [1] https://ui.adsabs.harvard.edu/abs/1962AJ.....67..471K
    

## KingProjectedAnalytic1D.concentration {doc}
Concentration parameter of the king model

## KingProjectedAnalytic1D.evaluate {doc}

        Analytic King model function.
        

## KingProjectedAnalytic1D.evaluate#assign:bounds {lead}
Set invalid r values to 0

## KingProjectedAnalytic1D.fit_deriv {doc}

        Analytic King model function derivatives.
        

## KingProjectedAnalytic1D.fit_deriv#assign:bounds {lead}
Set invalid r values to 0

## KingProjectedAnalytic1D.bounding_box {doc}

        Tuple defining the default ``bounding_box`` limits.

        The model is not defined for r > r_tide.

        ``(r_low, r_high)``
        

## Logarithmic1D {doc}

    One dimensional logarithmic model.

    Parameters
    ----------
    amplitude : float, optional
    tau : float, optional

    See Also
    --------
    Exponential1D, Gaussian1D
    

## Exponential1D {doc}

    One dimensional exponential model.

    Parameters
    ----------
    amplitude : float, optional
    tau : float, optional

    See Also
    --------
    Logarithmic1D, Gaussian1D
    

## Exponential1D.fit_deriv {doc}
 Derivative with respect to parameters

## Exponential1D.tau {doc}
 tau cannot be 0
