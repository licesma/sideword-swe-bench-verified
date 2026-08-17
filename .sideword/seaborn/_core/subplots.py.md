---
style: numpy
---

## <module>#if:TYPE_CHECKING {trail}
TODO move to seaborn._core.typing?

## Subplots {doc}

    Interface for creating and using matplotlib subplots based on seaborn parameters.

    Parameters
    ----------
    subplot_spec : dict
        Keyword args for :meth:`matplotlib.figure.Figure.subplots`.
    facet_spec : dict
        Parameters that control subplot faceting.
    pair_spec : dict
        Parameters that control subplot pairing.
    data : PlotData
        Data used to define figure setup.

    

## Subplots.__init__#param:subplot_spec {trail}
TODO define as TypedDict

## Subplots._check_dimension_uniqueness {doc}
Reject specs that pair and facet on (or wrap to) same figure dimension.

## Subplots._check_dimension_uniqueness#if:err is not None/raise:RuntimeError {trail}
TODO what err class? Define PlotSpecError?

## Subplots._determine_grid_dimensions {doc}
Parse faceting and pairing information to define figure structure.

## Subplots._handle_wrapping {doc}
Update figure structure parameters based on facet/pair wrapping.

## Subplots._determine_axis_sharing {doc}
Update subplot spec with default or specified axis sharing parameters.

## Subplots._determine_axis_sharing#for:axis in "xy"/if:key not in self.subplot_spec {lead}
Always use user-specified value, if present

## Subplots._determine_axis_sharing#for:axis in "xy"/if:key not in self.subplot_spec/if:axis in pair_spec.get("structure", {})/if:self.wrap is None and pair_spec.get("cross", True) {lead}
Paired axes are shared along one dimension by default

## Subplots._determine_axis_sharing#for:axis in "xy"/if:key not in self.subplot_spec/if:axis in pair_spec.get("structure", {})/else/assign:val {lead}
This will pick up faceted plots, as well as single subplot
figures, where the value doesn't really matter

## Subplots.init_figure {doc}
Initialize matplotlib objects and add seaborn-relevant metadata.

## Subplots.init_figure#returns {post}
TODO reduce need to pass pair_spec here?

## Subplots.init_figure#if:isinstance(target, mpl.axes.Axes)/if:max(self.subplot_spec["nrows"], self.subplot_spec["ncols"]) > 1/try/except:AttributeError {trail}
SubFigure added in mpl 3.4

## Subplots.init_figure#if:isinstance(target, mpl.axes.Axes)/elif:hasattr(mpl.figure, "SubFigure") and isinstance(target, mpl.figure.SubFigure) {lead}
Added in mpl 3.4

## Subplots.init_figure#if:self.wrap/assign:axs_flat {lead}
Remove unused Axes and flatten the rest into a (2D) vector

## Subplots.init_figure#assign:iter_axs {lead}
Get i, j coordinates for each Axes object
Note that i, j are with respect to faceting/pairing,
not the subplot grid itself, (which only matters in the case of wrapping).

## Subplots.__iter__ {trail}
TODO TypedDict?

## Subplots.__iter__ {doc}
Yield each subplot dictionary with Axes object and metadata.

## Subplots.__len__ {doc}
Return the number of subplots in this figure.
