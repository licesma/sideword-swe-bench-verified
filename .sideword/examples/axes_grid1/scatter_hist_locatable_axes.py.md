---
style: plain
---

## <module> {doc}

============
Scatter Hist
============



## <module>#call:np.random.seed {lead}
Fixing random state for reproducibility

## x {lead}
the random data

## <module>#call:axScatter.scatter {lead}
the scatter plot:

## divider {lead}
create new axes on the right and on the top of the current axes
The first argument of the new_vertical(new_horizontal) method is
the height (width) of the axes to be created in inches.

## <module>#call:axHistx.xaxis.set_tick_params {lead}
make some labels invisible

## binwidth {lead}
now determine nice limits by hand:

## <module>#call:axHistx.set_yticks {lead}
the xaxis of axHistx and yaxis of axHisty are shared with axScatter,
thus there is no need to manually adjust the xlim and ylim of these
axis.
