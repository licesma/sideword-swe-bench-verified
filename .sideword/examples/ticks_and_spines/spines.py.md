---
style: plain
---

## <module> {doc}

======
Spines
======

This demo compares:
    - normal axes, with spines on all four sides;
    - an axes with spines only on the left and bottom;
    - an axes using custom bounds to limit the extent of the spine.


## <module>#call:ax1.spines['right'].set_visible {lead}
Hide the right and top spines

## <module>#call:ax1.yaxis.set_ticks_position {lead}
Only show ticks on the left and bottom spines

## <module>#call:ax2.spines['left'].set_bounds {lead}
Only draw spine between the y-ticks

## <module>#call:ax2.spines['right'].set_visible {lead}
Hide the right and top spines

## <module>#call:ax2.yaxis.set_ticks_position {lead}
Only show ticks on the left and bottom spines

## <module>#call:plt.subplots_adjust {lead}
Tweak spacing between subplots to prevent labels from overlapping
