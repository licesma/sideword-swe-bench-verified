---
style: numpy
---

## ParasiteAxesBase.pick#call:super().pick {lead}
This most likely goes to Artist.pick (depending on axes_class given
to the factory), which only handles pick events registered on the
axes associated with each child:

## ParasiteAxesBase.pick#for:a in self.get_children() {lead}
But parasite axes are additionally given pick events from their host
axes (cf. HostAxesBase.pick), which we handle here:

## ParasiteAxesBase._set_lim_and_transforms {lead}
aux_transform support

## ParasiteAxesBase._sync_lims {post}
end of aux_transform support

## HostAxesBase.get_aux_axes {doc}

        Add a parasite axes to this host.

        Despite this method's name, this should actually be thought of as an
        ``add_parasite_axes`` method.

        .. versionchanged:: 3.7
           Defaults to same base axes class as host axes.

        Parameters
        ----------
        tr : `~matplotlib.transforms.Transform` or None, default: None
            If a `.Transform`, the following relation will hold:
            ``parasite.transData = tr + host.transData``.
            If None, the parasite's and the host's ``transData`` are unrelated.
        viewlim_mode : {"equal", "transform", None}, default: "equal"
            How the parasite's view limits are set: directly equal to the
            parent axes ("equal"), equal after application of *tr*
            ("transform"), or independently (None).
        axes_class : subclass type of `~matplotlib.axes.Axes`, optional
            The `~.axes.Axes` subclass that is instantiated.  If None, the base
            class of the host axes is used.
        kwargs
            Other parameters are forwarded to the parasite axes constructor.
        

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
        

## HostAxesBase._add_twin_axes {doc}

        Helper for `.twinx`/`.twiny`/`.twin`.

        *kwargs* are forwarded to the parasite axes constructor.
        

## host_axes {doc}

    Create axes that can act as a hosts to parasitic axes.

    Parameters
    ----------
    figure : `~matplotlib.figure.Figure`
        Figure to which the axes will be added. Defaults to the current figure
        `.pyplot.gcf()`.

    *args, **kwargs
        Will be passed on to the underlying `~.axes.Axes` object creation.
    
