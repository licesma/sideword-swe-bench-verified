---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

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

## TickLabels.draw#for:axis in self.get_visible_axes()/for:i in range(len(self.world[axis]))/if:self.text[axis][i] == '' {lead}
In the event that the label is empty (which is not expected
but could happen in unforeseen corner cases), we should just
skip to the next label.

## TickLabels.draw#for:axis in self.get_visible_axes()/for:i in range(len(self.world[axis]))/if:isinstance(self._frame, RectangularFrame)/if:np.abs(self.angle[axis][i]) < 45. {lead}
This is just to preserve the current results, but can be
removed next time the reference images are re-generated.

## TickLabels.draw#for:axis in self.get_visible_axes()/for:i in range(len(self.world[axis]))/if:isinstance(self._frame, RectangularFrame)/else/call:self.set_position~1 {lead~1}
This is the more general code for arbitrarily oriented
axes

## TickLabels.draw#for:axis in self.get_visible_axes()/for:i in range(len(self.world[axis]))/if:isinstance(self._frame, RectangularFrame)/else/call:self.set_position~1 {lead~2}
Set initial position and find bounding box

## TickLabels.draw#for:axis in self.get_visible_axes()/for:i in range(len(self.world[axis]))/if:isinstance(self._frame, RectangularFrame)/else/assign:width {lead}
Find width and height, as well as angle at which we
transition which side of the label we use to anchor the
label.

## TickLabels.draw#for:axis in self.get_visible_axes()/for:i in range(len(self.world[axis]))/if:isinstance(self._frame, RectangularFrame)/else/assign:ax {lead}
Project axis angle onto bounding box

## TickLabels.draw#for:axis in self.get_visible_axes()/for:i in range(len(self.world[axis]))/if:isinstance(self._frame, RectangularFrame)/else/if:np.abs(self.angle[axis][i]) < 45. {lead}
Set anchor point for label

## TickLabels.draw#for:axis in self.get_visible_axes()/for:i in range(len(self.world[axis]))/if:isinstance(self._frame, RectangularFrame)/else/assign:dist {lead}
Find normalized vector along axis normal, so as to be
able to nudge the label away by a constant padding factor

## TickLabels.draw#for:axis in self.get_visible_axes()/for:i in range(len(self.world[axis]))/if:not self._exclude_overlapping or bb.count_overlaps(bboxes) == 0 {lead}
TODO: the problem here is that we might get rid of a label
that has a key starting bit such as -0:30 where the -0
might be dropped from all other labels.
