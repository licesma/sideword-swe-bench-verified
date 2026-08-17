---
style: plain
---

## <module> {doc}

====================
Auto Subplots Adjust
====================

Automatically adjust subplot parameters. This example shows a way to determine
a subplot parameter from the extent of the ticklabels using a callback on the
:doc:`draw_event</users/event_handling>`.

Note that a similar result would be achieved using `~.Figure.tight_layout`
or `~.Figure.constrained_layout`; this example shows how one could customize
the subplot parameter adjustment.


## on_draw#for:label in labels/assign:bboxi {lead}
the figure transform goes from relative coords->pixels and we
want the inverse of that

## on_draw#assign:bbox {lead}
this is the bbox that bounds all the bboxes, again in relative
figure coords

## on_draw#if:fig.subplotpars.left < bbox.width/call:fig.subplots_adjust {lead}
we need to move it over

## on_draw#if:fig.subplotpars.left < bbox.width/call:fig.subplots_adjust/arg:left {trail}
pad a little

## <module>#import:matplotlib {lead}
\############################################################################

------------

References
""""""""""

The use of the following functions, methods, classes and modules is shown
in this example:
