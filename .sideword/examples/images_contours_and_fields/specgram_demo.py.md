---
style: plain
---

## <module> {doc}

================
Spectrogram Demo
================

Demo of a spectrogram plot (`~.axes.Axes.specgram`).


## <module>#call:np.random.seed {lead}
Fixing random state for reproducibility

## <module>#assign:s2[t <= 10] {lead}
create a transient "chirp"

## nse {lead}
add some noise into the mix

## x {trail}
the signal

## NFFT {trail}
the length of the windowing segments

## Fs#arg:1.0 / dt {trail}
the sampling frequency

## <module>#call:plt.show {lead}
The `specgram` method returns 4 objects. They are:
- Pxx: the periodogram
- freqs: the frequency vector
- bins: the centers of the time bins
- im: the matplotlib.image.AxesImage instance representing the data in the plot

## <module>#import:matplotlib {lead}
\############################################################################

------------

References
""""""""""

The use of the following functions, methods is shown
in this example:
