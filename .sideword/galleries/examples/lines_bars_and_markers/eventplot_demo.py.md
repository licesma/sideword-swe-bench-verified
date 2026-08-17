---
style: plain
---

## <module> {doc}

==============
Eventplot demo
==============

An `~.axes.Axes.eventplot` showing sequences of events with various line
properties. The plot is shown in both horizontal and vertical orientations.


## <module>#call:np.random.seed {lead}
Fixing random state for reproducibility

## data1 {lead}
create random data

## colors1 {lead}
set different colors for each set of positions

## lineoffsets1 {lead}
set different line properties for each set of positions
note that some overlap

## <module>#call:axs[0, 0].eventplot {lead}
create a horizontal plot

## <module>#call:axs[1, 0].eventplot {lead}
create a vertical plot

## data2 {lead}
create another set of random data.
the gamma distribution is only used for aesthetic purposes

## colors2 {lead}
use individual values for the parameters this time
these values will be used for all data sets (except lineoffsets2, which
sets the increment between each data set in this usage)

## <module>#call:axs[0, 1].eventplot {lead}
create a horizontal plot

## <module>#call:axs[1, 1].eventplot {lead}
create a vertical plot
