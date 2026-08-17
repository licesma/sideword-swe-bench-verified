---
style: numpy
---

## <module> {doc}
Metrics to assess performance on regression task.

Functions named as ``*_score`` return a scalar value to maximize: the higher
the better.

Function named as ``*_error`` or ``*_loss`` return a scalar value to minimize:
the lower the better.


## <module>#import:numbers {lead}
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
         Christian Lorentzen <lorentzen.ch@gmail.com>
         Ashutosh Hathidara <ashutoshhathidara98@gmail.com>
         Uttam kumar <bajiraouttamsinha@gmail.com>
         Sylvain Marie <sylvain.marie@se.com>
         Ohad Michel <ohadmich@gmail.com>
License: BSD 3 clause

## _check_reg_targets {doc}
Check that y_true and y_pred belong to the same regression task.

    Parameters
    ----------
    y_true : array-like

    y_pred : array-like

    multioutput : array-like or string in ['raw_values', uniform_average',
        'variance_weighted'] or None
        None is accepted due to backward compatibility of r2_score().

    dtype : str or list, default="numeric"
        the dtype argument passed to check_array.

    Returns
    -------
    type_true : one of {'continuous', continuous-multioutput'}
        The type of the true target data, as output by
        'utils.multiclass.type_of_target'.

    y_true : array-like of shape (n_samples, n_outputs)
        Ground truth (correct) target values.

    y_pred : array-like of shape (n_samples, n_outputs)
        Estimated target values.

    multioutput : array-like of shape (n_outputs) or string in ['raw_values',
        uniform_average', 'variance_weighted'] or None
        Custom output weights if ``multioutput`` is array-like or
        just the corresponding argument if ``multioutput`` is a
        correct keyword.
    

## mean_absolute_error#if:isinstance(multioutput, str)/if:multioutput == "raw_values"/elif:multioutput == "uniform_average"/assign:multioutput {lead}
pass None as weights to np.average: uniform mean

## mean_pinball_loss#if:isinstance(multioutput, str)/if:multioutput == "raw_values"/elif:multioutput == "uniform_average"/assign:multioutput {lead}
pass None as weights to np.average: uniform mean

## mean_absolute_percentage_error#if:isinstance(multioutput, str)/if:multioutput == "raw_values"/elif:multioutput == "uniform_average"/assign:multioutput {lead}
pass None as weights to np.average: uniform mean

## mean_squared_error#if:isinstance(multioutput, str)/if:multioutput == "raw_values"/elif:multioutput == "uniform_average"/assign:multioutput {lead}
pass None as weights to np.average: uniform mean

## median_absolute_error#if:isinstance(multioutput, str)/if:multioutput == "raw_values"/elif:multioutput == "uniform_average"/assign:multioutput {lead}
pass None as weights to np.average: uniform mean

## _assemble_r2_explained_variance {doc}
Common part used by explained variance score and :math:`R^2` score.

## _assemble_r2_explained_variance#if:not force_finite/assign:output_scores {lead}
Standard formula, that may lead to NaN or -Inf

## _assemble_r2_explained_variance#if:not force_finite/else/assign:output_scores {lead}
Default = Zero Numerator = perfect predictions. Set to 1.0
(note: even if denominator is zero, thus avoiding NaN scores)

## _assemble_r2_explained_variance#if:not force_finite/else/assign:valid_score {lead}
Non-zero Numerator and Non-zero Denominator: use the formula

## _assemble_r2_explained_variance#if:not force_finite/else/assign:output_scores[nonzero_numerator & ~nonzero_denominator] {lead}
Non-zero Numerator and Zero Denominator:
arbitrary set to 0.0 to avoid -inf scores

## _assemble_r2_explained_variance#if:isinstance(multioutput, str)/if:multioutput == "raw_values"/return {lead}
return scores individually

## _assemble_r2_explained_variance#if:isinstance(multioutput, str)/if:multioutput == "raw_values"/elif:multioutput == "uniform_average"/assign:avg_weights {lead}
Passing None as weights to np.average results is uniform mean

## _assemble_r2_explained_variance#if:isinstance(multioutput, str)/if:multioutput == "raw_values"/elif:multioutput == "variance_weighted"/if:not np.any(nonzero_denominator)/assign:avg_weights {lead}
All weights are zero, np.average would raise a ZeroDiv error.
This only happens when all y are constant (or 1-element long)
Since weights are all equal, fall back to uniform weights.

## _mean_tweedie_deviance {doc}
Mean Tweedie deviance regression loss.

## _mean_tweedie_deviance#if:p < 0/assign:dev {lead}
'Extreme stable', y any real number, y_pred > 0

## _mean_tweedie_deviance#if:p < 0/elif:p == 0/assign:dev {lead}
Normal distribution, y and y_pred any real number

## _mean_tweedie_deviance#if:p < 0/elif:p == 1/assign:dev {lead}
Poisson distribution

## _mean_tweedie_deviance#if:p < 0/elif:p == 2/assign:dev {lead}
Gamma distribution

## mean_tweedie_deviance#if:power < 0/if:(y_pred <= 0).any() {lead}
'Extreme stable', y any real number, y_pred > 0

## mean_tweedie_deviance#if:power < 0/elif:power == 0/pass {lead}
Normal, y and y_pred can be any real number

## mean_tweedie_deviance#if:power < 0/elif:1 <= power < 2/if:(y_true < 0).any() or (y_pred <= 0).any() {lead}
Poisson and compound Poisson distribution, y >= 0, y_pred > 0

## mean_tweedie_deviance#if:power < 0/elif:power >= 2/if:(y_true <= 0).any() or (y_pred <= 0).any() {lead}
Gamma and Extreme stable distribution, y and y_pred > 0

## mean_tweedie_deviance#if:power < 0/else/raise:ValueError {lead}
Unreachable statement

## d2_pinball_score#if:isinstance(multioutput, str)/if:multioutput == "raw_values"/return {lead}
return scores individually

## d2_pinball_score#if:isinstance(multioutput, str)/if:multioutput == "raw_values"/else {trail}
multioutput == "uniform_average"

## d2_pinball_score#if:isinstance(multioutput, str)/if:multioutput == "raw_values"/else/assign:avg_weights {lead}
passing None as weights to np.average results in uniform mean
