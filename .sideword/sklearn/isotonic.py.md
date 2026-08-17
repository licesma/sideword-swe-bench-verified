---
style: numpy
---

## <module> {lead}
Authors: Fabian Pedregosa <fabian@fseoane.net>
         Alexandre Gramfort <alexandre.gramfort@inria.fr>
         Nelle Varoquaux <nelle.varoquaux@gmail.com>
License: BSD 3 clause

## check_increasing {doc}
Determine whether y is monotonically correlated with x.

    y is found increasing or decreasing with respect to x based on a Spearman
    correlation test.

    Parameters
    ----------
    x : array-like, shape=(n_samples,)
            Training data.

    y : array-like, shape=(n_samples,)
        Training target.

    Returns
    -------
    increasing_bool : boolean
        Whether the relationship is increasing or decreasing.

    Notes
    -----
    The Spearman correlation coefficient is estimated from the data, and the
    sign of the resulting estimate is used as the result.

    In the event that the 95% confidence interval based on Fisher transform
    spans zero, a warning is raised.

    References
    ----------
    Fisher transformation. Wikipedia.
    https://en.wikipedia.org/wiki/Fisher_transformation
    

## check_increasing#assign:rho, _ {lead}
Calculate Spearman rho estimate and set return accordingly.

## check_increasing#if:rho not in [-1.0, 1.0] and len(x) > 3 {lead}
Run Fisher transform to get the rho CI, but handle rho=+/-1

## check_increasing#if:rho not in [-1.0, 1.0] and len(x) > 3/assign:rho_0 {lead}
Use a 95% CI, i.e., +/-1.96 S.E.
https://en.wikipedia.org/wiki/Fisher_transformation

## check_increasing#if:rho not in [-1.0, 1.0] and len(x) > 3/if:np.sign(rho_0) != np.sign(rho_1) {lead}
Warn if the CI spans zero.

## isotonic_regression {doc}
Solve the isotonic regression model::

        min sum w[i] (y[i] - y_[i]) ** 2

        subject to y_min = y_[1] <= y_[2] ... <= y_[n] = y_max

    where:
        - y[i] are inputs (real numbers)
        - y_[i] are fitted
        - w[i] are optional strictly positive weights (default to 1.0)

    Read more in the :ref:`User Guide <isotonic>`.

    Parameters
    ----------
    y : iterable of floats
        The data.

    sample_weight : iterable of floats, optional, default: None
        Weights on each point of the regression.
        If None, weight is set to 1 (equal weights).

    y_min : optional, default: None
        If not None, set the lowest value of the fit to y_min.

    y_max : optional, default: None
        If not None, set the highest value of the fit to y_max.

    increasing : boolean, optional, default: True
        Whether to compute ``y_`` is increasing (if set to True) or decreasing
        (if set to False)

    Returns
    -------
    y_ : list of floats
        Isotonic fit of y.

    References
    ----------
    "Active set algorithms for isotonic regression; A unifying framework"
    by Michael J. Best and Nilotpal Chakravarti, section 3.
    

## isotonic_regression#if:y_min is not None or y_max is not None/if:y_min is None {lead}
Older versions of np.clip don't accept None as a bound, so use np.inf

## IsotonicRegression {doc}
Isotonic regression model.

    The isotonic regression optimization problem is defined by::

        min sum w_i (y[i] - y_[i]) ** 2

        subject to y_[i] <= y_[j] whenever X[i] <= X[j]
        and min(y_) = y_min, max(y_) = y_max

    where:
        - ``y[i]`` are inputs (real numbers)
        - ``y_[i]`` are fitted
        - ``X`` specifies the order.
          If ``X`` is non-decreasing then ``y_`` is non-decreasing.
        - ``w[i]`` are optional strictly positive weights (default to 1.0)

    Read more in the :ref:`User Guide <isotonic>`.

    Parameters
    ----------
    y_min : optional, default: None
        If not None, set the lowest value of the fit to y_min.

    y_max : optional, default: None
        If not None, set the highest value of the fit to y_max.

    increasing : boolean or string, optional, default: True
        If boolean, whether or not to fit the isotonic regression with y
        increasing or decreasing.

        The string value "auto" determines whether y should
        increase or decrease based on the Spearman correlation estimate's
        sign.

    out_of_bounds : string, optional, default: "nan"
        The ``out_of_bounds`` parameter handles how x-values outside of the
        training domain are handled.  When set to "nan", predicted y-values
        will be NaN.  When set to "clip", predicted y-values will be
        set to the value corresponding to the nearest train interval endpoint.
        When set to "raise", allow ``interp1d`` to throw ValueError.


    Attributes
    ----------
    X_min_ : float
        Minimum value of input array `X_` for left bound.

    X_max_ : float
        Maximum value of input array `X_` for right bound.

    f_ : function
        The stepwise interpolating function that covers the input domain ``X``.

    Notes
    -----
    Ties are broken using the secondary method from Leeuw, 1977.

    References
    ----------
    Isotonic Median Regression: A Linear Programming Approach
    Nilotpal Chakravarti
    Mathematics of Operations Research
    Vol. 14, No. 2 (May, 1989), pp. 303-308

    Isotone Optimization in R : Pool-Adjacent-Violators
    Algorithm (PAVA) and Active Set Methods
    Leeuw, Hornik, Mair
    Journal of Statistical Software 2009

    Correctness of Kruskal's algorithms for monotone regression with ties
    Leeuw, Psychometrica, 1977
    

## IsotonicRegression._build_f {doc}
Build the f_ interp1d function.

## IsotonicRegression._build_f#if:self.out_of_bounds not in ["raise", "nan", "clip"] {lead}
Handle the out_of_bounds argument by setting bounds_error

## IsotonicRegression.f_ {lead}
single y, constant prediction

## IsotonicRegression._build_y {doc}
Build the y_ IsotonicRegression.

## IsotonicRegression._build_y#if:self.increasing == 'auto' {lead}
Determine increasing if auto-determination requested

## IsotonicRegression._build_y#if:sample_weight is not None {lead}
If sample_weights is passed, removed zero-weight values and clean
order

## IsotonicRegression._build_y#assign:self._X_ {lead}
Store _X_ and _y_ to maintain backward compat during the deprecation
period of X_ and y_

## IsotonicRegression._build_y#assign:self.X_min_, self.X_max_ {lead}
Handle the left and right bounds on X

## IsotonicRegression._build_y#if:trim_duplicates/assign:keep_data {lead}
Remove unnecessary points for faster prediction

## IsotonicRegression._build_y#if:trim_duplicates/assign:keep_data[1:-1] {lead}
Aside from the 1st and last point, remove points whose y values
are equal to both the point before and the point after it.

## IsotonicRegression._build_y#if:trim_duplicates/else/return {lead}
The ability to turn off trim_duplicates is only used to it make
easier to unit test that removing duplicates in y does not have
any impact the resulting interpolation function (besides
prediction speed).

## IsotonicRegression.fit {doc}
Fit the model using X, y as training data.

        Parameters
        ----------
        X : array-like, shape=(n_samples,)
            Training data.

        y : array-like, shape=(n_samples,)
            Training target.

        sample_weight : array-like, shape=(n_samples,), optional, default: None
            Weights. If set to None, all weights will be set to 1 (equal
            weights).

        Returns
        -------
        self : object
            Returns an instance of self.

        Notes
        -----
        X is stored for future use, as `transform` needs X to interpolate
        new input data.
        

## IsotonicRegression.fit#assign:X, y {lead}
Transform y by running the isotonic regression algorithm and
transform X accordingly.

## IsotonicRegression.fit#assign:self._necessary_X_, self._necessary_y_ {lead}
It is necessary to store the non-redundant part of the training set
on the model to make it possible to support model persistence via
the pickle module as the object built by scipy.interp1d is not
picklable directly.

## IsotonicRegression.fit#call:self._build_f {lead}
Build the interpolation function

## IsotonicRegression.transform {doc}
Transform new data by linear interpolation

        Parameters
        ----------
        T : array-like, shape=(n_samples,)
            Data to transform.

        Returns
        -------
        T_ : array, shape=(n_samples,)
            The transformed data
        

## IsotonicRegression.transform#if:self.out_of_bounds not in ["raise", "nan", "clip"] {lead}
Handle the out_of_bounds argument by clipping if needed

## IsotonicRegression.predict {doc}
Predict new data by linear interpolation.

        Parameters
        ----------
        T : array-like, shape=(n_samples,)
            Data to transform.

        Returns
        -------
        T_ : array, shape=(n_samples,)
            Transformed data.
        

## IsotonicRegression.__getstate__ {doc}
Pickle-protocol - return state of the estimator. 

## IsotonicRegression.__getstate__#call:state.pop {lead}
remove interpolation method

## IsotonicRegression.__setstate__ {doc}
Pickle-protocol - set state of the estimator.

        We need to rebuild the interpolation function.
        
