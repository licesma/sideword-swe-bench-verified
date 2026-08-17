---
style: plain
---

## is_subset_sets~2#if:fuzzy_bool(a.start < b.start) {lead}
This is correct but can be made more comprehensive...

## is_subset_sets~3#if:fuzzy_not(a_interval.measure.is_zero) {lead}
An Interval can only be a subset of a finite set if it is finite
which can only happen if it has zero measure.

## is_subset_sets~7#try/except:ValueError/return {lead}
symbolic Range of unknown size

## is_subset_sets~7#if:a_size > len(b_finiteset)/else/assign:a_set {lead}
Checking A \ B == EmptySet is more efficient than repeated naive
membership checks on an arbitrary FiniteSet.

## is_subset_sets~7#if:a_size > len(b_finiteset)/else/assign:cnt_candidate {lead}
Symbolic expressions and numbers of unknown type (integer or not) are
all counted as "candidates", i.e. *potentially* matching some a in
a_range.
