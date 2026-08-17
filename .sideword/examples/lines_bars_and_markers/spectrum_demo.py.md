---
style: plain
---

## <module> {doc}

========================
Spectrum Representations
========================

The plots show different spectrum representations of a sine signal with
additive noise. A (frequency) spectrum of a discrete-time signal is calculated
by utilizing the fast Fourier transform (FFT).


## dt {trail}
sampling interval

## Fs {trail}
sampling frequency

## nse {lead}
generate noise:

## s {trail}
the signal

## <module>#call:axes[0, 0].set_title {lead}
plot time signal:

## <module>#call:axes[1, 0].set_title {lead}
plot different spectrum types:

## <module>#call:axes[0, 1].remove/item:0 {trail}
don't display empty ax
