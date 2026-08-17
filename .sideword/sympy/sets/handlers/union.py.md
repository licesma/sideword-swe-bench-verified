---
style: plain
---

## _~8#if:b.is_subset(S.Reals)/assign:b {lead}
treat a subset of reals as a complex region

## _~8#if:b.is_ComplexRegion/if:(not a.polar) and (not b.polar) {lead}
a in rectangular form

## _~8#if:b.is_ComplexRegion/if:(not a.polar) and (not b.polar)/elif:a.polar and b.polar {lead}
a in polar form

## _~13#if:a._is_comparable(b)/assign:end {lead}
Non-overlapping intervals

## _~15#assign:open_left_in_b_and_finite {lead}
If I have open end points and these endpoints are contained in b
But only in case, when endpoints are finite. Because
interval does not contain oo or -oo.

## _~15#if:open_left_in_b_and_finite or open_right_in_b_and_finite/assign:open_left {lead}
Fill in my end points and return

## _~17#if:any(b.contains(x) == True for x in a) {lead}
If `b` set contains one of my elements, remove it from `a`
