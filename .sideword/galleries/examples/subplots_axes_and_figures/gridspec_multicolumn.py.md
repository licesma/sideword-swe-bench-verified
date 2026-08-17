---
style: plain
---

## <module> {doc}

=======================================================
Using Gridspec to make multi-column/row subplot layouts
=======================================================

`.GridSpec` is a flexible way to layout
subplot grids.  Here is an example with a 3x3 grid, and
axes spanning all three columns, two columns, and two rows.



## ax2 {lead}
identical to ax1 = plt.subplot(gs.new_subplotspec((0, 0), colspan=3))
