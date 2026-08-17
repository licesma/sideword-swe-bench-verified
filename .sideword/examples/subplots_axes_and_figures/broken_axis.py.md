---
style: plain
---

## <module> {doc}

===========
Broken Axis
===========

Broken axis example, where the y-axis will have a portion cut out.


## pts {lead}
30 points between [0, 0.2) originally made using np.random.rand(30)*.2

## <module>#assign:pts[[3, 14]] {lead}
Now let's make two outlier points which are far away from everything.

## <module>#assign:f, (ax, ax2) {lead}
If we were to simply plot pts, we'd lose most of the interesting
details due to the outliers. So let's 'break' or 'cut-out' the y-axis
into two portions - use the top (ax) for the outliers, and the bottom
(ax2) for the details of the majority of our data

## <module>#call:ax.plot~1 {lead}
plot the same data on both axes

## <module>#call:ax.set_ylim {lead}
zoom-in / limit the view to different portions of the data

## <module>#call:ax.set_ylim/arg:.78 {trail}
outliers only

## <module>#call:ax2.set_ylim/arg:0 {trail}
most of the data

## <module>#call:ax.spines['bottom'].set_visible {lead}
hide the spines between ax and ax2

## <module>#call:ax.tick_params/arg:labeltop {trail}
don't put tick labels at the top

## d {lead}
This looks pretty good, and was fairly painless, but you can get that
cut-out diagonal lines look with just a bit more work. The important
thing to know here is that in axes coordinates, which are always
between 0-1, spine endpoints are at these locations (0,0), (0,1),
(1,0), and (1,1).  Thus, we just need to put the diagonals in the
appropriate corners of each of our axes, and so long as we use the
right transform and disable clipping.

## d {trail}
how big to make the diagonal lines in axes coordinates

## kwargs {lead}
arguments to pass to plot, just so we don't keep repeating them

## <module>#call:ax.plot~2/arg:(-d, +d)~1/item:-d {trail}
top-left diagonal

## <module>#call:ax.plot~3/arg:(1 - d, 1 + d)/item:1 - d {trail}
top-right diagonal

## <module>#call:kwargs.update/arg:transform {trail}
switch to the bottom axes

## <module>#call:ax2.plot~2/arg:(-d, +d)/item:-d {trail}
bottom-left diagonal

## <module>#call:ax2.plot~3/arg:(1 - d, 1 + d)~1/item:1 - d {trail}
bottom-right diagonal

## <module>#call:plt.show {lead}
What's cool about this is that now if we vary the distance between
ax and ax2 via f.subplots_adjust(hspace=...) or plt.subplot_tool(),
the diagonal lines will move accordingly, and stay right at the tips
of the spines they are 'breaking'
