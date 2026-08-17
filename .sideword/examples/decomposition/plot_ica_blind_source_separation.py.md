---
style: plain
---

## <module> {doc}

=====================================
Blind source separation using FastICA
=====================================

An example of estimating sources from noisy data.

:ref:`ICA` is used to estimate sources given noisy measurements.
Imagine 3 instruments playing simultaneously and 3 microphones
recording the mixed signals. ICA is used to recover the sources
ie. what is played by each instrument. Importantly, PCA fails
at recovering our `instruments` since the related signals reflect
non-Gaussian processes.



## <module>#call:np.random.seed {lead}
\#############################################################################
Generate sample data

## s1#arg:2 * time {trail}
Signal 1 : sinusoidal signal

## s2#arg:np.sin(3 * time)/arg:3 * time {trail}
Signal 2 : square signal

## s3#arg:2 * np.pi * time {trail}
Signal 3: saw tooth signal

## <module>#assign:S~2 {trail}
Add noise

## <module>#assign:S~3/arg:axis {trail}
Standardize data

## A {lead}
Mix data

## A#arg:[[1, 1, 1], [0.5, 2, 1.0], [1.5, 1.0, 2.0]]/item:[1, 1, 1]/item:1~1 {trail}
Mixing matrix

## X#arg:S {trail}
Generate observations

## ica {lead}
Compute ICA

## S_#arg:X {trail}
Reconstruct signals

## A_ {trail}
Get estimated mixing matrix

## <module>#assert:np.allclose(X, np.dot(S_, A_.T) + ica.mean_) {lead}
We can `prove` that the ICA model applies by reverting the unmixing.

## pca {lead}
For comparison, compute PCA

## H#arg:X {trail}
Reconstruct signals based on orthogonal components

## <module>#call:plt.figure {lead}
\#############################################################################
Plot results
