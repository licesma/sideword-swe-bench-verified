---
style: numpy
---

## _IDCounter {doc}
Generate sequential ids with a prefix.

## _VisualBlock {doc}
HTML Representation of Estimator

    Parameters
    ----------
    kind : {'serial', 'parallel', 'single'}
        kind of HTML block

    estimators : list of estimators or `_VisualBlock`s or a single estimator
        If kind != 'single', then `estimators` is a list of
        estimators.
        If kind == 'single', then `estimators` is a single estimator.

    names : list of str, default=None
        If kind != 'single', then `names` corresponds to estimators.
        If kind == 'single', then `names` is a single string corresponding to
        the single estimator.

    name_details : list of str, str, or None, default=None
        If kind != 'single', then `name_details` corresponds to `names`.
        If kind == 'single', then `name_details` is a single string
        corresponding to the single estimator.

    dash_wrapped : bool, default=True
        If true, wrapped HTML element will be wrapped with a dashed border.
        Only active when kind != 'single'.
    

## _write_label_html {doc}
Write labeled html with or without a dropdown with named details

## _write_label_html#call:out.write~2/arg:"</div></div>" {trail}
outer_class inner_class

## _get_visual_block {doc}
Generate information about how to display an estimator.

## _get_visual_block#if:hasattr(estimator, "get_params") and not isclass(estimator) {lead}
check if estimator looks like a meta estimator wraps estimators

## _write_estimator_html {doc}
Write estimator to html in serial, parallel, or by itself (single).

## _write_estimator_html#if:est_block.kind in ("serial", "parallel")/for:est, name, name_details in est_infos/if:kind == "serial"/else {trail}
parallel

## _write_estimator_html#if:est_block.kind in ("serial", "parallel")/for:est, name, name_details in est_infos/if:kind == "serial"/else/assign:serial_block {lead}
wrap element in a serial visualblock

## _write_estimator_html#if:est_block.kind in ("serial", "parallel")/for:est, name, name_details in est_infos/if:kind == "serial"/else/call:out.write~2/arg:"</div>" {trail}
sk-parallel-item

## estimator_html_repr {doc}
Build a HTML representation of an estimator.

    Read more in the :ref:`User Guide <visualizing_composite_estimators>`.

    Parameters
    ----------
    estimator : estimator object
        The estimator to visualize.

    Returns
    -------
    html: str
        HTML representation of estimator.
    

## estimator_html_repr#with:closing(StringIO())/assign:fallback_msg {lead}
The fallback message is shown by default and loading the CSS sets
div.sk-text-repr-fallback to display: none to hide the fallback message.

If the notebook is trusted, the CSS is loaded which hides the fallback
message. If the notebook is not trusted, then the CSS is not loaded and the
fallback message is shown by default.

The reverse logic applies to HTML repr div.sk-container.
div.sk-container is hidden by default and the loading the CSS displays it.
