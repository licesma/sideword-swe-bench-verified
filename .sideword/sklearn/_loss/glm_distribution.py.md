---
style: numpy
---

## <module> {doc}

Distribution functions used in GLM


## <module>#import:abc {lead}
Author: Christian Lorentzen <lorentzen.ch@googlemail.com>
License: BSD 3 clause

TODO(1.3): remove file
      This is only used for backward compatibility in _GeneralizedLinearRegressor
      for the deprecated family attribute.

## ExponentialDispersionModel {doc}
Base class for reproductive Exponential Dispersion Models (EDM).

    The pdf of :math:`Y\sim \mathrm{EDM}(y_\textrm{pred}, \phi)` is given by

    .. math:: p(y| \theta, \phi) = c(y, \phi)
        \exp\left(\frac{\theta y-A(\theta)}{\phi}\right)
        = \tilde{c}(y, \phi)
            \exp\left(-\frac{d(y, y_\textrm{pred})}{2\phi}\right)

    with mean :math:`\mathrm{E}[Y] = A'(\theta) = y_\textrm{pred}`,
    variance :math:`\mathrm{Var}[Y] = \phi \cdot v(y_\textrm{pred})`,
    unit variance :math:`v(y_\textrm{pred})` and
    unit deviance :math:`d(y,y_\textrm{pred})`.

    Methods
    -------
    deviance
    deviance_derivative
    in_y_range
    unit_deviance
    unit_deviance_derivative
    unit_variance

    References
    ----------
    https://en.wikipedia.org/wiki/Exponential_dispersion_model.
    

## ExponentialDispersionModel.in_y_range {doc}
Returns ``True`` if y is in the valid range of Y~EDM.

        Parameters
        ----------
        y : array of shape (n_samples,)
            Target values.
        

## ExponentialDispersionModel.in_y_range#param:self {post}
Note that currently supported distributions have +inf upper bound

## ExponentialDispersionModel.unit_variance {doc}
Compute the unit variance function.

        The unit variance :math:`v(y_\textrm{pred})` determines the variance as
        a function of the mean :math:`y_\textrm{pred}` by
        :math:`\mathrm{Var}[Y_i] = \phi/s_i*v(y_\textrm{pred}_i)`.
        It can also be derived from the unit deviance
        :math:`d(y,y_\textrm{pred})` as

        .. math:: v(y_\textrm{pred}) = \frac{2}{
            \frac{\partial^2 d(y,y_\textrm{pred})}{
            \partialy_\textrm{pred}^2}}\big|_{y=y_\textrm{pred}}

        See also :func:`variance`.

        Parameters
        ----------
        y_pred : array of shape (n_samples,)
            Predicted mean.
        

## ExponentialDispersionModel.unit_deviance {doc}
Compute the unit deviance.

        The unit_deviance :math:`d(y,y_\textrm{pred})` can be defined by the
        log-likelihood as
        :math:`d(y,y_\textrm{pred}) = -2\phi\cdot
        \left(loglike(y,y_\textrm{pred},\phi) - loglike(y,y,\phi)\right).`

        Parameters
        ----------
        y : array of shape (n_samples,)
            Target values.

        y_pred : array of shape (n_samples,)
            Predicted mean.

        check_input : bool, default=False
            If True raise an exception on invalid y or y_pred values, otherwise
            they will be propagated as NaN.
        Returns
        -------
        deviance: array of shape (n_samples,)
            Computed deviance
        

## ExponentialDispersionModel.unit_deviance_derivative {doc}
Compute the derivative of the unit deviance w.r.t. y_pred.

        The derivative of the unit deviance is given by
        :math:`\frac{\partial}{\partialy_\textrm{pred}}d(y,y_\textrm{pred})
             = -2\frac{y-y_\textrm{pred}}{v(y_\textrm{pred})}`
        with unit variance :math:`v(y_\textrm{pred})`.

        Parameters
        ----------
        y : array of shape (n_samples,)
            Target values.

        y_pred : array of shape (n_samples,)
            Predicted mean.
        

## ExponentialDispersionModel.deviance {doc}
Compute the deviance.

        The deviance is a weighted sum of the per sample unit deviances,
        :math:`D = \sum_i s_i \cdot d(y_i, y_\textrm{pred}_i)`
        with weights :math:`s_i` and unit deviance
        :math:`d(y,y_\textrm{pred})`.
        In terms of the log-likelihood it is :math:`D = -2\phi\cdot
        \left(loglike(y,y_\textrm{pred},\frac{phi}{s})
        - loglike(y,y,\frac{phi}{s})\right)`.

        Parameters
        ----------
        y : array of shape (n_samples,)
            Target values.

        y_pred : array of shape (n_samples,)
            Predicted mean.

        weights : {int, array of shape (n_samples,)}, default=1
            Weights or exposure to which variance is inverse proportional.
        

## ExponentialDispersionModel.deviance_derivative {doc}
Compute the derivative of the deviance w.r.t. y_pred.

        It gives :math:`\frac{\partial}{\partial y_\textrm{pred}}
        D(y, \y_\textrm{pred}; weights)`.

        Parameters
        ----------
        y : array, shape (n_samples,)
            Target values.

        y_pred : array, shape (n_samples,)
            Predicted mean.

        weights : {int, array of shape (n_samples,)}, default=1
            Weights or exposure to which variance is inverse proportional.
        

## TweedieDistribution {doc}
A class for the Tweedie distribution.

    A Tweedie distribution with mean :math:`y_\textrm{pred}=\mathrm{E}[Y]`
    is uniquely defined by it's mean-variance relationship
    :math:`\mathrm{Var}[Y] \propto y_\textrm{pred}^power`.

    Special cases are:

    ===== ================
    Power Distribution
    ===== ================
    0     Normal
    1     Poisson
    (1,2) Compound Poisson
    2     Gamma
    3     Inverse Gaussian

    Parameters
    ----------
    power : float, default=0
            The variance power of the `unit_variance`
            :math:`v(y_\textrm{pred}) = y_\textrm{pred}^{power}`.
            For ``0<power<1``, no distribution exists.
    

## TweedieDistribution.power~2#if:not isinstance(power, numbers.Real) {lead}
We use a property with a setter, to update lower and
upper bound when the power parameter is updated e.g. in grid
search.

## TweedieDistribution._lower_bound {lead}
Extreme Stable or Normal distribution

## TweedieDistribution.power~2#if:power <= 0/elif:1 <= power < 2/assign:self._lower_bound {lead}
Poisson or Compound Poisson distribution

## TweedieDistribution.power~2#if:power <= 0/elif:power >= 2/assign:self._lower_bound {lead}
Gamma, Positive Stable, Inverse Gaussian distributions

## TweedieDistribution.power~2#if:power <= 0/else/raise:ValueError {lead}
this branch should be unreachable.

## TweedieDistribution.unit_variance {doc}
Compute the unit variance of a Tweedie distribution
        v(y_\textrm{pred})=y_\textrm{pred}**power.

        Parameters
        ----------
        y_pred : array of shape (n_samples,)
            Predicted mean.
        

## TweedieDistribution.unit_deviance {doc}
Compute the unit deviance.

        The unit_deviance :math:`d(y,y_\textrm{pred})` can be defined by the
        log-likelihood as
        :math:`d(y,y_\textrm{pred}) = -2\phi\cdot
        \left(loglike(y,y_\textrm{pred},\phi) - loglike(y,y,\phi)\right).`

        Parameters
        ----------
        y : array of shape (n_samples,)
            Target values.

        y_pred : array of shape (n_samples,)
            Predicted mean.

        check_input : bool, default=False
            If True raise an exception on invalid y or y_pred values, otherwise
            they will be propagated as NaN.
        Returns
        -------
        deviance: array of shape (n_samples,)
            Computed deviance
        

## TweedieDistribution.unit_deviance#if:check_input/if:p < 0/if:(y_pred <= 0).any() {lead}
'Extreme stable', y any real number, y_pred > 0

## TweedieDistribution.unit_deviance#if:check_input/if:p < 0/elif:p == 0/pass {lead}
Normal, y and y_pred can be any real number

## TweedieDistribution.unit_deviance#if:check_input/if:p < 0/elif:1 <= p < 2/if:(y < 0).any() or (y_pred <= 0).any() {lead}
Poisson and compound Poisson distribution, y >= 0, y_pred > 0

## TweedieDistribution.unit_deviance#if:check_input/if:p < 0/elif:p >= 2/if:(y <= 0).any() or (y_pred <= 0).any() {lead}
Gamma and Extreme stable distribution, y and y_pred > 0

## TweedieDistribution.unit_deviance#if:check_input/if:p < 0/else/raise:ValueError {lead}
Unreachable statement

## TweedieDistribution.unit_deviance#if:p < 0/assign:dev {lead}
'Extreme stable', y any real number, y_pred > 0

## TweedieDistribution.unit_deviance#if:p < 0/elif:p == 0/assign:dev {lead}
Normal distribution, y and y_pred any real number

## TweedieDistribution.unit_deviance#if:p < 0/elif:p == 1/assign:dev {lead}
Poisson distribution

## TweedieDistribution.unit_deviance#if:p < 0/elif:p == 2/assign:dev {lead}
Gamma distribution

## NormalDistribution {doc}
Class for the Normal (aka Gaussian) distribution.

## PoissonDistribution {doc}
Class for the scaled Poisson distribution.

## GammaDistribution {doc}
Class for the Gamma distribution.

## InverseGaussianDistribution {doc}
Class for the scaled InverseGaussianDistribution distribution.
