---
style: plain
---

## <module> {doc}

====================
EventCollection Demo
====================

Plot two curves, then use `.EventCollection`\s to mark the locations of the x
and y data points on the respective axes for each curve.


## <module>#call:np.random.seed {lead}
Fixing random state for reproducibility

## xdata {lead}
create random data

## xdata1 {lead}
split the data into two parts

## <module>#call:xdata1.sort {lead}
sort the data so it makes clean curves

## ydata1 {lead}
create some y data points

## fig {lead}
plot the data

## xevents1 {lead}
create the events marking the x data points

## yevents1 {lead}
create the events marking the y data points

## <module>#call:ax.add_collection~1 {lead}
add the events to the axis

## <module>#call:ax.set_xlim {lead}
set the limits

## <module>#call:plt.show {lead}
display the plot
