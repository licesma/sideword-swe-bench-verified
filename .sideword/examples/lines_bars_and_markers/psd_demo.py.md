---
style: plain
---

## <module> {doc}

========
Psd Demo
========

Plotting Power Spectral Density (PSD) in Matplotlib.

The PSD is a common plot in the field of signal processing. NumPy has
many useful libraries for computing a PSD. Below we demo a few examples
of how this can be accomplished and visualized with Matplotlib.


## <module>#call:np.random.seed {lead}
Fixing random state for reproducibility

## <module>#assign:dt~2 {lead}
\##############################################################################
Compare this with the equivalent Matlab code to accomplish the same thing::

    dt = 0.01;
    t = [0:dt:10];
    nse = randn(size(t));
    r = exp(-t/0.05);
    cnse = conv(nse, r)*dt;
    cnse = cnse(1:length(t));
    s = 0.1*sin(2*pi*t) + cnse;

    subplot(211)
    plot(t, s)
    subplot(212)
    psd(s, 512, 1/dt)

Below we'll show a slightly more complex example that demonstrates
how padding affects the resulting PSD.

## <module>#assign:fig, axs {lead}
Plot the raw time series

## <module>#call:axs['zero padding'].psd~1 {lead}
Plot the PSD with different amounts of zero padding. This uses the entire
time series at once

## <module>#call:axs['block size'].psd~1 {lead}
Plot the PSD with different block sizes, Zero pad to the length of the
original data sequence.

## <module>#call:axs['overlap'].psd~1 {lead}
Plot the PSD with different amounts of overlap between blocks

## <module>#assign:fs~2 {lead}
\##############################################################################
This is a ported version of a MATLAB example from the signal
processing toolbox that showed some difference at one time between
Matplotlib's and MATLAB's scaling of the PSD.

## <module>#call:ax1.set_ylabel~1/arg:'' {trail}
overwrite the y-label added by `psd`

## prng {lead}
\##############################################################################
This is a ported version of a MATLAB example from the signal
processing toolbox that showed some difference at one time between
Matplotlib's and MATLAB's scaling of the PSD.

It uses a complex signal so we can see that complex PSD's work properly.

## prng#arg:19680801 {trail}
to ensure reproducibility

## <module>#call:ax1.set_ylabel~2/arg:'' {trail}
overwrite the y-label added by `psd`
