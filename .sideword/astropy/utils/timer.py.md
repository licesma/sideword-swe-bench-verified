---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}
General purpose timer related functions.

## <module>#import:time {lead}
STDLIB

## <module>#import:numpy {lead}
THIRD-PARTY

## <module>#import:..~1 {lead}
LOCAL

## RunTimePredictor.results {doc}
Function outputs from `time_func`.

        A dictionary mapping input arguments (fixed arguments
        are not included) to their respective output values.

        

## RunTimePredictor._timed_pfunc {doc}
Run partial func once for single arg and time it.

## RunTimePredictor._cache_time {doc}
Cache timing results without repetition.

## RunTimePredictor._cache_time#if:arg not in self._cache_good and arg not in self._cache_bad/try/else/assign:self._cache_good[arg] {trail}
Run time

## RunTimePredictor._cache_time#if:arg not in self._cache_good and arg not in self._cache_bad/try/else/assign:self._cache_out[arg] {trail}
Function output

## RunTimePredictor.time_func {doc}
Time the partial function for a list of single args
        and store run time in a cache. This forms a baseline for
        the prediction.

        This also stores function outputs in `results`.

        Parameters
        ----------
        arglist : list of numbers
            List of input arguments to time.

        

## RunTimePredictor.time_func#for:arg in arglist {lead}
Preserve arglist order

## RunTimePredictor.do_fit {lead}
FUTURE: Implement N^x * O(log(N)) fancy fitting.

## RunTimePredictor.do_fit {doc}
Fit a function to the lists of arguments and
        their respective run time in the cache.

        By default, this does a linear least-square fitting
        to a straight line on run time w.r.t. argument values
        raised to the given power, and returns the optimal
        intercept and slope.

        Parameters
        ----------
        model : `astropy.modeling.Model`
            Model for the expected trend of run time (Y-axis)
            w.r.t. :math:`\\text{arg}^{\\text{power}}` (X-axis).
            If `None`, will use `~astropy.modeling.polynomial.Polynomial1D`
            with ``degree=1``.

        fitter : `astropy.modeling.fitting.Fitter`
            Fitter for the given model to extract optimal coefficient values.
            If `None`, will use `~astropy.modeling.fitting.LinearLSQFitter`.

        power : int, optional
            Power of values to fit.

        min_datapoints : int, optional
            Minimum number of data points required for fitting.
            They can be built up with `time_func`.

        Returns
        -------
        a : array-like
            Fitted `~astropy.modeling.FittableModel` parameters.

        Raises
        ------
        ValueError
            Insufficient data points for fitting.

        ModelsError
            Invalid model or fitter.

        

## RunTimePredictor.do_fit#assign:self._power {lead}
Reset related attributes

## RunTimePredictor.predict_time {doc}
Predict run time for given argument.
        If prediction is already cached, cached value is returned.

        Parameters
        ----------
        arg : number
            Input argument to predict run time for.

        Returns
        -------
        t_est : float
            Estimated run time for given argument.

        Raises
        ------
        RuntimeError
            No fitted data for prediction.

        

## RunTimePredictor.plot {doc}
Plot prediction.

        .. note:: Uses `matplotlib <http://matplotlib.org/>`_.

        Parameters
        ----------
        xscale, yscale : {'linear', 'log', 'symlog'}
            Scaling for `matplotlib.axes.Axes`.

        xlabeltext : str, optional
            Text for X-label.

        save_as : str, optional
            Save plot as given filename.

        Raises
        ------
        RuntimeError
            Insufficient data for plotting.

        

## RunTimePredictor.plot#assign:x_arr {lead}
Actual data

## RunTimePredictor.plot#assign:qmean {lead}
Auto-ranging

## RunTimePredictor.plot#if:self._fit_func is not None {lead}
Fitted data
