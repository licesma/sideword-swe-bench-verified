---
style: plain
---

## include#if:isinstance(arg, tuple)/try {lead}
callable returning a namespace hint

## include#if:isinstance(arg, tuple)/else/assign:urlconf_module {lead}
No namespace hint - use manually provided namespace

## include#if:isinstance(patterns, (list, tuple)) {lead}
Make sure we can iterate through the patterns (without this, some
testcases will break).

## include#if:isinstance(patterns, (list, tuple))/for:url_pattern in patterns/if:isinstance(url_pattern, LocaleRegexURLResolver) {lead}
Test if the LocaleRegexURLResolver is used within the include;
this should throw an error since this is not allowed!

## url#if:isinstance(view, (list, tuple))/assign:urlconf_module, app_name, namespace {lead}
For include(...) processing.
