---
style: plain
---

## <module> {doc}
Translation helper functions.

## _translations {lead}
Translations are cached in a dictionary for every language.
The active translations are stored by threadid to make them thread local.

## _default {lead}
The default translation is based on the settings file.

## CONTEXT_SEPARATOR {lead}
magic gettext number to separate context from message

## accept_language_re {lead}
Format of Accept-Language header values. From RFC 2616, section 14.4 and 3.9
and RFC 3066, section 2.1

## reset_cache {doc}

    Reset global state when LANGUAGES setting has been changed, as some
    languages should no longer be accepted.
    

## to_locale {doc}

    Turns a language name (en-us) into a locale name (en_US). If 'to_lower' is
    True, the last component is lower-cased (en_us).
    

## to_locale#if:p >= 0/if:to_lower/else/if:len(language[p + 1:]) > 2 {lead}
Get correct locale for sr-latn

## to_language {doc}
Turns a locale name (en_US) into a language name (en-us).

## DjangoTranslation {doc}

    This class sets up the GNUTranslations context with regard to output
    charset.

    This translation object will be constructed out of multiple GNUTranslations
    objects by merging their catalogs. It will construct an object for the
    requested language and add a fallback to the default language, if it's
    different from the requested language.
    

## DjangoTranslation.__init__ {doc}
Create a GNUTranslations() using many locale directories

## DjangoTranslation.__init__#call:self.set_output_charset/arg:'utf-8' {trail}
For Python 2 gettext() (#25720)

## DjangoTranslation.plural {lead}
If a language doesn't have a catalog, use the Germanic default for
pluralization: anything except one is pluralized.

## DjangoTranslation.__init__#if:self.domain == 'django'/if:localedirs is not None/call:warnings.warn {lead}
A module-level cache is used for caching 'django' translations

## DjangoTranslation.__init__#if:self.__language == settings.LANGUAGE_CODE and self.domain == 'django' and self._catalog is None/raise:IOError {lead}
default lang should have at least one translation file available.

## DjangoTranslation.__init__#if:self._catalog is None/assign:self._catalog {lead}
No catalogs found for this language, set an empty catalog.

## DjangoTranslation._new_gnu_trans {doc}

        Returns a mergeable gettext.GNUTranslations instance.

        A convenience wrapper. By default gettext uses 'fallback=False'.
        Using param `use_null_fallback` to avoid confusion with any other
        references to 'fallback'.
        

## DjangoTranslation._init_translation_catalog {doc}
Creates a base catalog using global django translations.

## DjangoTranslation._add_installed_apps_translations {doc}
Merges translations from each installed app.

## DjangoTranslation._add_local_translations {doc}
Merges translations defined in LOCALE_PATHS.

## DjangoTranslation._add_fallback {doc}
Sets the GNUTranslations() fallback with the default language.

## DjangoTranslation._add_fallback#if:self.__language == settings.LANGUAGE_CODE or self.__language.startswith('en') {lead}
Don't set a fallback for the default language or any English variant
(as it's empty, so it'll ALWAYS fall back to the default language)

## DjangoTranslation._add_fallback#if:self.domain == 'django'/assign:default_translation {lead}
Get from cache

## DjangoTranslation.merge {doc}
Merge another translation into this catalog.

## DjangoTranslation.merge#if:not getattr(other, '_catalog', None)/return {trail}
NullTranslations() has no _catalog

## DjangoTranslation.merge#if:self._catalog is None/assign:self.plural {lead}
Take plural and _info from first catalog found (generally Django's).

## DjangoTranslation.language {doc}
Returns the translation language.

## DjangoTranslation.to_language {doc}
Returns the translation language name.

## translation {doc}

    Returns a translation object in the default 'django' domain.
    

## activate {doc}

    Fetches the translation object for a given language and installs it as the
    current translation object for the current thread.
    

## deactivate {doc}

    Deinstalls the currently active translation object so that further _ calls
    will resolve against the default translation object, again.
    

## deactivate_all {doc}

    Makes the active translation object a NullTranslations() instance. This is
    useful when we want delayed translations to appear as the original string
    for some reason.
    

## get_language {doc}
Returns the currently selected language.

## get_language#return {lead}
If we don't have a real translation object, assume it's the default language.

## get_language_bidi {doc}

    Returns selected language's BiDi layout.

    * False = left-to-right layout
    * True = right-to-left layout
    

## catalog {doc}

    Returns the current active catalog for further processing.
    This can be used if you need to modify the catalog or want to access the
    whole message catalog instead of just translating one string.
    

## do_translate {doc}

    Translates 'message' using the given 'translation_function' name -- which
    will be either gettext or ugettext. It uses the current thread to find the
    translation object to use. If no current translation is activated, the
    message will be run through the default translation object.
    

## do_translate#assign:eol_message {lead}
str() is allowing a bytestring message to remain bytestring on Python 2

## do_translate#if:len(eol_message) == 0/assign:result {lead}
Returns an empty value of the corresponding type if an empty message
is given, instead of metadata, which is the default gettext behavior.

## gettext {doc}

    Returns a string of the translation of the message.

    Returns a string on Python 3 and an UTF-8-encoded bytestring on Python 2.
    

## pgettext#if:CONTEXT_SEPARATOR in result/assign:result {lead}
Translation not found
force unicode, because lazy version expects unicode

## gettext_noop {doc}

    Marks strings for translation but doesn't translate them now. This can be
    used to store strings in global variables that should stay in the base
    language (because they might be used externally) and will be translated
    later.
    

## ngettext {doc}

    Returns a string of the translation of either the singular or plural,
    based on the number.

    Returns a string on Python 3 and an UTF-8-encoded bytestring on Python 2.
    

## ungettext {doc}

        Returns a unicode strings of the translation of either the singular or
        plural, based on the number.
        

## npgettext#if:CONTEXT_SEPARATOR in result/assign:result {lead}
Translation not found

## all_locale_paths {doc}

    Returns a list of paths to user-provides languages files.
    

## check_for_language {doc}

    Checks whether there is a global language file for the given language
    code. This is used to decide whether a user-provided language is
    available.

    lru_cache should have a maxsize to prevent from memory exhaustion attacks,
    as the provided language codes are taken from the HTTP request. See also
    <https://www.djangoproject.com/weblog/2007/oct/26/security-fix/>.
    

## check_for_language#if:lang_code is None or not language_code_re.search(lang_code) {lead}
First, a quick check to make sure lang_code is well-formed (#21458)

## get_languages {doc}

    Cache of settings.LANGUAGES in an OrderedDict for easy lookups by key.
    

## get_supported_language_variant {doc}

    Returns the language-code that's listed in supported languages, possibly
    selecting a more generic variant. Raises LookupError if nothing found.

    If `strict` is False (the default), the function will look for an alternative
    country-specific variant when the currently checked is not found.

    lru_cache should have a maxsize to prevent from memory exhaustion attacks,
    as the provided language codes are taken from the HTTP request. See also
    <https://www.djangoproject.com/weblog/2007/oct/26/security-fix/>.
    

## get_supported_language_variant#if:lang_code/assign:possible_lang_codes {lead}
If 'fr-ca' is not supported, try special fallback or language-only 'fr'.

## get_supported_language_variant#if:lang_code/if:not strict/for:supported_code in supported_lang_codes {lead}
if fr-fr is not supported, try fr-ca.

## get_language_from_path {doc}

    Returns the language-code if there is a valid language-code
    found in the `path`.

    If `strict` is False (the default), the function will look for an alternative
    country-specific variant when the currently checked is not found.
    

## get_language_from_request {doc}

    Analyzes the request to find what language the user wants the system to
    show. Only languages listed in settings.LANGUAGES are taken into account.
    If the user requests a sublanguage where we have a main language, we send
    out the main language.

    If check_path is True, the URL path prefix will be checked for a language
    code, otherwise this is skipped for backwards compatibility.
    

## parse_accept_lang_header {doc}

    Parses the lang_string, which is the body of an HTTP Accept-Language
    header, and returns a list of (lang, q-value), ordered by 'q' values.

    Any format errors in lang_string results in an empty list being returned.
    
