---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

This module contains the convolution and filter functionalities of astropy.

A few conceptual notes:
A filter kernel is mainly characterized by its response function. In the 1D
case we speak of "impulse response function", in the 2D case we call it "point
spread function". This response function is given for every kernel by an
astropy `FittableModel`, which is evaluated on a grid to obtain a filter array,
which can then be applied to binned data.

The model is centered on the array and should have an amplitude such that the array
integrates to one per default.

Currently only symmetric 2D kernels are supported.


## Kernel {doc}

    Convolution kernel base class.

    Parameters
    ----------
    array : ndarray
        Kernel array.
    

## Kernel.truncation {doc}

        Absolute deviation of the sum of the kernel array values from
        one.
        

## Kernel.is_bool {doc}

        Indicates if kernel is bool.

        If the kernel is bool the multiplication in the convolution could
        be omitted, to increase the performance.
        

## Kernel.model {doc}

        Kernel response model.
        

## Kernel.dimension {doc}

        Kernel dimension.
        

## Kernel.center {doc}

        Index of the kernel center.
        

## Kernel.normalize {doc}

        Normalize the filter kernel.

        Parameters
        ----------
        mode : {'integral', 'peak'}
            One of the following modes:
                * 'integral' (default)
                    Kernel is normalized such that its integral = 1.
                * 'peak'
                    Kernel is normalized such that its peak = 1.
        

## Kernel.normalize#if:normalization == 0 {lead}
Warn the user for kernels that sum to zero

## Kernel.shape {doc}

        Shape of the kernel array.
        

## Kernel.separable {doc}

        Indicates if the filter kernel is separable.

        A 2D filter is separable, when its filter array can be written as the
        outer product of two 1D arrays.

        If a filter kernel is separable, higher dimension convolutions will be
        performed by applying the 1D filter array consecutively on every dimension.
        This is significantly faster, than using a filter array with the same
        dimension.
        

## Kernel.array {doc}

        Filter kernel array.
        

## Kernel.__add__ {doc}

        Add two filter kernels.
        

## Kernel.__sub__ {doc}

        Subtract two filter kernels.
        

## Kernel.__mul__ {doc}

        Multiply kernel with number or convolve two kernels.
        

## Kernel.__rmul__ {doc}

        Multiply kernel with number or convolve two kernels.
        

## Kernel.__array__ {doc}

        Array representation of the kernel.
        

## Kernel.__array_wrap__ {doc}

        Wrapper for multiplication with numpy arrays.
        

## Kernel1D {doc}

    Base class for 1D filter kernels.

    Parameters
    ----------
    model : `~astropy.modeling.FittableModel`
        Model to be evaluated.
    x_size : int or None, optional
        Size of the kernel array. Default = ⌊8*width+1⌋.
        Only used if ``array`` is None.
    array : ndarray or None, optional
        Kernel array.
    width : number
        Width of the filter kernel.
    mode : str, optional
        One of the following discretization modes:
            * 'center' (default)
                Discretize model by taking the value
                at the center of the bin.
            * 'linear_interp'
                Discretize model by linearly interpolating
                between the values at the corners of the bin.
            * 'oversample'
                Discretize model by taking the average
                on an oversampled grid.
            * 'integrate'
                Discretize model by integrating the
                model over the bin.
    factor : number, optional
        Factor of oversampling. Default factor = 10.
    

## Kernel1D.__init__#if:self._model {lead}
Initialize from model

## Kernel1D.__init__#if:self._model/if:array is not None/raise:TypeError {lead}
Reject "array" keyword for kernel models, to avoid them not being
populated as expected.

## Kernel1D.__init__#if:self._model/if:x_size % 2 == 0 {lead}
Set ranges where to evaluate the model

## Kernel1D.__init__#if:self._model/if:x_size % 2 == 0 {trail}
even kernel

## Kernel1D.__init__#if:self._model/if:x_size % 2 == 0/else {trail}
odd kernel

## Kernel1D.__init__#if:self._model/elif:array is None {lead}
Initialize from array

## Kernel2D {doc}

    Base class for 2D filter kernels.

    Parameters
    ----------
    model : `~astropy.modeling.FittableModel`
        Model to be evaluated.
    x_size : int, optional
        Size in x direction of the kernel array. Default = ⌊8*width + 1⌋.
        Only used if ``array`` is None.
    y_size : int, optional
        Size in y direction of the kernel array. Default = ⌊8*width + 1⌋.
        Only used if ``array`` is None,
    array : ndarray or None, optional
        Kernel array. Default is None.
    mode : str, optional
        One of the following discretization modes:
            * 'center' (default)
                Discretize model by taking the value
                at the center of the bin.
            * 'linear_interp'
                Discretize model by performing a bilinear interpolation
                between the values at the corners of the bin.
            * 'oversample'
                Discretize model by taking the average
                on an oversampled grid.
            * 'integrate'
                Discretize model by integrating the
                model over the bin.
    width : number
        Width of the filter kernel.
    factor : number, optional
        Factor of oversampling. Default factor = 10.
    

## Kernel2D.__init__#if:self._model {lead}
Initialize from model

## Kernel2D.__init__#if:self._model/if:array is not None/raise:TypeError {lead}
Reject "array" keyword for kernel models, to avoid them not being
populated as expected.

## Kernel2D.__init__#if:self._model/if:x_size % 2 == 0 {lead}
Set ranges where to evaluate the model

## Kernel2D.__init__#if:self._model/if:x_size % 2 == 0 {trail}
even kernel

## Kernel2D.__init__#if:self._model/if:x_size % 2 == 0/else {trail}
odd kernel

## Kernel2D.__init__#if:self._model/if:y_size % 2 == 0 {trail}
even kernel

## Kernel2D.__init__#if:self._model/if:y_size % 2 == 0/else {trail}
odd kernel

## Kernel2D.__init__#if:self._model/elif:array is None {lead}
Initialize from array

## kernel_arithmetics {doc}

    Add, subtract or multiply two kernels.

    Parameters
    ----------
    kernel : `astropy.convolution.Kernel`
        Kernel instance.
    value : `astropy.convolution.Kernel`, float, or int
        Value to operate with.
    operation : {'add', 'sub', 'mul'}
        One of the following operations:
            * 'add'
                Add two kernels
            * 'sub'
                Subtract two kernels
            * 'mul'
                Multiply kernel with number or convolve two kernels.
    

## kernel_arithmetics#if:isinstance(kernel, Kernel1D) and isinstance(value, Kernel1D) {lead}
1D kernels

## kernel_arithmetics#if:isinstance(kernel, Kernel1D) and isinstance(value, Kernel1D)/elif:isinstance(kernel, Kernel2D) and isinstance(value, Kernel2D) {lead}
2D kernels

## kernel_arithmetics#if:isinstance(kernel, Kernel1D) and isinstance(value, Kernel1D)/elif:isinstance(kernel, (Kernel1D, Kernel2D)) and np.isscalar(value) {lead}
kernel and number
