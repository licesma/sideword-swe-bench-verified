---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}
Mathematical models.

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
    amplitude : float
        Amplitude of the Gaussian.
    x_mean : float
        Mean of the Gaussian in x.
    y_mean : float
        Mean of the Gaussian in y.
    x_stddev : float or None
        Standard deviation of the Gaussian in x before rotating by theta. Must
        be None if a covariance matrix (``cov_matrix``) is provided. If no
        ``cov_matrix`` is given, ``None`` means the default value (1).
    y_stddev : float or None
        Standard deviation of the Gaussian in y before rotating by theta. Must
        be None if a covariance matrix (``cov_matrix``) is provided. If no
        ``cov_matrix`` is given, ``None`` means the default value (1).
    theta : float, optional
        Rotation angle in radians. The rotation angle increases
        counterclockwise.  Must be None if a covariance matrix (``cov_matrix``)
        is provided. If no ``cov_matrix`` is given, ``None`` means the default
        value (0).
    cov_matrix : ndarray, optional
        A 2x2 covariance matrix. If specified, overrides the ``x_stddev``,
        ``y_stddev``, and ``theta`` defaults.

    Notes
    -----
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
            f(x, y) = A e^{-0.5 \left(\vec{x} - \vec{x}_{0}\right)^{T} \Sigma^{-1} \left(\vec{x} - \vec{x}_{0}\right)}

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
    

## Gaussian2D.__init__#if:cov_matrix is None/else/if:x_stddev is not None or y_stddev is not None or theta is not None/else/assign:cov_matrix {lead}
Compute principle coordinate system transformation

## Gaussian2D.__init__#if:cov_matrix is None/else/if:x_stddev is not None or y_stddev is not None or theta is not None/else/if:cov_matrix.shape != (2, 2)/raise:ValueError {lead}
TODO: Maybe it should be possible for the covariance matrix
to be some (x, y, ..., z, 2, 2) array to be broadcast with
other parameters of shape (x, y, ..., z)
But that's maybe a special case to work out if/when needed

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

## Gaussian2D._parameter_units_for_data_units#if:inputs_unit['x'] != inputs_unit['y'] {lead}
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

    Multiply a model by a factor.

    Parameters
    ----------
    factor : float
        Factor by which to scale a coordinate.
    

## Scale.inverse {doc}
One dimensional inverse Scale model function

## Scale.evaluate {doc}
One dimensional Scale model function

## Scale.fit_deriv {doc}
One dimensional Scale model derivative with respect to parameter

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
        Central surface brightness, within r_eff.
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
    Const1D, Linear1D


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
        Slope of the straight line in X

    slope_y : float
        Slope of the straight line in Y

    intercept : float
        Z-intercept of the straight line

    See Also
    --------
    Linear1D, Polynomial2D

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
    amplitude : float
        Peak value
    x_0 : float
        Position of the peak
    fwhm : float
        Full width at half maximum

    See Also
    --------
    Gaussian1D, Box1D, MexicanHat1D

    Notes
    -----
    Model formula:

    .. math::

        f(x) = \\frac{A \\gamma^{2}}{\\gamma^{2} + \\left(x - x_{0}\\right)^{2}}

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
    x_0 : float
        Position of the peak
    amplitude_L : float
        The Lorentzian amplitude
    fwhm_L : float
        The Lorentzian full width at half maximum
    fwhm_G : float
        The Gaussian full width at half maximum

    See Also
    --------
    Gaussian1D, Lorentz1D

    Notes
    -----
    Algorithm for the computation taken from
    McLean, A. B., Mitchell, C. E. J. & Swanston, D. M. Implementation of an
    efficient analytical approximation to the Voigt function for photoemission
    lineshape analysis. Journal of Electron Spectroscopy and Related Phenomena
    69, 125-132 (1994)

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
    

## Voigt1D._abcd#arg:[ [-1.2150, -1.3509, -1.2150, -1.3509], [1.2359, 0.3786, -1.2359, -0.3786], [-0.3085, 0.5906, -0.3085, 0.5906], [0.0210, -1.1858, -0.0210, 1.1858]]/item:[-1.2150, -1.3509, -1.2150, -1.3509]/item:-1.2150~1 {trail}
A

## Voigt1D._abcd#arg:[ [-1.2150, -1.3509, -1.2150, -1.3509], [1.2359, 0.3786, -1.2359, -0.3786], [-0.3085, 0.5906, -0.3085, 0.5906], [0.0210, -1.1858, -0.0210, 1.1858]]/item:[1.2359, 0.3786, -1.2359, -0.3786]/item:1.2359 {trail}
B

## Voigt1D._abcd#arg:[ [-1.2150, -1.3509, -1.2150, -1.3509], [1.2359, 0.3786, -1.2359, -0.3786], [-0.3085, 0.5906, -0.3085, 0.5906], [0.0210, -1.1858, -0.0210, 1.1858]]/item:[-0.3085, 0.5906, -0.3085, 0.5906]/item:-0.3085~1 {trail}
C

## Voigt1D._abcd#arg:[ [-1.2150, -1.3509, -1.2150, -1.3509], [1.2359, 0.3786, -1.2359, -0.3786], [-0.3085, 0.5906, -0.3085, 0.5906], [0.0210, -1.1858, -0.0210, 1.1858]]/item:[0.0210, -1.1858, -0.0210, 1.1858]/item:0.0210 {trail}
D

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

    theta : float
        The rotation angle in radians of the semimajor axis.  The
        rotation angle increases counterclockwise from the positive x
        axis.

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
        

## Ellipse2D._parameter_units_for_data_units#if:inputs_unit['x'] != inputs_unit['y'] {lead}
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
        

## Disk2D._parameter_units_for_data_units#if:inputs_unit['x'] != inputs_unit['y'] {lead}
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
    

## Ring2D.__init__#if:r_out is not None {lead}
If outer radius explicitly given, it overrides default width.

## Ring2D.evaluate {doc}
Two dimensional Ring model function.

## Ring2D.bounding_box {doc}

        Tuple defining the default ``bounding_box``.

        ``((y_low, y_high), (x_low, x_high))``
        

## Ring2D._parameter_units_for_data_units#if:inputs_unit['x'] != inputs_unit['y'] {lead}
Note that here we need to make sure that x and y are in the same
units otherwise this can lead to issues since rotation is not well
defined.

## Delta1D {doc}
One dimensional Dirac delta function.

## Delta2D {doc}
Two dimensional Dirac delta function.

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

## Box1D.fit_deriv {doc}
One dimensional Box model derivative with respect to parameters

## Box1D.bounding_box {doc}

        Tuple defining the default ``bounding_box`` limits.

        ``(x_low, x_high))``
        

## Box2D {doc}

    Two dimensional Box model.

    Parameters
    ----------
    amplitude : float
        Amplitude A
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

## MexicanHat1D {doc}

    One dimensional Mexican Hat model.

    Parameters
    ----------
    amplitude : float
        Amplitude
    x_0 : float
        Position of the peak
    sigma : float
        Width of the Mexican hat

    See Also
    --------
    MexicanHat2D, Box1D, Gaussian1D, Trapezoid1D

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

        from astropy.modeling.models import MexicanHat1D

        plt.figure()
        s1 = MexicanHat1D()
        r = np.arange(-5, 5, .01)

        for factor in range(1, 4):
            s1.amplitude = factor
            s1.width = factor
            plt.plot(r, s1(r), color=str(0.25 * factor), lw=2)

        plt.axis([-5, 5, -2, 4])
        plt.show()
    

## MexicanHat1D.evaluate {doc}
One dimensional Mexican Hat model function

## MexicanHat1D.bounding_box {doc}
Tuple defining the default ``bounding_box`` limits,
        ``(x_low, x_high)``.

        Parameters
        ----------
        factor : float
            The multiple of sigma used to define the limits.

        

## MexicanHat2D {doc}

    Two dimensional symmetric Mexican Hat model.

    Parameters
    ----------
    amplitude : float
        Amplitude
    x_0 : float
        x position of the peak
    y_0 : float
        y position of the peak
    sigma : float
        Width of the Mexican hat

    See Also
    --------
    MexicanHat1D, Gaussian2D

    Notes
    -----
    Model formula:

    .. math::

        f(x, y) = A \\left(1 - \\frac{\\left(x - x_{0}\\right)^{2}
        + \\left(y - y_{0}\\right)^{2}}{\\sigma^{2}}\\right)
        e^{\\frac{- \\left(x - x_{0}\\right)^{2}
        - \\left(y - y_{0}\\right)^{2}}{2 \\sigma^{2}}}
    

## MexicanHat2D.evaluate {doc}
Two dimensional Mexican Hat model function

## MexicanHat2D._parameter_units_for_data_units#if:inputs_unit['x'] != inputs_unit['y'] {lead}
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

        .. math:: f(r) = A \\left[\\frac{2 J_1(\\frac{\\pi r}{R/R_z})}{\\frac{\\pi r}{R/R_z}}\\right]^2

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

## AiryDisk2D._parameter_units_for_data_units#if:inputs_unit['x'] != inputs_unit['y'] {lead}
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
        `this notebook by Yoonsoo Bach <http://nbviewer.jupyter.org/github/ysbach/AO_2017/blob/master/04_Ground_Based_Concept.ipynb#1.2.-Moffat>`_.
        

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
        `this notebook by Yoonsoo Bach <http://nbviewer.jupyter.org/github/ysbach/AO_2017/blob/master/04_Ground_Based_Concept.ipynb#1.2.-Moffat>`_.
        

## Moffat2D.evaluate {doc}
Two dimensional Moffat model function

## Moffat2D.fit_deriv {doc}
Two dimensional Moffat model derivative with respect to parameters

## Moffat2D._parameter_units_for_data_units#if:inputs_unit['x'] != inputs_unit['y'] {lead}
Note that here we need to make sure that x and y are in the same
units otherwise this can lead to issues since rotation is not well
defined.

## Sersic2D {doc}

    Two dimensional Sersic surface brightness profile.

    Parameters
    ----------
    amplitude : float
        Central surface brightness, within r_eff.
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
    theta : float, optional
        Rotation angle in radians, counterclockwise from
        the positive x-axis.

    See Also
    --------
    Gaussian2D, Moffat2D

    Notes
    -----
    Model formula:

    .. math::

        I(x,y) = I(r) = I_e\exp\left\{-b_n\left[\left(\frac{r}{r_{e}}\right)^{(1/n)}-1\right]\right\}

    The constant :math:`b_n` is defined such that :math:`r_e` contains half the total
    luminosity, and can be solved for numerically.

    .. math::

        \Gamma(2n) = 2\gamma (b_n,2n)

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

## Sersic2D._parameter_units_for_data_units#if:inputs_unit['x'] != inputs_unit['y'] {lead}
Note that here we need to make sure that x and y are in the same
units otherwise this can lead to issues since rotation is not well
defined.
