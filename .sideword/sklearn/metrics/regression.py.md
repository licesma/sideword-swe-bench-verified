---
style: numpy
---

## <module> {doc}
Metrics to assess performance on regression task

Functions named as ``*_score`` return a scalar value to maximize: the higher
the better

Function named as ``*_error`` or ``*_loss`` return a scalar value to minimize:
the lower the better


## <module> {lead}
Authors: Alexandre Gramfort <alexandre.gramfort@inria.fr>
         Mathieu Blondel <mathieu@mblondel.org>
         Olivier Grisel <olivier.grisel@ensta.org>
         Arnaud Joly <a.joly@ulg.ac.be>
         Jochen Wersdorfer <jochen@wersdoerfer.de>
         Lars Buitinck
         Joel Nothman <joel.nothman@gmail.com>
         Karan Desai <karandesai281196@gmail.com>
         Noel Dawe <noel@dawe.me>
         Manoj Kumar <manojkumarsivaraj334@gmail.com>
         Michael Eickenberg <michael.eickenberg@gmail.com>
         Konstantin Shmelkov <konstantin.shmelkov@polytechnique.edu>
         Christian Lorentzen <lorentzen.ch@googlemail.com>
License: BSD 3 clause

## _check_reg_targets {doc}
Check that y_true and y_pred belong to the same regression task

    Parameters
    ----------
    y_true : array-like

    y_pred : array-like

    multioutput : array-like or string in ['raw_values', uniform_average',
        'variance_weighted'] or None
        None is accepted due to backward compatibility of r2_score().

    Returns
    -------
    type_true : one of {'continuous', continuous-multioutput'}
        The type of the true target data, as output by
        'utils.multiclass.type_of_target'

    y_true : array-like of shape = (n_samples, n_outputs)
        Ground truth (correct) target values.

    y_pred : array-like of shape = (n_samples, n_outputs)
        Estimated target values.

    multioutput : array-like of shape = (n_outputs) or string in ['raw_values',
        uniform_average', 'variance_weighted'] or None
        Custom output weights if ``multioutput`` is array-like or
        just the corresponding argument if ``multioutput`` is a
        correct keyword.
    dtype: str or list, default="numeric"
        the dtype argument passed to check_array

    

## mean_absolute_error#if:isinstance(multioutput, str)/if:multioutput == 'raw_values'/elif:multioutput == 'uniform_average'/assign:multioutput {lead}
pass None as weights to np.average: uniform mean

## mean_squared_error#if:isinstance(multioutput, str)/if:multioutput == 'raw_values'/elif:multioutput == 'uniform_average'/assign:multioutput {lead}
pass None as weights to np.average: uniform mean

## explained_variance_score#if:isinstance(multioutput, str)/if:multioutput == 'raw_values'/return {lead}
return scores individually

## explained_variance_score#if:isinstance(multioutput, str)/if:multioutput == 'raw_values'/elif:multioutput == 'uniform_average'/assign:avg_weights {lead}
passing to np.average() None as weights results is uniform mean

## r2_score#assign:output_scores[nonzero_numerator & ~nonzero_denominator] {lead}
arbitrary set to zero to avoid -inf scores, having a constant
y_true is not interesting for scoring a regression anyway

## r2_score#if:isinstance(multioutput, str)/if:multioutput == 'raw_values'/return {lead}
return scores individually

## r2_score#if:isinstance(multioutput, str)/if:multioutput == 'raw_values'/elif:multioutput == 'uniform_average'/assign:avg_weights {lead}
passing None as weights results is uniform mean

## r2_score#if:isinstance(multioutput, str)/if:multioutput == 'raw_values'/elif:multioutput == 'variance_weighted'/if:not np.any(nonzero_denominator) {lead}
avoid fail on constant y or one-element arrays

## mean_tweedie_deviance#if:power < 0/if:(y_pred <= 0).any() {lead}
'Extreme stable', y_true any realy number, y_pred > 0

## mean_tweedie_deviance#if:power < 0/elif:power == 0/assign:dev {lead}
Normal distribution, y_true and y_pred any real number

## mean_tweedie_deviance#if:power < 0/elif:power == 1/if:(y_true < 0).any() or (y_pred <= 0).any() {lead}
Poisson distribution, y_true >= 0, y_pred > 0

## mean_tweedie_deviance#if:power < 0/elif:power == 2/if:(y_true <= 0).any() or (y_pred <= 0).any() {lead}
Gamma distribution, y_true and y_pred > 0

## mean_tweedie_deviance#if:power < 0/else/if:power < 2/if:(y_true < 0).any() or (y_pred <= 0).any() {lead}
1 < p < 2 is Compound Poisson, y_true >= 0, y_pred > 0
