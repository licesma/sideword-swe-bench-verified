---
style: plain
---

## <module> {doc}

=====================
Time Series Histogram
=====================

This example demonstrates how to efficiently visualize large numbers of time
series in a way that could potentially reveal hidden substructure and patterns
that are not immediately obvious, and display them in a visually appealing way.

In this example, we generate multiple sinusoidal "signal" series that are
buried under a larger number of random walk "noise/background" series. For an
unbiased Gaussian random walk with standard deviation of σ, the RMS deviation
from the origin after n steps is σ*sqrt(n). So in order to keep the sinusoids
visible on the same scale as the random walks, we scale the amplitude by the
random walk RMS. In addition, we also introduce a small random offset ``phi``
to shift the sines left/right, and some additive random noise to shift
individual data points up/down to make the signal a bit more "realistic" (you
wouldn't expect a perfect sine wave to appear in your data).

The first plot shows the typical way of visualizing multiple time series by
overlaying them on top of each other with ``plt.plot`` and a small value of
``alpha``. The second and third plots show how to reinterpret the data as a 2d
histogram, with optional interpolation between data points, by using
``np.histogram2d`` and ``plt.pcolormesh``.


## num_series {lead}
Make some data; a 1D random walk + small fraction of sine waves

## SNR {trail}
Signal to Noise Ratio

## Y {lead}
Generate unbiased Gaussian random walks

## num_signal {lead}
Generate sinusoidal signals

## phi {trail}
small random offset

## <module>#assign:Y[-num_signal:] {lead~1}
random walk RMS scaling factor

## <module>#assign:Y[-num_signal:] {lead~2}
small random noise

## tic {lead}
Plot series using `plot` and a small value of `alpha`. With this view it is
very difficult to observe the sinusoidal behavior because of how many
overlapping series there are. It also takes a bit of time to run because so
many individual artists need to be generated.

## <module>#assign:tic~2 {lead}
Now we will convert the multiple time series into a histogram. Not only will
the hidden signal be more visible, but it is also a much quicker procedure.

## num_fine {lead}
Linearly interpolate between the points in each time series

## cmap {lead}
Plot (x, y) points in 2d histogram with log colorscale
It is pretty evident that there is some kind of structure under the noise
You can tune vmax to make signal more visible

## <module>#assign:pcm~2 {lead}
Same data but on linear color scale

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.axes.Axes.pcolormesh` / `matplotlib.pyplot.pcolormesh`
   - `matplotlib.figure.Figure.colorbar`
