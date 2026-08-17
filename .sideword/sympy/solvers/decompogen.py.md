---
style: plain
---

## decompogen#if:isinstance(f, (Function, Pow)) {lead}
===== Simple Functions ===== #

## decompogen#if:isinstance(f, (Min, Max)) {lead}
===== Min/Max Functions ===== #

## decompogen#if:isinstance(f, (Min, Max))/for:i, a in enumerate(args)/if:d0 is None/elif:d[1:] != d0/assign:d {lead}
decomposition is not the same for each arg:
mark as having no decomposition

## decompogen#assign:fp {lead}
===== Convert to Polynomial ===== #

## decompogen#try {lead}
===== Polynomial decompose() ====== #
