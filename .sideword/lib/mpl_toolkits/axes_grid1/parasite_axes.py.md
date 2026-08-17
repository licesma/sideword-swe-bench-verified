---
style: numpy
---

## ParasiteAxesBase.cla#if:self._axisbelow {lead}
In mpl's Axes, zorders of x- and y-axis are originally set
within Axes.draw().

## ParasiteAxesBase.pick#call:super().pick {lead}
This most likely goes to Artist.pick (depending on axes_class given
to the factory), which only handles pick events registered on the
axes associated with each child:

## ParasiteAxesBase.pick#for:a in self.get_children() {lead}
But parasite axes are additionally given pick events from their host
axes (cf. HostAxesBase.pick), which we handle here:

## HostAxesBase.get_aux_axes#call:self.parasites.append {lead}
note that ax2.transData == tr + ax1.transData
Anything you draw in ax2 will match the ticks and grids of ax1.

## HostAxesBase.pick#for:a in self.parasites {lead}
Also pass pick events on to parasite axes and, in turn, their
children (cf. ParasiteAxesBase.pick)

## HostAxesBase.twinx {doc}

        Create a twin of Axes with a shared x-axis but independent y-axis.

        The y-axis of self will have ticks on the left and the returned axes
        will have ticks on the right.
        

## HostAxesBase.twiny {doc}

        Create a twin of Axes with a shared y-axis but independent x-axis.

        The x-axis of self will have ticks on the bottom and the returned axes
        will have ticks on the top.
        

## HostAxesBase.twin {doc}

        Create a twin of Axes with no shared axis.

        While self will have ticks on the left and bottom axis, the returned
        axes will have ticks on the top and right axis.
        

## host_axes {doc}

    Create axes that can act as a hosts to parasitic axes.

    Parameters
    ----------
    figure : `matplotlib.figure.Figure`
        Figure to which the axes will be added. Defaults to the current figure
        `pyplot.gcf()`.

    *args, **kwargs
        Will be passed on to the underlying ``Axes`` object creation.
    

## host_subplot {doc}

    Create a subplot that can act as a host to parasitic axes.

    Parameters
    ----------
    figure : `matplotlib.figure.Figure`
        Figure to which the subplot will be added. Defaults to the current
        figure `pyplot.gcf()`.

    *args, **kwargs
        Will be passed on to the underlying ``Axes`` object creation.
    
