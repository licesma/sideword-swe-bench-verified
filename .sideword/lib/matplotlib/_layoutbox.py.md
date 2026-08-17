---
style: plain
---

## <module> {doc}


Conventions:

"constrain_x" means to constrain the variable with either
another kiwisolver variable, or a float.  i.e. `constrain_width(0.2)`
will set a constraint that the width has to be 0.2 and this constraint is
permanent - i.e. it will not be removed if it becomes obsolete.

"edit_x" means to set x to a value (just a float), and that this value can
change.  So `edit_width(0.2)` will set width to be 0.2, but `edit_width(0.3)`
will allow it to change to 0.3 later.  Note that these values are still just
"suggestions" in `kiwisolver` parlance, and could be over-ridden by
other constrains.



## get_renderer {lead}
renderers can be complicated

## get_renderer#if:fig._cachedRenderer/else/if:canvas and hasattr(canvas, "get_renderer")/else/call:_log.info {lead}
not sure if this can happen
seems to with PDF...

## LayoutBox {doc}

    Basic rectangle representation using kiwi solver variables
    

## LayoutBox.__init__#if:parent is None/else/call:parent.add_child {lead}
parent wants to know about this child!

## LayoutBox.artist {lead}
keep track of artist associated w/ this layout.  Can be none

## LayoutBox.pos {lead}
keep track if this box is supposed to be a pos that is constrained
by the parent.

## LayoutBox.subplot {lead}
keep track of whether we need to match this subplot up with others.

## LayoutBox.top {lead}
we need the str below for Py 2 which complains the string is unicode

## LayoutBox.left_margin {lead}
margins are only used for axes-position layout boxes.  maybe should
be a separate subclass:

## LayoutBox.left_margin_min {lead}
mins

## LayoutBox.constrain_margins {doc}

        Only do this for pos.  This sets a variable distance
        margin between the position of the axes and the outer edge of
        the axes.

        Margins are variable because they change with the figure size.

        Margin minimums are set to make room for axes decorations.  However,
        the margins can be larger if we are mathicng the position size to
        other axes.
        

## LayoutBox.constrain_margins#if:not sol.hasEditVariable(self.left_margin_min) {lead}
left

## LayoutBox.constrain_margins#if:not sol.hasEditVariable(self.right_margin_min) {lead}
right

## LayoutBox.constrain_margins#if:not sol.hasEditVariable(self.bottom_margin_min) {lead}
bottom

## LayoutBox.constrain_margins#if:not sol.hasEditVariable(self.top_margin_min) {lead}
top

## LayoutBox.add_constraints#for:i in [self.min_width, self.min_height] {lead}
never let width and height go negative.

## LayoutBox.add_constraints#call:self.hard_constraints {lead}
define relation ships between things thing width and right and left

## LayoutBox.add_constraints#if:self.parent {lead}
self.soft_constraints()

## LayoutBox.add_constraints#if:self.parent {post}
sol.updateVariables()

## LayoutBox.set_parent {doc}
 replace the parent of this with the new parent
        

## LayoutBox.constrain_geometry#for:c in hc {post}
self.solver.updateVariables()

## LayoutBox.constrain_same {doc}

        Make the layoutbox have same position as other layoutbox
        

## LayoutBox.update_variables {doc}

        Update *all* the variables that are part of the solver this LayoutBox
        is created with
        

## LayoutBox.edit_height {doc}

        Set the height of the layout box.

        This is done as an editable variable so that the value can change
        due to resizing.
        

## LayoutBox.constrain_height {doc}

        Constrain the height of the layout box.  height is
        either a float or a layoutbox.height.
        

## LayoutBox.constrain_width {doc}

        Constrain the width of the layout box.  `width` is
        either a float or a layoutbox.width.
        

## LayoutBox._is_subplotspec_layoutbox {doc}

        Helper to check if this layoutbox is the layoutbox of a
        subplotspec
        

## LayoutBox._is_gridspec_layoutbox {doc}

        Helper to check if this layoutbox is the layoutbox of a
        gridspec
        

## LayoutBox.find_child_subplots {doc}

        Find children of this layout box that are subplots.  We want to line
        poss up, and this is an easy way to find them all.
        

## LayoutBox.layout_from_subplotspec {doc}
  Make a layout box from a subplotspec. The layout box is
        constrained to be a fraction of the width/height of the parent,
        and be a fraction of the parent width/height from the left/bottom
        of the parent.  Therefore the parent can move around and the
        layout for the subplot spec should move with it.

        The parent is *usually* the gridspec that made the subplotspec.??
        

## LayoutBox.layout_from_subplotspec#assign:left {lead~1}
OK, now, we want to set the position of this subplotspec
based on its subplotspec parameters.  The new gridspec will inherit.

## LayoutBox.layout_from_subplotspec#assign:left {lead~2}
from gridspec.  prob should be new method in gridspec

## LayoutBox.layout_from_subplotspec#assign:cellH {lead}
calculate accumulated heights of columns

## LayoutBox.layout_from_subplotspec#assign:cellW {lead}
calculate accumulated widths of rows

## LayoutBox.layout_from_subplotspec#if:subspec.num2 is not None {post}
These are numbers relative to 0,0,1,1.  Need to constrain
relative to parent.

## hstack {lead}
Utility functions that act on layoutboxes...

## hstack {doc}

    Stack LayoutBox instances from left to right.
    `padding` is in figure-relative units.
    

## hpack {doc}

    Stack LayoutBox instances from left to right.
    

## vstack {doc}

    Stack LayoutBox instances from top to bottom
    

## vpack {doc}

    Stack LayoutBox instances from top to bottom
    

## match_heights {doc}

    Stack LayoutBox instances from top to bottom
    

## match_widths {doc}

    Stack LayoutBox instances from top to bottom
    

## seq_id {doc}

    Generate a short sequential id for layoutbox objects...
    

## print_children {doc}

    Print the children of the layoutbox
    

## nonetree {doc}

    Make all elements in this tree none...  This signals not to do any more
    layout.
    

## nonetree#if:lb is not None/if:lb.parent is None/call:lb.solver.reset {lead}
Clear the solver.  Hopefully this garbage collects.

## print_tree {doc}

    Print the tree of layoutboxes
    

## plot_children {doc}

    Simple plotting to show where boxes are
    

## plot_children#for:child in box.children/call:ax.add_patch/arg:patches.Rectangle( (child.left.value(), child.bottom.value()), child.width.value(), child.height.value(), fc='none', alpha=0.8, ec=colors[level] )/arg:(child.left.value(), child.bottom.value())/item:child.left.value() {trail}
(x,y)

## plot_children#for:child in box.children/call:ax.add_patch/arg:patches.Rectangle( (child.left.value(), child.bottom.value()), child.width.value(), child.height.value(), fc='none', alpha=0.8, ec=colors[level] )/arg:child.width.value() {trail}
width

## plot_children#for:child in box.children/call:ax.add_patch/arg:patches.Rectangle( (child.left.value(), child.bottom.value()), child.width.value(), child.height.value(), fc='none', alpha=0.8, ec=colors[level] )/arg:child.height.value() {trail}
height
