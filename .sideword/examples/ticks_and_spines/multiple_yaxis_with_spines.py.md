---
style: plain
---

## <module> {doc}

==========================
Multiple Yaxis With Spines
==========================

Create multiple y axes with a shared x axis. This is done by creating
a `~.axes.Axes.twinx` axes, turning all spines but the right one invisible
and offset its position using `~.spines.Spine.set_position`.

Note that this approach uses `matplotlib.axes.Axes` and their
:class:`Spines<~matplotlib.spines.Spine>`. An alternative approach for parasite
axes is shown in the :doc:`/gallery/axisartist/demo_parasite_axes` and
:doc:`/gallery/axisartist/demo_parasite_axes2` examples.


## <module>#call:par2.spines["right"].set_position {lead}
Offset the right spine of par2.  The ticks and label have already been
placed on the right by twinx above.

## <module>#call:make_patch_spines_invisible {lead}
Having been created by twinx, par2 has its frame off, so the line of its
detached spine is invisible.  First, activate the frame but make the patch
and spines invisible.

## <module>#call:par2.spines["right"].set_visible {lead}
Second, show the right spine.
