---
style: plain
---

## SubplotBase {doc}

    Base class for subplots, which are :class:`Axes` instances with
    additional methods to facilitate generating and manipulating a set
    of :class:`Axes` within a figure.
    

## SubplotBase.__init__ {doc}

        *fig* is a :class:`matplotlib.figure.Figure` instance.

        *args* is the tuple (*numRows*, *numCols*, *plotNum*), where
        the array of subplots in the figure has dimensions *numRows*,
        *numCols*, and where *plotNum* is the number of the subplot
        being created.  *plotNum* starts at 1 in the upper left
        corner and increases to the right.

        If *numRows* <= *numCols* <= *plotNum* < 10, *args* can be the
        decimal integer *numRows* * 100 + *numCols* * 10 + *plotNum*.
        

## SubplotBase.__init__#if:len(args) == 1/if:isinstance(args[0], SubplotSpec)/else/assign:self._subplotspec {post}
num - 1 for converting from MATLAB to python indexing

## SubplotBase.__init__#if:len(args) == 1/elif:len(args) == 3/if:isinstance(num, tuple) and len(num) == 2/else/assign:self._subplotspec {post}
num - 1 for converting from MATLAB to python indexing

## SubplotBase.__init__#call:self._axes_class.__init__ {lead}
_axes_class is set in the subplot_class_factory

## SubplotBase.__init__#if:self._subplotspec._layoutbox is None {lead}
add a layout box to this, for both the full axis, and the poss
of the axis.  We need both because the axes may become smaller
due to parasitic axes and hence no longer fill the subplotspec.

## SubplotBase.__reduce__#assign:axes_class {lead}
get the first axes class which does not inherit from a subplotbase

## SubplotBase.get_geometry {doc}
get the subplot geometry, e.g., 2,2,3

## SubplotBase.get_geometry#return/item:rows {trail}
for compatibility

## SubplotBase.change_geometry {lead}
COVERAGE NOTE: Never used internally or from examples

## SubplotBase.change_geometry {doc}
change subplot geometry, e.g., from 1,1,1 to 2,2,3

## SubplotBase.get_subplotspec {doc}
get the SubplotSpec instance associated with the subplot

## SubplotBase.set_subplotspec {doc}
set the SubplotSpec instance associated with the subplot

## SubplotBase.get_gridspec {doc}
get the GridSpec instance associated with the subplot

## SubplotBase.update_params {doc}
update the subplot position from fig.subplotpars

## SubplotBase.label_outer {lead}
COVERAGE NOTE: Never used internally.

## SubplotBase.label_outer {doc}
Only show "outer" labels and tick labels.

        x-labels are only kept for subplots on the last row; y-labels only for
        subplots on the first column.
        

## SubplotBase._make_twin_axes {doc}

        Make a twinx axes of self. This is used for twinx and twiny.
        

## SubplotBase._make_twin_axes#if:'sharex' in kwargs and 'sharey' in kwargs/if:kwargs["sharex"] is not self and kwargs["sharey"] is not self {lead}
The following line is added in v2.2 to avoid breaking Seaborn,
which currently uses this internal API.

## SubplotBase._make_twin_axes#assign:sentinel {lead}
The dance here with label is to force add_subplot() to create a new
Axes (by passing in a label never seen before).  Note that this does
not affect plot reactivation by subplot() as twin axes can never be
reactivated by subplot().

## SubplotBase._make_twin_axes#if:self._layoutbox is not None and twin._layoutbox is not None/call:twin._layoutbox.constrain_same {lead}
make the layout boxes be explicitly the same

## _subplot_classes {lead~1}
this here to support cartopy which was using a private part of the
API to register their Axes subclasses.

## _subplot_classes {lead~2}
In 3.1 this should be changed to a dict subclass that warns on use
In 3.3 to a dict subclass that raises a useful exception on use
In 3.4 should be removed

## _subplot_classes {lead~3}
The slow timeline is to give cartopy enough time to get several
release out before we break them.

## subplot_class_factory {doc}

    This makes a new class that inherits from `.SubplotBase` and the
    given axes_class (which is assumed to be a subclass of `.axes.Axes`).
    This is perhaps a little bit roundabout to make a new class on
    the fly like this, but it means that a new Subplot class does
    not have to be created for every type of Axes.
    

## subplot_class_factory#try/return {lead}
Avoid creating two different instances of GeoAxesSubplot...
Only a temporary backcompat fix.  This should be removed in
3.4

## Subplot {lead}
This is provided for backward compatibility

## _picklable_subplot_class_constructor {doc}

    This stub class exists to return the appropriate subplot class when called
    with an axes class. This is purely to allow pickling of Axes and Subplots.
    
