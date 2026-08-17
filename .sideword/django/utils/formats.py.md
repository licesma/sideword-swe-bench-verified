---
style: plain
---

## _format_cache {lead}
format_cache is a mapping from (format_type, lang) to the format string.
By using the cache, it is possible to avoid running get_format_modules
repeatedly.

## reset_format_cache {doc}
Clear any cached formats.

    This method is provided primarily for testing purposes,
    so that the effects of cached formats can be removed.
    

## iter_format_modules {doc}
Find format modules.

## get_format_modules {doc}
Return a list of the format modules found.

## get_format {doc}

    For a specific format type, return the format for the current
    language (locale). Default to the format in the settings.
    format_type is the name of the format, e.g. 'DATE_FORMAT'.

    If use_l10n is provided and is not None, it forces the value to
    be localized (or not), overriding the value of settings.USE_L10N.
    

## get_format#assign:val {lead}
The requested format_type has not been cached yet. Try to find it in any
of the format_modules for the given lang if l10n is enabled. If it's not
there or if l10n is disabled, fall back to the project settings.

## get_format#if:val is None/elif:format_type in ISO_INPUT_FORMATS/assign:val {lead}
If a list of input formats from one of the format_modules was
retrieved, make sure the ISO_INPUT_FORMATS are in this list.

## date_format {doc}

    Format a datetime.date or datetime.datetime object using a
    localizable format.

    If use_l10n is provided and is not None, that will force the value to
    be localized (or not), overriding the value of settings.USE_L10N.
    

## time_format {doc}

    Format a datetime.time object using a localizable format.

    If use_l10n is provided and is not None, it forces the value to
    be localized (or not), overriding the value of settings.USE_L10N.
    

## number_format {doc}

    Format a numeric value using localization settings.

    If use_l10n is provided and is not None, it forces the value to
    be localized (or not), overriding the value of settings.USE_L10N.
    

## localize {doc}

    Check if value is a localizable type (date, number...) and return it
    formatted as a string using current locale format.

    If use_l10n is provided and is not None, it forces the value to
    be localized (or not), overriding the value of settings.USE_L10N.
    

## localize#if:isinstance(value, str) {trail}
Handle strings first for performance reasons.

## localize#if:isinstance(value, str)/elif:isinstance(value, bool) {trail}
Make sure booleans don't get treated as numbers

## localize_input {doc}

    Check if an input value is a localizable type and return it
    formatted with the appropriate formatting string of the current locale.
    

## localize_input#if:isinstance(value, str) {trail}
Handle strings first for performance reasons.

## localize_input#if:isinstance(value, str)/elif:isinstance(value, bool) {trail}
Don't treat booleans as numbers.

## sanitize_strftime_format {doc}

    Ensure that certain specifiers are correctly padded with leading zeros.

    For years < 1000 specifiers %C, %F, %G, and %Y don't work as expected for
    strftime provided by glibc on Linux as they don't pad the year or century
    with leading zeros. Support for specifying the padding explicitly is
    available, however, which can be used to fix this issue.

    FreeBSD, macOS, and Windows do not support explicitly specifying the
    padding, but return four digit years (with leading zeros) as expected.

    This function checks whether the %Y produces a correctly padded string and,
    if not, makes the following substitutions:

    - %C → %02C
    - %F → %010F
    - %G → %04G
    - %Y → %04Y

    See https://bugs.python.org/issue13305 for more details.
    

## sanitize_separators {doc}

    Sanitize a value according to the current decimal and
    thousand separator setting. Used with form field input.
    

## sanitize_separators#if:isinstance(value, str)/if:settings.USE_THOUSAND_SEPARATOR/if:thousand_sep == '.' and value.count('.') == 1 and len(value.split('.')[-1]) != 3/pass {lead}
Special case where we suspect a dot meant decimal separator (see #22171)
