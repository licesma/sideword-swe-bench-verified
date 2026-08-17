---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## DiscretizationError {doc}

    Called when discretization of models goes wrong.
    

## KernelSizeError {doc}

    Called when size of kernels is even.
    

## add_kernel_arrays_1D {doc}

    Add two 1D kernel arrays of different size.

    The arrays are added with the centers lying upon each other.
    

## add_kernel_arrays_2D {doc}

    Add two 2D kernel arrays of different size.

    The arrays are added with the centers lying upon each other.
    

## discretize_model {doc}

    Function to evaluate analytical model functions on a grid.

    So far the function can only deal with pixel coordinates.

    Parameters
    ----------
    model : `~astropy.modeling.FittableModel` or callable.
        Analytic model function to be discretized. Callables, which are not an
        instances of `~astropy.modeling.FittableModel` are passed to
        `~astropy.modeling.custom_model` and then evaluated.
    x_range : tuple
        x range in which the model is evaluated. The difference between the
        upper an lower limit must be a whole number, so that the output array
        size is well defined.
    y_range : tuple, optional
        y range in which the model is evaluated. The difference between the
        upper an lower limit must be a whole number, so that the output array
        size is well defined. Necessary only for 2D models.
    mode : str, optional
        One of the following modes:
            * ``'center'`` (default)
                Discretize model by taking the value
                at the center of the bin.
            * ``'linear_interp'``
                Discretize model by linearly interpolating
                between the values at the corners of the bin.
                For 2D models interpolation is bilinear.
            * ``'oversample'``
                Discretize model by taking the average
                on an oversampled grid.
            * ``'integrate'``
                Discretize model by integrating the model
                over the bin using `scipy.integrate.quad`.
                Very slow.
    factor : float or int
        Factor of oversampling. Default = 10.

    Returns
    -------
    array : `numpy.array`
        Model value array

    Notes
    -----
    The ``oversample`` mode allows to conserve the integral on a subpixel
    scale. Here is the example of a normalized Gaussian1D:

    .. plot::
        :include-source:

        import matplotlib.pyplot as plt
        import numpy as np
        from astropy.modeling.models import Gaussian1D
        from astropy.convolution.utils import discretize_model
        gauss_1D = Gaussian1D(1 / (0.5 * np.sqrt(2 * np.pi)), 0, 0.5)
        y_center = discretize_model(gauss_1D, (-2, 3), mode='center')
        y_corner = discretize_model(gauss_1D, (-2, 3), mode='linear_interp')
        y_oversample = discretize_model(gauss_1D, (-2, 3), mode='oversample')
        plt.plot(y_center, label='center sum = {0:3f}'.format(y_center.sum()))
        plt.plot(y_corner, label='linear_interp sum = {0:3f}'.format(y_corner.sum()))
        plt.plot(y_oversample, label='oversample sum = {0:3f}'.format(y_oversample.sum()))
        plt.xlabel('pixels')
        plt.ylabel('value')
        plt.legend()
        plt.show()


    

## discretize_center_1D {doc}

    Discretize model by taking the value at the center of the bin.
    

## discretize_center_2D {doc}

    Discretize model by taking the value at the center of the pixel.
    

## discretize_linear_1D {doc}

    Discretize model by performing a linear interpolation.
    

## discretize_linear_1D#assign:x {lead}
Evaluate model 0.5 pixel outside the boundaries

## discretize_bilinear_2D {doc}

    Discretize model by performing a bilinear interpolation.
    

## discretize_bilinear_2D#assign:x {lead}
Evaluate model 0.5 pixel outside the boundaries

## discretize_bilinear_2D#assign:values~1 {lead}
Mean in y direction

## discretize_bilinear_2D#assign:values~2 {lead}
Mean in x direction

## discretize_oversample_1D {doc}

    Discretize model by taking the average on an oversampled grid.
    

## discretize_oversample_1D#assign:x {lead}
Evaluate model on oversampled grid

## discretize_oversample_1D#assign:values~2 {lead}
Reshape and compute mean

## discretize_oversample_2D {doc}

    Discretize model by taking the average on an oversampled grid.
    

## discretize_oversample_2D#assign:x {lead}
Evaluate model on oversampled grid

## discretize_oversample_2D#assign:shape {lead}
Reshape and compute mean

## discretize_integrate_1D {doc}

    Discretize model by integrating numerically the model over the bin.
    

## discretize_integrate_1D#assign:x {lead}
Set up grid

## discretize_integrate_1D#for:i in range(x.size - 1) {lead}
Integrate over all bins

## discretize_integrate_2D {doc}

    Discretize model by integrating the model over the pixel.
    

## discretize_integrate_2D#assign:x {lead}
Set up grid

## discretize_integrate_2D#for:i in range(x.size - 1) {lead}
Integrate over all pixels
