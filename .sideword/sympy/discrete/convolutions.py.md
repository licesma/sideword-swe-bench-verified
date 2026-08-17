---
style: plain
---

## <module> {doc}

Convolution (using **FFT**, **NTT**, **FWHT**), Subset Convolution,
Covering Product, Intersecting Product


## convolution_fft {lead}
----------------------------------------------------------------------------#
                                                                           #
                      Convolution for Complex domain                       #
                                                                           #
----------------------------------------------------------------------------#

## convolution_fft#assign:n {trail}
convolution size

## convolution_fft#if:n > 0 and n&(n - 1) {trail}
not a power of 2

## convolution_fft#assign:a~1 {lead}
padding with zeros

## convolution_ntt {lead}
----------------------------------------------------------------------------#
                                                                           #
                          Convolution for GF(p)                            #
                                                                           #
----------------------------------------------------------------------------#

## convolution_ntt#assign:n {trail}
convolution size

## convolution_ntt#if:n > 0 and n&(n - 1) {trail}
not a power of 2

## convolution_ntt#assign:a~1 {lead}
padding with zeros

## convolution_fwht {lead}
----------------------------------------------------------------------------#
                                                                           #
                        Convolution for 2**n-group                         #
                                                                           #
----------------------------------------------------------------------------#

## convolution_fwht#if:n&(n - 1) {trail}
not a power of 2

## convolution_fwht#assign:a~1 {lead}
padding with zeros

## convolution_subset {lead}
----------------------------------------------------------------------------#
                                                                           #
                           Subset Convolution                              #
                                                                           #
----------------------------------------------------------------------------#

## convolution_subset#if:n&(n - 1) {trail}
not a power of 2

## convolution_subset#assign:a~2 {lead}
padding with zeros

## covering_product {lead}
----------------------------------------------------------------------------#
                                                                           #
                             Covering Product                              #
                                                                           #
----------------------------------------------------------------------------#

## covering_product#if:n&(n - 1) {trail}
not a power of 2

## covering_product#assign:a~1 {lead}
padding with zeros

## intersecting_product {lead}
----------------------------------------------------------------------------#
                                                                           #
                           Intersecting Product                            #
                                                                           #
----------------------------------------------------------------------------#

## intersecting_product#if:n&(n - 1) {trail}
not a power of 2

## intersecting_product#assign:a~1 {lead}
padding with zeros
