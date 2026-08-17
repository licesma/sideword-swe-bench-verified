from ...base import is_classifier


def _check_classifier_response_method(estimator, response_method):

    if response_method not in ("predict_proba", "decision_function", "auto"):
        raise ValueError(
            "response_method must be 'predict_proba', 'decision_function' or 'auto'"
        )

    error_msg = "response method {} is not defined in {}"
    if response_method != "auto":
        prediction_method = getattr(estimator, response_method, None)
        if prediction_method is None:
            raise ValueError(
                error_msg.format(response_method, estimator.__class__.__name__)
            )
    else:
        predict_proba = getattr(estimator, "predict_proba", None)
        decision_function = getattr(estimator, "decision_function", None)
        prediction_method = predict_proba or decision_function
        if prediction_method is None:
            raise ValueError(
                error_msg.format(
                    "decision_function or predict_proba", estimator.__class__.__name__
                )
            )

    return prediction_method


def _get_response(X, estimator, response_method, pos_label=None):
    classification_error = (
        "Expected 'estimator' to be a binary classifier, but got"
        f" {estimator.__class__.__name__}"
    )

    if not is_classifier(estimator):
        raise ValueError(classification_error)

    prediction_method = _check_classifier_response_method(estimator, response_method)
    y_pred = prediction_method(X)
    if pos_label is not None:
        try:
            class_idx = estimator.classes_.tolist().index(pos_label)
        except ValueError as e:
            raise ValueError(
                "The class provided by 'pos_label' is unknown. Got "
                f"{pos_label} instead of one of {set(estimator.classes_)}"
            ) from e
    else:
        class_idx = 1
        pos_label = estimator.classes_[class_idx]

    if y_pred.ndim != 1:
        y_pred_shape = y_pred.shape[1]
        if y_pred_shape != 2:
            raise ValueError(
                f"{classification_error} fit on multiclass ({y_pred_shape} classes)"
                " data"
            )
        y_pred = y_pred[:, class_idx]
    elif pos_label == estimator.classes_[0]:
        y_pred *= -1

    return y_pred, pos_label
