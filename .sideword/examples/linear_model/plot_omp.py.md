---
style: plain
---

## <module> {doc}

===========================
Orthogonal Matching Pursuit
===========================

Using orthogonal matching pursuit for recovering a sparse signal from a noisy
measurement encoded with a dictionary


## <module>#assign:y, X, w {lead~1}
generate the data
\##################

## <module>#assign:y, X, w {lead~2}
y = Xw
|x|_0 = n_nonzero_coefs

## y_noisy {lead}
distort the clean signal
\#########################

## <module>#call:plt.figure {lead}
plot the sparse signal
\#######################

## omp {lead}
plot the noise-free reconstruction
\###################################

## <module>#call:omp.fit~2 {lead}
plot the noisy reconstruction
\##############################

## omp_cv {lead}
plot the noisy reconstruction with number of non-zeros set by CV
\#################################################################
