---
style: plain
---

## <module> {doc}
Functions for use in URLsconfs.

## include#if:isinstance(arg, tuple)/try {lead}
Callable returning a namespace hint.

## include#if:isinstance(arg, tuple)/else/assign:urlconf_module {lead}
No namespace hint - use manually provided namespace.

## include#if:isinstance(patterns, (list, tuple)) {lead}
Make sure the patterns can be iterated through (without this, some
testcases will break).

## _path#if:isinstance(view, (list, tuple))/assign:pattern {lead}
For include(...) processing.
