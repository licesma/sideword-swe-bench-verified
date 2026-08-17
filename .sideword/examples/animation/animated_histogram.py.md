---
style: plain
---

## <module> {doc}

==================
Animated histogram
==================

Use histogram's `.BarContainer` to draw a bunch of rectangles for an animated
histogram.


## <module>#call:np.random.seed {lead}
Fixing random state for reproducibility

## HIST_BINS {lead}
Fixing bin edges

## data {lead}
histogram our data with numpy

## prepare_animation {lead}
\##############################################################################
To animate the histogram, we need an ``animate`` function, which generates
a random set of numbers and updates the heights of rectangles. We utilize a
python closure to track an instance of `.BarContainer` whose `.Rectangle`
patches we shall update.

## prepare_animation.animate#assign:data {lead}
simulate new data coming in

## <module>#assign:fig, ax {lead~1}
\##############################################################################
Using :func:`~matplotlib.pyplot.hist` allows us to get an instance of
`.BarContainer`, which is a collection of `.Rectangle` instances. Calling
``prepare_animation`` will define ``animate`` function working with supplied
`.BarContainer`, all this is used to setup `.FuncAnimation`.

## <module>#assign:fig, ax {lead~2}
Output generate via `matplotlib.animation.Animation.to_jshtml`.

## <module>#call:ax.set_ylim/arg:top {trail}
set safe limit to ensure that all data is visible.
