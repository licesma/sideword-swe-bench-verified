---
style: numpy
---

## <module> {doc}
Metrics to assess performance on classification task given scores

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
         Noel Dawe <noel@dawe.me>
License: BSD 3 clause

## auc#if:reorder is True/assign:order {lead}
reorder the data points according to the x axis and using y to
break ties

## auc#if:isinstance(area, np.memmap)/assign:area {lead}
Reductions such as .sum used internally in np.trapz do not return a
scalar by default for numpy.memmap instances contrary to
regular numpy.ndarray instances.

## average_precision_score._binary_uninterpolated_average_precision#return {lead}
Return the step function integral
The following works because the last entry of precision is
guaranteed to be 1, as returned by precision_recall_curve

## roc_auc_score._binary_roc_auc_score#assign:stop {lead}
Add a single point at max_fpr by linear interpolation

## roc_auc_score._binary_roc_auc_score#assign:min_area {lead}
McClish correction: standardize result to be 0.5 if non-discriminant
and 1 if maximal

## _binary_clf_curve {doc}
Calculate true and false positives per binary classification threshold.

    Parameters
    ----------
    y_true : array, shape = [n_samples]
        True targets of binary classification

    y_score : array, shape = [n_samples]
        Estimated probabilities or decision function

    pos_label : int or str, default=None
        The label of the positive class

    sample_weight : array-like of shape = [n_samples], optional
        Sample weights.

    Returns
    -------
    fps : array, shape = [n_thresholds]
        A count of false positives, at index i being the number of negative
        samples assigned a score >= thresholds[i]. The total number of
        negative samples is equal to fps[-1] (thus true negatives are given by
        fps[-1] - fps).

    tps : array, shape = [n_thresholds <= len(np.unique(y_score))]
        An increasing count of true positives, at index i being the number
        of positive samples assigned a score >= thresholds[i]. The total
        number of positive samples is equal to tps[-1] (thus false negatives
        are given by tps[-1] - tps).

    thresholds : array, shape = [n_thresholds]
        Decreasing score values.
    

## _binary_clf_curve#assign:y_type {lead}
Check to make sure y_true is valid

## _binary_clf_curve#assign:classes {lead}
ensure binary classification if pos_label is not specified

## _binary_clf_curve#assign:y_true~2 {lead}
make y_true a boolean vector

## _binary_clf_curve#assign:desc_score_indices {lead}
sort scores and corresponding truth values

## _binary_clf_curve#assign:distinct_value_indices {lead}
y_score typically has many tied values. Here we extract
the indices associated with the distinct values. We also
concatenate a value for the end of the curve.

## _binary_clf_curve#assign:tps {lead}
accumulate the true positives with decreasing threshold

## _binary_clf_curve#if:sample_weight is not None~3/assign:fps {lead}
express fps as a cumsum to ensure fps is increasing even in
the presence of floating point errors

## precision_recall_curve#assign:last_ind {lead}
stop when full recall attained
and reverse the outputs so recall is decreasing

## roc_curve#if:drop_intermediate and len(fps) > 2 {lead}
Attempt to drop thresholds corresponding to points in between and
collinear with other points. These are always suboptimal and do not
appear on a plotted ROC curve (and thus do not affect the AUC).
Here np.diff(_, 2) is used as a "second derivative" to tell if there
is a corner at the point. Both fps and tps must be tested to handle
thresholds with multiple data points (which are combined in
_binary_clf_curve). This keeps all cases where the point should be kept,
but does not drop more complicated cases like fps = [1, 3, 7],
tps = [1, 2, 4]; there is no harm in keeping too many thresholds.

## roc_curve#if:tps.size == 0 or fps[0] != 0 or tps[0] != 0/assign:tps {lead}
Add an extra threshold position if necessary
to make sure that the curve starts at (0, 0)

## label_ranking_average_precision_score#assign:y_type {lead}
Handle badly formatted array and the degenerate case with one label

## label_ranking_average_precision_score#for:i, (start, stop) in enumerate(zip(y_true.indptr, y_true.indptr[1:]))/if:relevant.size == 0 or relevant.size == n_labels/assign:out {lead}
If all labels are relevant or unrelevant, the score is also
equal to 1. The label ranking has no meaning.

## coverage_error {doc}
Coverage error measure

    Compute how far we need to go through the ranked scores to cover all
    true labels. The best value is equal to the average number
    of labels in ``y_true`` per sample.

    Ties in ``y_scores`` are broken by giving maximal rank that would have
    been assigned to all tied values.

    Note: Our implementation's score is 1 greater than the one given in
    Tsoumakas et al., 2010. This extends it to handle the degenerate case
    in which an instance has 0 true labels.

    Read more in the :ref:`User Guide <coverage_error>`.

    Parameters
    ----------
    y_true : array, shape = [n_samples, n_labels]
        True binary labels in binary indicator format.

    y_score : array, shape = [n_samples, n_labels]
        Target scores, can either be probability estimates of the positive
        class, confidence values, or non-thresholded measure of decisions
        (as returned by "decision_function" on some classifiers).

    sample_weight : array-like of shape = [n_samples], optional
        Sample weights.

    Returns
    -------
    coverage_error : float

    References
    ----------
    .. [1] Tsoumakas, G., Katakis, I., & Vlahavas, I. (2010).
           Mining multi-label data. In Data mining and knowledge discovery
           handbook (pp. 667-685). Springer US.

    

## label_ranking_loss {doc}
Compute Ranking loss measure

    Compute the average number of label pairs that are incorrectly ordered
    given y_score weighted by the size of the label set and the number of
    labels not in the label set.

    This is similar to the error set size, but weighted by the number of
    relevant and irrelevant labels. The best performance is achieved with
    a ranking loss of zero.

    Read more in the :ref:`User Guide <label_ranking_loss>`.

    .. versionadded:: 0.17
       A function *label_ranking_loss*

    Parameters
    ----------
    y_true : array or sparse matrix, shape = [n_samples, n_labels]
        True binary labels in binary indicator format.

    y_score : array, shape = [n_samples, n_labels]
        Target scores, can either be probability estimates of the positive
        class, confidence values, or non-thresholded measure of decisions
        (as returned by "decision_function" on some classifiers).

    sample_weight : array-like of shape = [n_samples], optional
        Sample weights.

    Returns
    -------
    loss : float

    References
    ----------
    .. [1] Tsoumakas, G., Katakis, I., & Vlahavas, I. (2010).
           Mining multi-label data. In Data mining and knowledge discovery
           handbook (pp. 667-685). Springer US.

    

## label_ranking_loss#for:i, (start, stop) in enumerate(zip(y_true.indptr, y_true.indptr[1:]))/assign:unique_scores, unique_inverse {lead}
Sort and bin the label scores

## label_ranking_loss#for:i, (start, stop) in enumerate(zip(y_true.indptr, y_true.indptr[1:]))/assign:loss[i] {lead}
if the scores are ordered, it's possible to count the number of
incorrectly ordered paires in linear time by cumulatively counting
how many false labels of a given score have a score higher than the
accumulated true labels with lower score.

## label_ranking_loss#assign:loss[np.logical_or(n_positives == 0, n_positives == n_labels)] {lead}
When there is no positive or no negative labels, those values should
be consider as correct, i.e. the ranking doesn't matter.
