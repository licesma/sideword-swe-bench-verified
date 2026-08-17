---
style: numpy
---

## <module> {doc}

A layoutgrid is a nrows by ncols set of boxes, meant to be used by
`._constrained_layout`, each box is analogous to a subplotspec element of
a gridspec.

Each box is defined by left[ncols], right[ncols], bottom[nrows] and top[nrows],
and by two editable margins for each side.  The main margin gets its value
set by the size of ticklabels, titles, etc on each axes that is in the figure.
The outer margin is the padding around the axes, and space for any
colorbars.

The "inner" widths and heights of these boxes are then constrained to be the
same (relative the values of `width_ratios[ncols]` and `height_ratios[nrows]`).

The layoutgrid is then constrained to be contained within a parent layoutgrid,
its column(s) and row(s) specified when it is created.


## LayoutGrid {doc}

    Analogous to a gridspec, and contained in another LayoutGrid.
    

## LayoutGrid.__init__#if:not isinstance(parent, LayoutGrid)/assign:self.parent {lead}
parent can be a rect if not a LayoutGrid
allows specifying a rectangle to contain the layout.

## LayoutGrid.artists {lead}
keep track of artist associated w/ this layout.  Can be none

## LayoutGrid.__init__#for:todo in ['left', 'right', 'leftcb', 'rightcb']~1 {lead}
all the boxes in each column share the same left/right margins:

## LayoutGrid.__init__#for:todo in ['left', 'right', 'leftcb', 'rightcb']~1/assign:self.margin_vals[todo] {lead}
track the value so we can change only if a margin is larger
than the current value

## LayoutGrid.widths {lead}
These are redundant, but make life easier if
we define them all.  All that is really
needed is left/right, margin['left'], and margin['right']

## LayoutGrid.__init__#call:self.reset_margins {lead}
set these margins to zero by default. They will be edited as
children are filled.

## LayoutGrid.reset_margins {doc}

        Reset all the margins to zero.  Must do this after changing
        figure size, for instance, because the relative size of the
        axes labels etc changes.
        

## LayoutGrid.add_constraints#call:self.hard_constraints {lead}
define self-consistent constraints

## LayoutGrid.add_constraints#call:self.parent_constraints {lead}
define relationship with parent layoutgrid:

## LayoutGrid.add_constraints#call:self.grid_constraints {lead}
define relative widths of the grid cells to each other
and stack horizontally and vertically.

## LayoutGrid.hard_constraints {doc}

        These are the redundant constraints, plus ones that make the
        rest of the code easier.
        

## LayoutGrid.add_child#assign:self.children[np.ix_(np.atleast_1d(i), np.atleast_1d(j))] {lead}
np.ix_ returns the cross product of i and j indices

## LayoutGrid.parent_constraints#assign:parent {lead}
constraints that are due to the parent...
i.e. the first column's left is equal to the
parent's left, the last column right equal to the
parent's right...

## LayoutGrid.parent_constraints#if:not isinstance(parent, LayoutGrid)/assign:hc {lead}
specify a rectangle in figure coordinates

## LayoutGrid.parent_constraints#if:not isinstance(parent, LayoutGrid)/assign:hc/item:self.tops[0] == parent[1] + parent[3] {lead}
top and bottom reversed order...

## LayoutGrid.parent_constraints#if:not isinstance(parent, LayoutGrid)/else/if:self.parent_inner/assign:left~1 {lead}
the layout grid is contained inside the inner
grid of the parent.

## LayoutGrid.parent_constraints#if:not isinstance(parent, LayoutGrid)/else/assign:hc/item:self.tops[0] == top {lead}
from top to bottom

## LayoutGrid.grid_constraints#param:self {post}
constrain the ratio of the inner part of the grids
to be the same (relative to width_ratios)

## LayoutGrid.grid_constraints#assign:w~1 {lead}
constrain widths:

## LayoutGrid.grid_constraints#for:i in range(1, self.ncols) {lead}
from left to right

## LayoutGrid.grid_constraints#for:i in range(1, self.ncols)/assign:c~2 {lead}
constrain the grid cells to be directly next to each other.

## LayoutGrid.grid_constraints#assign:h~1 {lead}
constrain heights:

## LayoutGrid.grid_constraints#for:i in range(1, self.nrows) {lead}
from top to bottom:

## LayoutGrid.grid_constraints#for:i in range(1, self.nrows)/assign:c~2 {lead}
constrain the grid cells to be directly above each other.

## LayoutGrid.edit_margin {lead}
Margin editing:  The margins are variable and meant to
contain things of a fixed size like axes labels, tick labels, titles
etc

## LayoutGrid.edit_margin {doc}

        Change the size of the margin for one cell.

        Parameters
        ----------
        todo : string (one of 'left', 'right', 'bottom', 'top')
            margin to alter.

        size : float
            Size of the margin.  If it is larger than the existing minimum it
            updates the margin size. Fraction of figure size.

        cell : int
            Cell column or row to edit.
        

## LayoutGrid.edit_margin_min {doc}

        Change the minimum size of the margin for one cell.

        Parameters
        ----------
        todo : string (one of 'left', 'right', 'bottom', 'top')
            margin to alter.

        size : float
            Minimum size of the margin .  If it is larger than the
            existing minimum it updates the margin size. Fraction of
            figure size.

        cell : int
            Cell column or row to edit.
        

## LayoutGrid.edit_margins {doc}

        Change the size of all the margin of all the cells in the layout grid.

        Parameters
        ----------
        todo : string (one of 'left', 'right', 'bottom', 'top')
            margin to alter.

        size : float
            Size to set the margins.  Fraction of figure size.
        

## LayoutGrid.edit_all_margins_min {doc}

        Change the minimum size of all the margin of all
        the cells in the layout grid.

        Parameters
        ----------
        todo : {'left', 'right', 'bottom', 'top'}
            The margin to alter.

        size : float
            Minimum size of the margin.  If it is larger than the
            existing minimum it updates the margin size. Fraction of
            figure size.
        

## LayoutGrid.edit_outer_margin_mins {doc}

        Edit all four margin minimums in one statement.

        Parameters
        ----------
        margin : dict
            size of margins in a dict with keys 'left', 'right', 'bottom',
            'top'

        ss : SubplotSpec
            defines the subplotspec these margins should be applied to
        

## LayoutGrid.edit_outer_margin_mins#call:self.edit_margin_min~5 {lead}
rows are from the top down:

## LayoutGrid.get_margins {doc}
Return the margin at this position

## LayoutGrid.get_outer_bbox {doc}

        Return the outer bounding box of the subplot specs
        given by rows and cols.  rows and cols can be spans.
        

## LayoutGrid.get_inner_bbox {doc}

        Return the inner bounding box of the subplot specs
        given by rows and cols.  rows and cols can be spans.
        

## LayoutGrid.get_bbox_for_cb {doc}

        Return the bounding box that includes the
        decorations but, *not* the colorbar...
        

## LayoutGrid.get_left_margin_bbox {doc}

        Return the left margin bounding box of the subplot specs
        given by rows and cols.  rows and cols can be spans.
        

## LayoutGrid.get_bottom_margin_bbox {doc}

        Return the left margin bounding box of the subplot specs
        given by rows and cols.  rows and cols can be spans.
        

## LayoutGrid.get_right_margin_bbox {doc}

        Return the left margin bounding box of the subplot specs
        given by rows and cols.  rows and cols can be spans.
        

## LayoutGrid.get_top_margin_bbox {doc}

        Return the left margin bounding box of the subplot specs
        given by rows and cols.  rows and cols can be spans.
        

## LayoutGrid.update_variables {doc}

        Update the variables for the solver attached to this layoutgrid.
        

## seq_id {doc}
Generate a short sequential id for layoutbox objects.

## print_children {doc}
Print the children of the layoutbox.

## plot_children {doc}
Simple plotting to show where boxes are.
