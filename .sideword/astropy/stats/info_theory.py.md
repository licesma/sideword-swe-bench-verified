---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

This module contains simple functions for model selection.


## bayesian_info_criterion_lsq {lead}
NOTE: bic_t - bic_g doctest is skipped because it produced slightly
different result in arm64 and big-endian s390x CI jobs.

## akaike_info_criterion#if:n_samples / float(n_params) >= 40.0 {lead}
Correction in case of small number of observations
