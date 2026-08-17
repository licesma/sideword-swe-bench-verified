---
style: plain
---

## <module> {doc}

=======================
Colorbar Tick Labelling
=======================

Produce custom labelling for a colorbar.

Contributed by Scott Sinclair


## <module>#call:np.random.seed {lead}
Fixing random state for reproducibility

## <module>#assign:fig, ax~1 {lead}
\##############################################################################
Make plot with vertical (default) colorbar

## cbar {lead}
Add colorbar, make sure to specify tick locations to match desired ticklabels

## <module>#call:cbar.ax.set_yticklabels/arg:['< -1', '0', '> 1']/item:'< -1' {trail}
vertically oriented colorbar

## <module>#assign:fig, ax~2 {lead}
\##############################################################################
Make plot with horizontal colorbar

## <module>#call:cbar.ax.set_xticklabels/arg:['Low', 'Medium', 'High']/item:'Low' {trail}
horizontal colorbar
