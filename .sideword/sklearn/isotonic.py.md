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
    x : array-like of shape (n_samples,)
            Training data.

    y : array-like of shape (n_samples,)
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
Solve the isotonic regression model.

    Read more in the :ref:`User Guide <isotonic>`.

    Parameters
    ----------
    y : array-like of shape (n_samples,)
        The data.

    sample_weight : array-like of shape (n_samples,), default=None
        Weights on each point of the regression.
        If None, weight is set to 1 (equal weights).

    y_min : float, default=None
        Lower bound on the lowest predicted value (the minimum value may
        still be higher). If not set, defaults to -inf.

    y_max : float, default=None
        Upper bound on the highest predicted value (the maximum may still be
        lower). If not set, defaults to +inf.

    increasing : bool, default=True
        Whether to compute ``y_`` is increasing (if set to True) or decreasing
        (if set to False).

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

## IsotonicRegression._build_f {doc}
Build the f_ interp1d function.

## IsotonicRegression.f_ {lead}
single y, constant prediction

## IsotonicRegression._build_y {doc}
Build the y_ IsotonicRegression.

## IsotonicRegression._build_y#assign:X~1/arg:-1 {trail}
use 1d view

## IsotonicRegression._build_y#if:self.increasing == "auto" {lead}
Determine increasing if auto-determination requested

## IsotonicRegression._build_y#assign:sample_weight {lead}
If sample_weights is passed, removed zero-weight values and clean
order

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
        X : array-like of shape (n_samples,) or (n_samples, 1)
            Training data.

            .. versionchanged:: 0.24
               Also accepts 2d array with 1 feature.

        y : array-like of shape (n_samples,)
            Training target.

        sample_weight : array-like of shape (n_samples,), default=None
            Weights. If set to None, all weights will be set to 1 (equal
            weights).

        Returns
        -------
        self : object
            Returns an instance of self.

        Notes
        -----
        X is stored for future use, as :meth:`transform` needs X to interpolate
        new input data.
        

## IsotonicRegression.fit#assign:X, y {lead}
Transform y by running the isotonic regression algorithm and
transform X accordingly.

## IsotonicRegression.fit#assign:self.X_thresholds_, self.y_thresholds_ {lead}
It is necessary to store the non-redundant part of the training set
on the model to make it possible to support model persistence via
the pickle module as the object built by scipy.interp1d is not
picklable directly.

## IsotonicRegression.fit#call:self._build_f {lead}
Build the interpolation function

## IsotonicRegression._transform {doc}
`_transform` is called by both `transform` and `predict` methods.

        Since `transform` is wrapped to output arrays of specific types (e.g.
        NumPy arrays, pandas DataFrame), we cannot make `predict` call `transform`
        directly.

        The above behaviour could be changed in the future, if we decide to output
        other type of arrays when calling `predict`.
        

## IsotonicRegression._transform#assign:T~2/arg:-1 {trail}
use 1d view

## IsotonicRegression._transform#assign:res~2 {lead}
on scipy 0.17, interp1d up-casts to float64, so we cast back

## IsotonicRegression.transform {doc}
Transform new data by linear interpolation.

        Parameters
        ----------
        T : array-like of shape (n_samples,) or (n_samples, 1)
            Data to transform.

            .. versionchanged:: 0.24
               Also accepts 2d array with 1 feature.

        Returns
        -------
        y_pred : ndarray of shape (n_samples,)
            The transformed data.
        

## IsotonicRegression.predict {doc}
Predict new data by linear interpolation.

        Parameters
        ----------
        T : array-like of shape (n_samples,) or (n_samples, 1)
            Data to transform.

        Returns
        -------
        y_pred : ndarray of shape (n_samples,)
            Transformed data.
        

## IsotonicRegression.get_feature_names_out {lead}
We implement get_feature_names_out here instead of using
`ClassNamePrefixFeaturesOutMixin`` because `input_features` are ignored.
`input_features` are ignored because `IsotonicRegression` accepts 1d
arrays and the semantics of `feature_names_in_` are not clear for 1d arrays.

## IsotonicRegression.get_feature_names_out {doc}
Get output feature names for transformation.

        Parameters
        ----------
        input_features : array-like of str or None, default=None
            Ignored.

        Returns
        -------
        feature_names_out : ndarray of str objects
            An ndarray with one string i.e. ["isotonicregression0"].
        

## IsotonicRegression.__getstate__ {doc}
Pickle-protocol - return state of the estimator.

## IsotonicRegression.__getstate__#call:state.pop {lead}
remove interpolation method

## IsotonicRegression.__setstate__ {doc}
Pickle-protocol - set state of the estimator.

        We need to rebuild the interpolation function.
        
