---
style: numpy
---

## <module> {doc}

Sequential feature selection


## SequentialFeatureSelector.fit {doc}
Learn the features to select from X.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Training vectors, where `n_samples` is the number of samples and
            `n_features` is the number of predictors.

        y : array-like of shape (n_samples,), default=None
            Target values. This parameter may be ignored for
            unsupervised learning.

        Returns
        -------
        self : object
            Returns the instance itself.
        

## SequentialFeatureSelector.fit#if:self.n_features_to_select in ("warn", None)~1 {lead}
FIXME: to be removed in 1.3

## SequentialFeatureSelector.fit#if:self.n_features_to_select in ("warn", None)~1/call:warnings.warn {lead}
for backwards compatibility

## SequentialFeatureSelector.fit#assign:error_msg {lead}
FIXME: to be fixed in 1.3

## SequentialFeatureSelector.fit#if:self.n_features_to_select in ("warn", None)~2/elif:self.n_features_to_select == "auto"/if:self.tol is not None/assign:self.n_features_to_select_ {lead}
With auto feature selection, `n_features_to_select_` will be updated
to `support_.sum()` after features are selected.

## SequentialFeatureSelector.fit#assign:current_mask {lead}
the current mask corresponds to the set of features:
- that we have already *selected* if we do forward selection
- that we have already *excluded* if we do backward selection

## SequentialFeatureSelector._get_best_new_feature_score#assign:candidate_feature_indices {lead}
Return the best new feature and its score to add to the current_mask,
i.e. return the best new feature and its score to add (resp. remove)
when doing forward selection (resp. backward selection).
Feature will be added if the current score and past score are greater
than tol when n_feature is auto,
