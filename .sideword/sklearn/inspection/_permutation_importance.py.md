---
style: numpy
---

## <module> {doc}
Permutation importance for estimators.

## _calculate_permutation_scores {doc}
Calculate score when `col_idx` is permuted.

## _calculate_permutation_scores#if:max_samples < X.shape[0] {lead}
Work on a copy of X to ensure thread-safety in case of threading based
parallelism. Furthermore, making a copy is also useful when the joblib
backend is 'loky' (default) or the old 'multiprocessing': in those cases,
if X is large it will be automatically be backed by a readonly memory map
(memmap). X.copy() on the other hand is always guaranteed to return a
writable data-structure whose columns can be shuffled inplace.

## _create_importances_bunch {doc}
Compute the importances as the decrease in score.

    Parameters
    ----------
    baseline_score : ndarray of shape (n_features,)
        The baseline score without permutation.
    permuted_score : ndarray of shape (n_features, n_repeats)
        The permuted scores for the `n` repetitions.

    Returns
    -------
    importances : :class:`~sklearn.utils.Bunch`
        Dictionary-like object, with the following attributes.
        importances_mean : ndarray, shape (n_features, )
            Mean of feature importance over `n_repeats`.
        importances_std : ndarray, shape (n_features, )
            Standard deviation over `n_repeats`.
        importances : ndarray, shape (n_features, n_repeats)
            Raw permutation importance scores.
    

## permutation_importance#assign:random_state {lead}
Precompute random seed from the random state to be used
to get a fresh independent RandomState instance for each
parallel call to _calculate_permutation_scores, irrespective of
the fact that variables are shared or not depending on the active
joblib backend (sequential, thread-based or process-based).

## permutation_importance#if:isinstance(baseline_score, dict)/return {lead}
unpack the permuted scores
