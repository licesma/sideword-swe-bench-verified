---
style: plain
---

## <module> {doc}

============
MRI with EEG
============

Displays a set of subplots with an MRI image, its intensity
histogram and some EEG traces.


## <module>#with:cbook.get_sample_data('s1045.ima.gz') {lead}
Load the MRI data (256x256 16-bit integers)

## ax0 {lead}
Plot the MRI image

## ax1 {lead}
Plot the histogram of MRI intensity

## <module>#assign:im~2/arg:im {trail}
Ignore the background

## <module>#assign:im~3 {trail}
Normalize

## <module>#assign:n_samples, n_rows {lead}
Load the EEG data

## ticklocs {lead}
Plot the EEG

## dr {trail}
Crowd them a bit.

## <module>#call:ax2.set_yticks {lead}
Set the yticks to use axes coordinates on the y-axis
