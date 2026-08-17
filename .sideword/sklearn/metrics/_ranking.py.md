---
style: numpy
---

## <module> {doc}
Metrics to assess performance on classification task given scores.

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
         Michal Karbownik <michakarbownik@gmail.com>
License: BSD 3 clause

## auc#if:isinstance(area, np.memmap)/assign:area {lead}
Reductions such as .sum used internally in np.trapz do not return a
scalar by default for numpy.memmap instances contrary to
regular numpy.ndarray instances.

## average_precision_score._binary_uninterpolated_average_precision#return {lead}
Return the step function integral
The following works because the last entry of precision is
guaranteed to be 1, as returned by precision_recall_curve

## average_precision_score#if:y_type == "multilabel-indicator" and pos_label != 1/elif:y_type == "binary"/assign:present_labels {lead}
Convert to Python primitive type to avoid NumPy type / Python str
comparison. See https://github.com/numpy/numpy/issues/6784

## det_curve#assign:first_ind {lead}
start with false positives zero

## det_curve#assign:last_ind {lead}
stop with false negatives zero

## det_curve#return {lead}
reverse the output such that list of false positives is decreasing

## _binary_roc_auc_score {doc}
Binary roc auc score.

## _binary_roc_auc_score#assign:stop {lead}
Add a single point at max_fpr by linear interpolation

## _binary_roc_auc_score#assign:min_area {lead}
McClish correction: standardize result to be 0.5 if non-discriminant
and 1 if maximal

## roc_auc_score#if:y_type == "multiclass" or ( y_type == "binary" and y_score.ndim == 2 and y_score.shape[1] > 2 )/if:max_fpr is not None and max_fpr != 1.0 {lead}
do not support partial ROC computation for multiclass

## roc_auc_score#if:y_type == "multiclass" or ( y_type == "binary" and y_score.ndim == 2 and y_score.shape[1] > 2 )/else {trail}
multilabel-indicator

## _multiclass_roc_auc_score {doc}
Multiclass roc auc score.

    Parameters
    ----------
    y_true : array-like of shape (n_samples,)
        True multiclass labels.

    y_score : array-like of shape (n_samples, n_classes)
        Target scores corresponding to probability estimates of a sample
        belonging to a particular class

    labels : array-like of shape (n_classes,) or None
        List of labels to index ``y_score`` used for multiclass. If ``None``,
        the lexical order of ``y_true`` is used to index ``y_score``.

    multi_class : {'ovr', 'ovo'}
        Determines the type of multiclass configuration to use.
        ``'ovr'``:
            Calculate metrics for the multiclass case using the one-vs-rest
            approach.
        ``'ovo'``:
            Calculate metrics for the multiclass case using the one-vs-one
            approach.

    average : {'micro', 'macro', 'weighted'}
        Determines the type of averaging performed on the pairwise binary
        metric scores
        ``'micro'``:
            Calculate metrics for the binarized-raveled classes. Only supported
            for `multi_class='ovr'`.

        .. versionadded:: 1.2

        ``'macro'``:
            Calculate metrics for each label, and find their unweighted
            mean. This does not take label imbalance into account. Classes
            are assumed to be uniformly distributed.
        ``'weighted'``:
            Calculate metrics for each label, taking into account the
            prevalence of the classes.

    sample_weight : array-like of shape (n_samples,) or None
        Sample weights.

    

## _multiclass_roc_auc_score#if:not np.allclose(1, y_score.sum(axis=1)) {lead}
validation of the input y_score

## _multiclass_roc_auc_score#assign:average_options {lead}
validation for multiclass parameter specifications

## _multiclass_roc_auc_score#if:multi_class == "ovo"/return {lead}
Hand & Till (2001) implementation (ovo)

## _multiclass_roc_auc_score#if:multi_class == "ovo"/else/assign:y_true_multilabel {lead}
ovr is same as multi-label

## _binary_clf_curve {doc}
Calculate true and false positives per binary classification threshold.

    Parameters
    ----------
    y_true : ndarray of shape (n_samples,)
        True targets of binary classification.

    y_score : ndarray of shape (n_samples,)
        Estimated probabilities or output of a decision function.

    pos_label : int, float, bool or str, default=None
        The label of the positive class.

    sample_weight : array-like of shape (n_samples,), default=None
        Sample weights.

    Returns
    -------
    fps : ndarray of shape (n_thresholds,)
        A count of false positives, at index i being the number of negative
        samples assigned a score >= thresholds[i]. The total number of
        negative samples is equal to fps[-1] (thus true negatives are given by
        fps[-1] - fps).

    tps : ndarray of shape (n_thresholds,)
        An increasing count of true positives, at index i being the number
        of positive samples assigned a score >= thresholds[i]. The total
        number of positive samples is equal to tps[-1] (thus false negatives
        are given by tps[-1] - tps).

    thresholds : ndarray of shape (n_thresholds,)
        Decreasing score values.
    

## _binary_clf_curve#assign:y_type {lead}
Check to make sure y_true is valid

## _binary_clf_curve#if:sample_weight is not None~1 {lead}
Filter out zero-weighted samples, as they should not impact the result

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

## precision_recall_curve#assign:precision {lead}
Initialize the result array with zeros to make sure that precision[ps == 0]
does not contain uninitialized values.

## precision_recall_curve#if:tps[-1] == 0 {lead}
When no positive label in y_true, recall is set to 1 for all thresholds
tps[-1] == 0 <=> y_true == all negative labels

## precision_recall_curve#assign:sl {lead}
reverse the outputs so recall is decreasing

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

## roc_curve#assign:tps {lead}
Add an extra threshold position
to make sure that the curve starts at (0, 0)

## label_ranking_average_precision_score#assign:y_type {lead}
Handle badly formatted array and the degenerate case with one label

## label_ranking_average_precision_score#for:i, (start, stop) in enumerate(zip(y_true.indptr, y_true.indptr[1:]))/if:relevant.size == 0 or relevant.size == n_labels/assign:aux {lead}
If all labels are relevant or unrelevant, the score is also
equal to 1. The label ranking has no meaning.

## coverage_error {doc}
Coverage error measure.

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
    y_true : ndarray of shape (n_samples, n_labels)
        True binary labels in binary indicator format.

    y_score : ndarray of shape (n_samples, n_labels)
        Target scores, can either be probability estimates of the positive
        class, confidence values, or non-thresholded measure of decisions
        (as returned by "decision_function" on some classifiers).

    sample_weight : array-like of shape (n_samples,), default=None
        Sample weights.

    Returns
    -------
    coverage_error : float
        The coverage error.

    References
    ----------
    .. [1] Tsoumakas, G., Katakis, I., & Vlahavas, I. (2010).
           Mining multi-label data. In Data mining and knowledge discovery
           handbook (pp. 667-685). Springer US.
    

## label_ranking_loss {doc}
Compute Ranking loss measure.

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
    y_true : {ndarray, sparse matrix} of shape (n_samples, n_labels)
        True binary labels in binary indicator format.

    y_score : ndarray of shape (n_samples, n_labels)
        Target scores, can either be probability estimates of the positive
        class, confidence values, or non-thresholded measure of decisions
        (as returned by "decision_function" on some classifiers).

    sample_weight : array-like of shape (n_samples,), default=None
        Sample weights.

    Returns
    -------
    loss : float
        Average number of label pairs that are incorrectly ordered given
        y_score weighted by the size of the label set and the number of labels not
        in the label set.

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

## _dcg_sample_scores {doc}
Compute Discounted Cumulative Gain.

    Sum the true scores ranked in the order induced by the predicted scores,
    after applying a logarithmic discount.

    This ranking metric yields a high value if true labels are ranked high by
    ``y_score``.

    Parameters
    ----------
    y_true : ndarray of shape (n_samples, n_labels)
        True targets of multilabel classification, or true scores of entities
        to be ranked.

    y_score : ndarray of shape (n_samples, n_labels)
        Target scores, can either be probability estimates, confidence values,
        or non-thresholded measure of decisions (as returned by
        "decision_function" on some classifiers).

    k : int, default=None
        Only consider the highest k scores in the ranking. If `None`, use all
        outputs.

    log_base : float, default=2
        Base of the logarithm used for the discount. A low value means a
        sharper discount (top results are more important).

    ignore_ties : bool, default=False
        Assume that there are no ties in y_score (which is likely to be the
        case if y_score is continuous) for efficiency gains.

    Returns
    -------
    discounted_cumulative_gain : ndarray of shape (n_samples,)
        The DCG score for each sample.

    See Also
    --------
    ndcg_score : The Discounted Cumulative Gain divided by the Ideal Discounted
        Cumulative Gain (the DCG obtained for a perfect ranking), in order to
        have a score between 0 and 1.
    

## _tie_averaged_dcg {doc}

    Compute DCG by averaging over possible permutations of ties.

    The gain (`y_true`) of an index falling inside a tied group (in the order
    induced by `y_score`) is replaced by the average gain within this group.
    The discounted gain for a tied group is then the average `y_true` within
    this group times the sum of discounts of the corresponding ranks.

    This amounts to averaging scores for all possible orderings of the tied
    groups.

    (note in the case of dcg@k the discount is 0 after index k)

    Parameters
    ----------
    y_true : ndarray
        The true relevance scores.

    y_score : ndarray
        Predicted scores.

    discount_cumsum : ndarray
        Precomputed cumulative sum of the discounts.

    Returns
    -------
    discounted_cumulative_gain : float
        The discounted cumulative gain.

    References
    ----------
    McSherry, F., & Najork, M. (2008, March). Computing information retrieval
    performance measures efficiently in the presence of tied scores. In
    European conference on information retrieval (pp. 414-421). Springer,
    Berlin, Heidelberg.
    

## _ndcg_sample_scores {doc}
Compute Normalized Discounted Cumulative Gain.

    Sum the true scores ranked in the order induced by the predicted scores,
    after applying a logarithmic discount. Then divide by the best possible
    score (Ideal DCG, obtained for a perfect ranking) to obtain a score between
    0 and 1.

    This ranking metric yields a high value if true labels are ranked high by
    ``y_score``.

    Parameters
    ----------
    y_true : ndarray of shape (n_samples, n_labels)
        True targets of multilabel classification, or true scores of entities
        to be ranked.

    y_score : ndarray of shape (n_samples, n_labels)
        Target scores, can either be probability estimates, confidence values,
        or non-thresholded measure of decisions (as returned by
        "decision_function" on some classifiers).

    k : int, default=None
        Only consider the highest k scores in the ranking. If None, use all
        outputs.

    ignore_ties : bool, default=False
        Assume that there are no ties in y_score (which is likely to be the
        case if y_score is continuous) for efficiency gains.

    Returns
    -------
    normalized_discounted_cumulative_gain : ndarray of shape (n_samples,)
        The NDCG score for each sample (float in [0., 1.]).

    See Also
    --------
    dcg_score : Discounted Cumulative Gain (not normalized).

    

## _ndcg_sample_scores#assign:normalizing_gain {lead}
Here we use the order induced by y_true so we can ignore ties since
the gain associated to tied indices is the same (permuting ties doesn't
change the value of the re-ordered y_true)

## ndcg_score#if:y_true.min() < 0/call:warnings.warn {lead}
TODO(1.4): Replace warning w/ ValueError
