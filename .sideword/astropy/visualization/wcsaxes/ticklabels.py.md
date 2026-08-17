---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## TickLabels._stale {lead}
Stale if either xy positions haven't been calculated, or if
something changes that requires recomputing the positions

## TickLabels.__init__#if:"color" not in kwargs {lead}
Check rcParams

## TickLabels.add {doc}

        Add a label.

        Parameters
        ----------
        axis : str
            Axis to add label to.
        world : Quantity
            Coordinate value along this axis.
        pixel : [float, float]
            Pixel coordinates of the label. Deprecated and no longer used.
        angle : float
            Angle of the label.
        text : str
            Label text.
        axis_displacement : float
            Displacement from axis.
        data : [float, float]
            Data coordinates of the label.
        

## TickLabels.sort {doc}

        Sort by axis displacement, which allows us to figure out which parts
        of labels to not repeat.
        

## TickLabels.simplify_labels {doc}

        Figure out which parts of labels can be dropped to avoid repetition.
        

## TickLabels.simplify_labels#for:axis in self.world/for:i in range(1, len(self.world[axis]))/for:j in range(len(t1) - 1) {lead}
In the following loop, we need to ignore the last character,
hence the len(t1) - 1. This is because if we have two strings
like 13d14m15s we want to make sure that we keep the last
part (15s) even if the two labels are identical.

## TickLabels.simplify_labels#for:axis in self.world/for:i in range(1, len(self.world[axis]))/if:self.text[axis][i] == "$$" {lead}
Remove any empty LaTeX inline math mode string

## TickLabels._set_xy_alignments {doc}

        Compute and set the x, y positions and the horizontal/vertical alignment of
        each label.
        

## TickLabels._set_xy_alignments#for:axis in visible_axes/for:i in range(len(self.world[axis]))/if:self.text[axis][i] == "" {lead}
In the event that the label is empty (which is not expected
but could happen in unforeseen corner cases), we should just
skip to the next label.

## TickLabels._set_xy_alignments#for:axis in visible_axes/for:i in range(len(self.world[axis]))/if:isinstance(self._frame, RectangularFrame)/if:np.abs(self.angle[axis][i]) < 45.0 {lead}
This is just to preserve the current results, but can be
removed next time the reference images are re-generated.

## TickLabels._set_xy_alignments#for:axis in visible_axes/for:i in range(len(self.world[axis]))/if:isinstance(self._frame, RectangularFrame)/else/call:self.set_text {lead~1}
This is the more general code for arbitrarily oriented
axes

## TickLabels._set_xy_alignments#for:axis in visible_axes/for:i in range(len(self.world[axis]))/if:isinstance(self._frame, RectangularFrame)/else/call:self.set_text {lead~2}
Set initial position and find bounding box

## TickLabels._set_xy_alignments#for:axis in visible_axes/for:i in range(len(self.world[axis]))/if:isinstance(self._frame, RectangularFrame)/else/assign:width {lead}
Find width and height, as well as angle at which we
transition which side of the label we use to anchor the
label.

## TickLabels._set_xy_alignments#for:axis in visible_axes/for:i in range(len(self.world[axis]))/if:isinstance(self._frame, RectangularFrame)/else/assign:ax {lead}
Project axis angle onto bounding box

## TickLabels._set_xy_alignments#for:axis in visible_axes/for:i in range(len(self.world[axis]))/if:isinstance(self._frame, RectangularFrame)/else/if:np.abs(self.angle[axis][i]) < 45.0 {lead}
Set anchor point for label

## TickLabels._set_xy_alignments#for:axis in visible_axes/for:i in range(len(self.world[axis]))/if:isinstance(self._frame, RectangularFrame)/else/assign:dist {lead}
Find normalized vector along axis normal, so as to be
able to nudge the label away by a constant padding factor

## TickLabels._get_bb {doc}

        Get the bounding box of an individual label. n.b. _set_xy_alignment()
        must be called before this method.
        

## TickLabels.draw#for:axis in self.get_visible_axes()/for:i in range(len(self.world[axis]))/assign:bb {lead}
This implicitly sets the label text, position, alignment

## TickLabels.draw#for:axis in self.get_visible_axes()/for:i in range(len(self.world[axis]))/if:not self._exclude_overlapping or bb.count_overlaps(bboxes) == 0 {lead}
TODO: the problem here is that we might get rid of a label
that has a key starting bit such as -0:30 where the -0
might be dropped from all other labels.
