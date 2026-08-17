---
style: numpy
---

## LearningCurveDisplay.plot {doc}
Plot visualization.

        Parameters
        ----------
        ax : matplotlib Axes, default=None
            Axes object to plot on. If `None`, a new figure and axes is
            created.

        negate_score : bool, default=False
            Whether or not to negate the scores obtained through
            :func:`~sklearn.model_selection.learning_curve`. This is
            particularly useful when using the error denoted by `neg_*` in
            `scikit-learn`.

        score_name : str, default=None
            The name of the score used to decorate the y-axis of the plot. If
            `None`, the generic name "Score" will be used.

        score_type : {"test", "train", "both"}, default="test"
            The type of score to plot. Can be one of `"test"`, `"train"`, or
            `"both"`.

        log_scale : bool, default=False
            Whether or not to use a logarithmic scale for the x-axis.

        std_display_style : {"errorbar", "fill_between"} or None, default="fill_between"
            The style used to display the score standard deviation around the
            mean score. If None, no standard deviation representation is
            displayed.

        line_kw : dict, default=None
            Additional keyword arguments passed to the `plt.plot` used to draw
            the mean score.

        fill_between_kw : dict, default=None
            Additional keyword arguments passed to the `plt.fill_between` used
            to draw the score standard deviation.

        errorbar_kw : dict, default=None
            Additional keyword arguments passed to the `plt.errorbar` used to
            draw mean score and standard deviation score.

        Returns
        -------
        display : :class:`~sklearn.model_selection.LearningCurveDisplay`
            Object that stores computed values.
        

## LearningCurveDisplay.plot#if:score_type == "train"/else {trail}
score_type == "both"

## LearningCurveDisplay.plot#if:std_display_style in ("fill_between", None)/if:line_kw is None {lead}
plot the mean score

## LearningCurveDisplay.fill_between_ {trail}
overwritten below by fill_between
