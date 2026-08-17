---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

This module includes helper functions for array operations.


## _process_block_inputs#if:np.any(block_size_int != block_size) {trail}
e.g., 2.0 is OK, 2.1 is not

## reshape_as_blocks#assign:nblocks_idx/arg:range(0, len(new_shape), 2)/arg:len(new_shape)/arg:new_shape {trail}
even indices

## reshape_as_blocks#assign:block_idx/arg:range(1, len(new_shape), 2)/arg:len(new_shape)/arg:new_shape {trail}
odd indices

## block_reduce#assign:size_init {trail}
evenly-divisible size

## block_reduce#for:axis in range(data.ndim) {lead}
trim data if necessary

## block_replicate#if:conserve_sum/assign:data {lead}
in-place division can fail due to dtype casting rule
