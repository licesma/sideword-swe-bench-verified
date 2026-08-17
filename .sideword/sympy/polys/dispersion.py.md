---
style: plain
---

## dispersionset#assign:same {lead}
Check for valid input

## dispersionset#if:not p.gen == q.gen {lead}
The generator

## dispersionset#if:p.degree() < 1 or q.degree() < 1 {lead}
We define the dispersion of constant polynomials to be zero

## dispersionset#assign:fp {lead}
Factor p and q over the rationals

## dispersionset#assign:J {lead}
Iterate over all pairs of factors

## dispersionset#for:s, unused in fp[1]/for:t, unused in fq[1]/assign:anm1 {lead}
Note that the roles of `s` and `t` below are switched
w.r.t. the original paper. This is for consistency
with the description in the book of W. Koepf.

## dispersion#if:not J/assign:j {lead}
Definition for maximum of empty set
