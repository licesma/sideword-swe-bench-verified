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
    

## TranslationCatalog {doc}

    Simulate a dict for DjangoTranslation._catalog so as multiple catalogs
    with different plural equations are kept separate.
    

## TranslationCatalog.update#for:cat, plural in zip(self._catalogs, self._plurals) {lead}
Merge if plural function is the same, else prepend.

## DjangoTranslation {doc}

    Set up the GNUTranslations context with regard to output charset.

    This translation object will be constructed out of multiple GNUTranslations
    objects by merging their catalogs. It will construct an object for the
    requested language and add a fallback to the default language, if it's
    different from the requested language.
    

## DjangoTranslation.__init__ {doc}
Create a GNUTranslations() using many locale directories

## DjangoTranslation.plural {lead}
If a language doesn't have a catalog, use the Germanic default for
pluralization: anything except one is pluralized.

## DjangoTranslation.__init__#if:self.domain == 'django'/if:localedirs is not None/call:warnings.warn {lead}
A module-level cache is used for caching 'django' translations

## DjangoTranslation.__init__#if:self.__language == settings.LANGUAGE_CODE and self.domain == 'django' and self._catalog is None/raise:OSError {lead}
default lang should have at least one translation file available.

## DjangoTranslation.__init__#if:self._catalog is None/assign:self._catalog {lead}
No catalogs found for this language, set an empty catalog.

## DjangoTranslation._new_gnu_trans {doc}

        Return a mergeable gettext.GNUTranslations instance.

        A convenience wrapper. By default gettext uses 'fallback=False'.
        Using param `use_null_fallback` to avoid confusion with any other
        references to 'fallback'.
        

## DjangoTranslation._init_translation_catalog {doc}
Create a base catalog using global django translations.

## DjangoTranslation._add_installed_apps_translations {doc}
Merge translations from each installed app.

## DjangoTranslation._add_local_translations {doc}
Merge translations defined in LOCALE_PATHS.

## DjangoTranslation._add_fallback {doc}
Set the GNUTranslations() fallback with the default language.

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
Return the translation language.

## DjangoTranslation.to_language {doc}
Return the translation language name.

## translation {doc}

    Return a translation object in the default 'django' domain.
    

## activate {doc}

    Fetch the translation object for a given language and install it as the
    current translation object for the current thread.
    

## deactivate {doc}

    Uninstall the active translation object so that further _() calls resolve
    to the default translation object.
    

## deactivate_all {doc}

    Make the active translation object a NullTranslations() instance. This is
    useful when we want delayed translations to appear as the original string
    for some reason.
    

## get_language {doc}
Return the currently selected language.

## get_language#return {lead}
If we don't have a real translation object, assume it's the default language.

## get_language_bidi {doc}

    Return selected language's BiDi layout.

    * False = left-to-right layout
    * True = right-to-left layout
    

## catalog {doc}

    Return the current active catalog for further processing.
    This can be used if you need to modify the catalog or want to access the
    whole message catalog instead of just translating one string.
    

## gettext {doc}

    Translate the 'message' string. It uses the current thread to find the
    translation object to use. If no current translation is activated, the
    message will be run through the default translation object.
    

## gettext#if:eol_message/else/assign:result {lead}
Return an empty value of the corresponding type if an empty message
is given, instead of metadata, which is the default gettext behavior.

## pgettext#if:CONTEXT_SEPARATOR in result/assign:result {lead}
Translation not found

## gettext_noop {doc}

    Mark strings for translation but don't translate them now. This can be
    used to store strings in global variables that should stay in the base
    language (because they might be used externally) and will be translated
    later.
    

## ngettext {doc}

    Return a string of the translation of either the singular or plural,
    based on the number.
    

## npgettext#if:CONTEXT_SEPARATOR in result/assign:result {lead}
Translation not found

## all_locale_paths {doc}

    Return a list of paths to user-provides languages files.
    

## check_for_language {doc}

    Check whether there is a global language file for the given language
    code. This is used to decide whether a user-provided language is
    available.

    lru_cache should have a maxsize to prevent from memory exhaustion attacks,
    as the provided language codes are taken from the HTTP request. See also
    <https://www.djangoproject.com/weblog/2007/oct/26/security-fix/>.
    

## check_for_language#if:lang_code is None or not language_code_re.search(lang_code) {lead}
First, a quick check to make sure lang_code is well-formed (#21458)

## get_languages {doc}

    Cache of settings.LANGUAGES in a dictionary for easy lookups by key.
    

## get_supported_language_variant {doc}

    Return the language code that's listed in supported languages, possibly
    selecting a more generic variant. Raise LookupError if nothing is found.

    If `strict` is False (the default), look for a country-specific variant
    when neither the language code nor its generic variant is found.

    lru_cache should have a maxsize to prevent from memory exhaustion attacks,
    as the provided language codes are taken from the HTTP request. See also
    <https://www.djangoproject.com/weblog/2007/oct/26/security-fix/>.
    

## get_supported_language_variant#if:lang_code/assign:possible_lang_codes {lead}
If 'zh-hant-tw' is not supported, try special fallback or subsequent
language codes i.e. 'zh-hant' and 'zh'.

## get_supported_language_variant#if:lang_code/if:not strict/for:supported_code in supported_lang_codes {lead}
if fr-fr is not supported, try fr-ca.

## get_language_from_path {doc}

    Return the language code if there's a valid language code found in `path`.

    If `strict` is False (the default), look for a country-specific variant
    when neither the language code nor its generic variant is found.
    

## get_language_from_request {doc}

    Analyze the request to find what language the user wants the system to
    show. Only languages listed in settings.LANGUAGES are taken into account.
    If the user requests a sublanguage where we have a main language, we send
    out the main language.

    If check_path is True, the URL path prefix will be checked for a language
    code, otherwise this is skipped for backwards compatibility.
    

## parse_accept_lang_header {doc}

    Parse the lang_string, which is the body of an HTTP Accept-Language
    header, and return a tuple of (lang, q-value), ordered by 'q' values.

    Return an empty tuple if there are any format errors in lang_string.
    
