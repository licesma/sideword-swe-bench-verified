---
style: numpy
---

## <module> {doc}
Metrics to assess performance on classification task given class prediction.

Functions named as ``*_score`` return a scalar value to maximize: the higher
the better.

Function named as ``*_error`` or ``*_loss`` return a scalar value to minimize:
the lower the better.


## <module> {lead}
Authors: Alexandre Gramfort <alexandre.gramfort@inria.fr>
         Mathieu Blondel <mathieu@mblondel.org>
         Olivier Grisel <olivier.grisel@ensta.org>
         Arnaud Joly <a.joly@ulg.ac.be>
         Jochen Wersdorfer <jochen@wersdoerfer.de>
         Lars Buitinck
         Joel Nothman <joel.nothman@gmail.com>
         Noel Dawe <noel@dawe.me>
         Jatin Shah <jatindshah@gmail.com>
         Saurabh Jha <saurabh.jhaa@gmail.com>
         Bernardo Stein <bernardovstein@gmail.com>
         Shangwu Yao <shangwuyao@gmail.com>
         Michal Karbownik <michakarbownik@gmail.com>
License: BSD 3 clause

## _check_targets {doc}
Check that y_true and y_pred belong to the same classification task.

    This converts multiclass or binary types to a common shape, and raises a
    ValueError for a mix of multilabel and multiclass targets, a mix of
    multilabel formats, for the presence of continuous-valued or multioutput
    targets, or for targets of different lengths.

    Column vectors are squeezed to 1d, while multilabel formats are returned
    as CSR sparse label indicators.

    Parameters
    ----------
    y_true : array-like

    y_pred : array-like

    Returns
    -------
    type_true : one of {'multilabel-indicator', 'multiclass', 'binary'}
        The type of the true target data, as output by
        ``utils.multiclass.type_of_target``.

    y_true : array or indicator matrix

    y_pred : array or indicator matrix
    

## _check_targets#assign:y_type~2 {lead}
We can't have more than one value on y_type => The set is no more needed

## _check_targets#if:y_type not in ["binary", "multiclass", "multilabel-indicator"] {lead}
No metrics support "multiclass-multioutput" format

## _check_targets#if:y_type in ["binary", "multiclass"]/if:y_type == "binary"/try/except:TypeError/raise:TypeError {lead}
We expect y_true and y_pred to be of the same data type.
If `y_true` was provided to the classifier as strings,
`y_pred` given by the classifier will also be encoded with
strings. So we raise a meaningful error

## accuracy_score#assign:y_type, y_true, y_pred {lead}
Compute accuracy for each possible representation

## confusion_matrix#assign:need_index_conversion {lead}
If labels are not consecutive integers starting from zero, then
y_true and y_pred must be converted into index form

## confusion_matrix#assign:ind {lead}
intersect y_pred, y_true with labels, eliminate items not in labels

## confusion_matrix#if:not np.all(ind)/assign:sample_weight {lead}
also eliminate weights of eliminated items

## confusion_matrix#if:sample_weight.dtype.kind in {"i", "u", "b"} {lead}
Choose the accumulator dtype to always have high precision

## multilabel_confusion_matrix#if:y_true.ndim == 1/assign:tp {lead}
labels are now from 0 to len(labels) - 1 -> use bincount

## multilabel_confusion_matrix#if:y_true.ndim == 1/if:len(tp_bins)/else/assign:true_sum {lead}
Pathological case

## multilabel_confusion_matrix#if:y_true.ndim == 1/assign:indices {lead}
Retain only selected labels

## multilabel_confusion_matrix#if:y_true.ndim == 1/else/if:not np.array_equal(labels, present_labels) {lead}
All labels are index integers for multilabel.
Select labels:

## multilabel_confusion_matrix#if:y_true.ndim == 1/else/assign:true_and_pred {lead}
calculate weighted counts

## cohen_kappa_score {doc}
Compute Cohen's kappa: a statistic that measures inter-annotator agreement.

    This function computes Cohen's kappa [1]_, a score that expresses the level
    of agreement between two annotators on a classification problem. It is
    defined as

    .. math::
        \kappa = (p_o - p_e) / (1 - p_e)

    where :math:`p_o` is the empirical probability of agreement on the label
    assigned to any sample (the observed agreement ratio), and :math:`p_e` is
    the expected agreement when both annotators assign labels randomly.
    :math:`p_e` is estimated using a per-annotator empirical prior over the
    class labels [2]_.

    Read more in the :ref:`User Guide <cohen_kappa>`.

    Parameters
    ----------
    y1 : array-like of shape (n_samples,)
        Labels assigned by the first annotator.

    y2 : array-like of shape (n_samples,)
        Labels assigned by the second annotator. The kappa statistic is
        symmetric, so swapping ``y1`` and ``y2`` doesn't change the value.

    labels : array-like of shape (n_classes,), default=None
        List of labels to index the matrix. This may be used to select a
        subset of labels. If `None`, all labels that appear at least once in
        ``y1`` or ``y2`` are used.

    weights : {'linear', 'quadratic'}, default=None
        Weighting type to calculate the score. `None` means no weighted;
        "linear" means linear weighted; "quadratic" means quadratic weighted.

    sample_weight : array-like of shape (n_samples,), default=None
        Sample weights.

    Returns
    -------
    kappa : float
        The kappa statistic, which is a number between -1 and 1. The maximum
        value means complete agreement; zero or lower means chance agreement.

    References
    ----------
    .. [1] :doi:`J. Cohen (1960). "A coefficient of agreement for nominal scales".
           Educational and Psychological Measurement 20(1):37-46.
           <10.1177/001316446002000104>`
    .. [2] `R. Artstein and M. Poesio (2008). "Inter-coder agreement for
           computational linguistics". Computational Linguistics 34(4):555-596
           <https://www.mitpressjournals.org/doi/pdf/10.1162/coli.07-034-R2>`_.
    .. [3] `Wikipedia entry for the Cohen's kappa
            <https://en.wikipedia.org/wiki/Cohen%27s_kappa>`_.
    

## cohen_kappa_score#if:weights is None/else {trail}
"linear" or "quadratic"

## jaccard_score#if:average == "weighted"/if:not np.any(weights)/assign:weights {lead}
numerator is 0, and warning should have already been issued

## _prf_divide {doc}
Performs division and handles divide-by-zero.

    On zero-division, sets the corresponding result elements equal to
    0 or 1 (according to ``zero_division``). Plus, if
    ``zero_division != "warn"`` raises a warning.

    The metric, modifier and average arguments are used only for determining
    an appropriate warning.
    

## _prf_divide#assign:denominator[mask] {trail}
avoid infs/nans

## _prf_divide#assign:result[mask] {lead}
if ``zero_division=1``, set those with denominator == 0 equal to 1

## _prf_divide#if:zero_division != "warn" or metric not in warn_for {lead}
the user will be removing warnings if zero_division is set to something
different than its default value. If we are computing only f-score
the warning will be raised only if precision and recall are ill-defined

## _prf_divide#if:metric in warn_for and "f-score" in warn_for {lead}
build appropriate warning
E.g. "Precision and F-score are ill-defined and being set to 0.0 in
labels with no predicted samples. Use ``zero_division`` parameter to
control this behavior."

## _check_set_wise_labels {doc}
Validation associated with set-wise metrics.

    Returns identified labels.
    

## _check_set_wise_labels#assign:present_labels {lead}
Convert to Python primitive type to avoid NumPy type / Python str
comparison. See https://github.com/numpy/numpy/issues/6784

## precision_recall_fscore_support#assign:samplewise {lead}
Calculate tp_sum, pred_sum, true_sum ###

## precision_recall_fscore_support#assign:beta2 {lead}
Finally, we have all our sufficient statistics. Divide! #

## precision_recall_fscore_support#assign:precision {lead}
Divide, and on zero-division, set scores and/or warn according to
zero_division:

## precision_recall_fscore_support#if:zero_division == "warn" and ("f-score",) == warn_for {lead}
warn for f-score only if zero_division is warn, it is in warn_for
and BOTH prec and rec are ill-defined

## precision_recall_fscore_support#if:np.isposinf(beta) {lead}
if tp == 0 F will be 1 only if all predictions are zero, all labels are
zero, and zero_division=1. In all other case, 0

## precision_recall_fscore_support#if:np.isposinf(beta)/else/assign:denom[denom == 0.0] {trail}
avoid division by 0

## precision_recall_fscore_support#if:average == "weighted" {lead}
Average the results

## precision_recall_fscore_support#if:average == "weighted"/if:weights.sum() == 0/if:pred_sum.sum() == 0 {lead}
precision is zero_division if there are no positive predictions
recall is zero_division if there are no positive labels
fscore is zero_division if all labels AND predictions are
negative

## precision_recall_fscore_support#if:average is not None/assign:true_sum {trail}
return no support

## class_likelihood_ratios#if:cm.shape == (1, 1) {lead}
Case when `y_test` contains a single class and `y_test == y_pred`.
This may happen when cross-validating imbalanced data and should
not be interpreted as a perfect score.

## class_likelihood_ratios#if:cm.shape == (1, 1)/else/if:support_pos == 0 {lead}
If zero division warn and set scores to nan, else divide

## classification_report#assign:micro_is_accuracy {lead}
labelled micro average

## classification_report#assign:p, r, f1, s {lead}
compute per-class results without averaging

## classification_report#for:average in average_options {lead}
compute all applicable averages

## classification_report#for:average in average_options/assign:avg_p, avg_r, avg_f1, _ {lead}
compute averages with specified averaging method

## log_loss#assign:y_pred~2 {lead}
Clipping

## log_loss#if:y_pred.ndim == 1 {lead}
If y_pred is of single dimension, assume y_true to be binary
and then check.

## log_loss#assign:transformed_labels~2 {lead}
Check if dimensions are consistent.

## log_loss#assign:y_pred_sum {lead}
Renormalize

## hinge_loss#if:y_true_unique.size > 2/if:y_true_unique.size != pred_decision.shape[1] {lead}
pred_decision.ndim > 1 is true

## hinge_loss#if:y_true_unique.size > 2/else/assign:pred_decision~1 {lead}
Handles binary class case
this code assumes that positive and negative labels
are encoded as +1 and -1 respectively

## hinge_loss#call:np.clip {lead}
The hinge_loss doesn't penalize good enough predictions.

## brier_score_loss#try/except:ValueError/if:classes.dtype.kind not in ("O", "U", "S")/assign:pos_label {lead}
for backward compatibility, if classes are not string then
`pos_label` will correspond to the greater label
