---
style: numpy
---

## <module> {doc}

This file contains preprocessing tools based on polynomials.


## PolynomialFeatures._num_combinations {doc}
Calculate number of terms in polynomial expansion

        This should be equivalent to counting the number of terms returned by
        _combinations(...) but much faster.
        

## PolynomialFeatures.powers_ {doc}
Exponent for each of the inputs in the output.

## PolynomialFeatures.get_feature_names_out {doc}
Get output feature names for transformation.

        Parameters
        ----------
        input_features : array-like of str or None, default=None
            Input features.

            - If `input_features is None`, then `feature_names_in_` is
              used as feature names in. If `feature_names_in_` is not defined,
              then the following input feature names are generated:
              `["x0", "x1", ..., "x(n_features_in_ - 1)"]`.
            - If `input_features` is an array-like, then `input_features` must
              match `feature_names_in_` if `feature_names_in_` is defined.

        Returns
        -------
        feature_names_out : ndarray of str objects
            Transformed feature names.
        

## PolynomialFeatures.fit {doc}

        Compute number of output features.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The data.

        y : Ignored
            Not used, present here for API consistency by convention.

        Returns
        -------
        self : object
            Fitted transformer.
        

## PolynomialFeatures._n_out_full {lead}
We also record the number of output features for
_max_degree = 0

## PolynomialFeatures.transform {doc}
Transform data to polynomial features.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The data to transform, row by row.

            Prefer CSR over CSC for sparse input (for speed), but CSC is
            required if the degree is 4 or higher. If the degree is less than
            4 and the input format is CSC, it will be converted to CSR, have
            its polynomial features generated, then converted back to CSC.

            If the degree is 2 or 3, the method described in "Leveraging
            Sparsity to Speed Up Polynomial Feature Expansions of CSR Matrices
            Using K-Simplex Numbers" by Andrew Nystrom and John Hughes is
            used, which is much faster than the method used on CSC input. For
            this reason, a CSC input will be converted to CSR, and the output
            will be converted back to CSC prior to being returned, hence the
            preference of CSR.

        Returns
        -------
        XP : {ndarray, sparse matrix} of shape (n_samples, NP)
            The matrix of features, where `NP` is the number of polynomial
            features generated from the combination of inputs. If a sparse
            matrix is provided, it will be converted into a sparse
            `csr_matrix`.
        

## PolynomialFeatures.transform#if:sparse.isspmatrix_csr(X)/if:len(to_stack) == 0/assign:XP {lead}
edge case: deal with empty matrix

## PolynomialFeatures.transform#if:sparse.isspmatrix_csr(X)/else/assign:XP {lead}
Do as if _min_degree = 0 and cut down array after the
computation, i.e. use _n_out_full instead of n_output_features_.

## PolynomialFeatures.transform#if:sparse.isspmatrix_csr(X)/else/if:self.include_bias {lead~1}
What follows is a faster implementation of:
for i, comb in enumerate(combinations):
    XP[:, i] = X[:, comb].prod(1)
This implementation uses two optimisations.
First one is broadcasting,
multiply ([X1, ..., Xn], X1) -> [X1 X1, ..., Xn X1]
multiply ([X2, ..., Xn], X2) -> [X2 X2, ..., Xn X2]
...
multiply ([X[:, start:end], X[:, start]) -> ...
Second optimisation happens for degrees >= 3.
Xi^3 is computed reusing previous computation:
Xi^3 = Xi^2 * Xi.

## PolynomialFeatures.transform#if:sparse.isspmatrix_csr(X)/else/if:self.include_bias {lead~2}
degree 0 term

## PolynomialFeatures.transform#if:sparse.isspmatrix_csr(X)/else/assign:XP[:, current_col : current_col + n_features] {lead}
degree 1 term

## PolynomialFeatures.transform#if:sparse.isspmatrix_csr(X)/else/for:_ in range(2, self._max_degree + 1) {lead}
loop over degree >= 2 terms

## PolynomialFeatures.transform#if:sparse.isspmatrix_csr(X)/else/for:_ in range(2, self._max_degree + 1)/for:feature_idx in range(n_features)/call:np.multiply {lead}
XP[:, start:end] are terms of degree d - 1
that exclude feature #feature_idx.

## SplineTransformer {lead}
TODO:
- sparse support (either scipy or own cython solution)?

## SplineTransformer._get_base_knot_positions {doc}
Calculate base knot positions.

        Base knots such that first knot <= feature <= last knot. For the
        B-spline construction with scipy.interpolate.BSpline, 2*degree knots
        beyond the base interval are added.

        Returns
        -------
        knots : ndarray of shape (n_knots, n_features), dtype=np.float64
            Knot positions (points) of base interval.
        

## SplineTransformer._get_base_knot_positions#if:knots == "quantile"/else/assign:mask {lead}
knots == 'uniform':
Note that the variable `knots` has already been validated and
`else` is therefore safe.
Disregard observations with zero weight.

## SplineTransformer.get_feature_names_out {doc}
Get output feature names for transformation.

        Parameters
        ----------
        input_features : array-like of str or None, default=None
            Input features.

            - If `input_features` is `None`, then `feature_names_in_` is
              used as feature names in. If `feature_names_in_` is not defined,
              then the following input feature names are generated:
              `["x0", "x1", ..., "x(n_features_in_ - 1)"]`.
            - If `input_features` is an array-like, then `input_features` must
              match `feature_names_in_` if `feature_names_in_` is defined.

        Returns
        -------
        feature_names_out : ndarray of str objects
            Transformed feature names.
        

## SplineTransformer.fit {doc}
Compute knot positions of splines.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            The data.

        y : None
            Ignored.

        sample_weight : array-like of shape (n_samples,), default = None
            Individual weights for each sample. Used to calculate quantiles if
            `knots="quantile"`. For `knots="uniform"`, zero weighted
            observations are ignored for finding the min and max of `X`.

        Returns
        -------
        self : object
            Fitted transformer.
        

## SplineTransformer.fit#assign:n_knots {lead}
number of knots for base interval

## SplineTransformer.fit#if:self.extrapolation != "periodic" {lead}
number of splines basis functions

## SplineTransformer.fit#if:self.extrapolation != "periodic"/else/assign:n_splines {lead}
periodic splines have self.degree less degrees of freedom

## SplineTransformer.fit#if:self.extrapolation == "periodic"~1 {lead}
We have to add degree number of knots below, and degree number knots
above the base knots in order to make the spline basis complete.

## SplineTransformer.fit#if:self.extrapolation == "periodic"~1/assign:period {lead}
For periodic splines the spacing of the first / last degree knots
needs to be a continuation of the spacing of the last / first
base knots.

## SplineTransformer.fit#if:self.extrapolation == "periodic"~1/else/assign:dist_min {lead}
Eilers & Marx in "Flexible smoothing with B-splines and
penalties" https://doi.org/10.1214/ss/1038425655 advice
against repeating first and last knot several times, which
would have inferior behaviour at boundaries if combined with
a penalty (hence P-Spline). We follow this advice even if our
splines are unpenalized. Meaning we do not:
knots = np.r_[
    np.tile(base_knots.min(axis=0), reps=[degree, 1]),
    base_knots,
    np.tile(base_knots.max(axis=0), reps=[degree, 1])
]
Instead, we reuse the distance of the 2 fist/last knots.

## SplineTransformer.fit#assign:coef {lead}
With a diagonal coefficient matrix, we get back the spline basis
elements, i.e. the design matrix of the spline.
Note, BSpline appreciates C-contiguous float64 arrays as c=coef.

## SplineTransformer.transform {doc}
Transform each feature data to B-splines.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            The data to transform.

        Returns
        -------
        XBS : ndarray of shape (n_samples, n_features * n_splines)
            The matrix of features, where n_splines is the number of bases
            elements of the B-splines, n_knots + degree - 1.
        

## SplineTransformer.transform#assign:n_out {lead}
Note that scipy BSpline returns float64 arrays and converts input
x=X[:, i] to c-contiguous float64.

## SplineTransformer.transform#for:i in range(n_features)/if:self.extrapolation in ("continue", "error", "periodic")/if:self.extrapolation == "periodic"/assign:n {lead}
With periodic extrapolation we map x to the segment
[spl.t[k], spl.t[n]].
This is equivalent to BSpline(.., extrapolate="periodic")
for scipy>=1.0.0.

## SplineTransformer.transform#for:i in range(n_features)/if:self.extrapolation in ("continue", "error", "periodic")/if:self.extrapolation == "periodic"/assign:x {lead}
Assign to new array to avoid inplace operation

## SplineTransformer.transform#for:i in range(n_features)/if:self.extrapolation == "error" {lead}
Note for extrapolation:
'continue' is already returned as is by scipy BSplines

## SplineTransformer.transform#for:i in range(n_features)/if:self.extrapolation == "error"/if:np.any(np.isnan(XBS[:, (i * n_splines) : ((i + 1) * n_splines)])) {lead}
BSpline with extrapolate=False does not raise an error, but
output np.nan.

## SplineTransformer.transform#for:i in range(n_features)/if:self.extrapolation == "error"/if:np.any(np.isnan(XBS[:, (i * n_splines) : ((i + 1) * n_splines)])) {post}
Set all values beyond xmin and xmax to the value of the
spline basis functions at those two positions.
Only the first degree and last degree number of splines
have non-zero values at the boundaries.

## SplineTransformer.transform#for:i in range(n_features)/if:self.extrapolation == "error"/elif:self.extrapolation == "constant"/assign:f_min {lead}
spline values at boundaries

## SplineTransformer.transform#for:i in range(n_features)/if:self.extrapolation == "error"/elif:self.extrapolation == "linear"/assign:f_min, f_max {lead~1}
Continue the degree first and degree last spline bases
linearly beyond the boundaries, with slope = derivative at
the boundary.
Note that all others have derivative = value = 0 at the
boundaries.

## SplineTransformer.transform#for:i in range(n_features)/if:self.extrapolation == "error"/elif:self.extrapolation == "linear"/assign:f_min, f_max {lead~2}
spline values at boundaries

## SplineTransformer.transform#for:i in range(n_features)/if:self.extrapolation == "error"/elif:self.extrapolation == "linear"/assign:fp_min, fp_max {lead}
spline derivatives = slopes at boundaries

## SplineTransformer.transform#for:i in range(n_features)/if:self.extrapolation == "error"/elif:self.extrapolation == "linear"/if:degree <= 1 {lead}
Compute the linear continuation.

## SplineTransformer.transform#for:i in range(n_features)/if:self.extrapolation == "error"/elif:self.extrapolation == "linear"/if:degree <= 1/assign:degree {lead}
For degree=1, the derivative of 2nd spline is not zero at
boundary. For degree=0 it is the same as 'constant'.

## SplineTransformer.transform#if:self.include_bias/else/assign:indices {lead}
We throw away one spline basis per feature.
We chose the last one.
