---
style: plain
---

## <module> {doc}

=========================================================
Vector Quantization Example
=========================================================

Face, a 1024 x 768 size image of a raccoon face,
is used here to illustrate how `k`-means is
used for vector quantization.



## <module>#import:numpy {lead}
Code source: Gaël Varoquaux
Modified for documentation by Jaques Grobler
License: BSD 3 clause

## <module>#try {trail}
SciPy >= 0.16 have face in misc

## X#arg:(-1, 1)/item:-1 {trail}
We need an (n_sample, n_feature) array

## face_compressed {lead}
create an array from labels and values

## <module>#call:plt.figure~1 {lead}
original face

## <module>#call:plt.figure~2 {lead}
compressed face

## regular_values {lead}
equal bins face

## <module>#assign:regular_values~2 {trail}
mean

## <module>#call:plt.figure~4 {lead}
histogram
