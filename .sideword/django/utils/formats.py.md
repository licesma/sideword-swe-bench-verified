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

    Does the heavy lifting of finding format modules.
    

## get_format_modules {doc}

    Returns a list of the format modules found
    

## get_format {doc}

    For a specific format type, returns the format for the current
    language (locale), defaults to the format in the settings.
    format_type is the name of the format, e.g. 'DATE_FORMAT'

    If use_l10n is provided and is not None, that will force the value to
    be localized (or not), overriding the value of settings.USE_L10N.
    

## get_format#return {lead}
Return the general setting by default

## date_format {doc}

    Formats a datetime.date or datetime.datetime object using a
    localizable format

    If use_l10n is provided and is not None, that will force the value to
    be localized (or not), overriding the value of settings.USE_L10N.
    

## time_format {doc}

    Formats a datetime.time object using a localizable format

    If use_l10n is provided and is not None, that will force the value to
    be localized (or not), overriding the value of settings.USE_L10N.
    

## number_format {doc}

    Formats a numeric value using localization settings

    If use_l10n is provided and is not None, that will force the value to
    be localized (or not), overriding the value of settings.USE_L10N.
    

## localize {doc}

    Checks if value is a localizable type (date, number...) and returns it
    formatted as a string using current locale format.

    If use_l10n is provided and is not None, that will force the value to
    be localized (or not), overriding the value of settings.USE_L10N.
    

## localize#if:isinstance(value, six.string_types) {trail}
Handle strings first for performance reasons.

## localize#if:isinstance(value, six.string_types)/elif:isinstance(value, bool) {trail}
Make sure booleans don't get treated as numbers

## localize_input {doc}

    Checks if an input value is a localizable type and returns it
    formatted with the appropriate formatting string of the current locale.
    

## localize_input#if:isinstance(value, six.string_types) {trail}
Handle strings first for performance reasons.

## localize_input#if:isinstance(value, six.string_types)/elif:isinstance(value, bool) {trail}
Don't treat booleans as numbers.

## sanitize_separators {doc}

    Sanitizes a value according to the current decimal and
    thousand separator setting. Used with form field input.
    

## sanitize_separators#if:settings.USE_L10N and isinstance(value, six.string_types)/if:settings.USE_THOUSAND_SEPARATOR/if:thousand_sep == '.' and value.count('.') == 1 and len(value.split('.')[-1]) != 3/pass {lead}
Special case where we suspect a dot meant decimal separator (see #22171)
