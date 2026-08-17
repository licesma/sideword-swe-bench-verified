---
style: plain
---

## <module> {doc}

    sphinx.locale
    ~~~~~~~~~~~~~

    Locale utilities.

    :copyright: Copyright 2007-2016 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## _TranslationProxy {doc}

    Class for proxy strings from gettext translations. This is a helper for the
    lazy_* functions from this module.

    The proxy implementation attempts to be as complete as possible, so that
    the lazy objects should mostly work as expected, for example for sorting.

    This inherits from UserString because some docutils versions use UserString
    for their Text nodes, which then checks its argument for being either a
    basestring or UserString, otherwise calls str() -- not unicode() -- on it.
    

## _TranslationProxy.__new__#if:not args/return {lead}
not called with "function" and "arguments", but a plain string

## _TranslationProxy.encode {lead}
replace function from UserString; it instantiates a self.__class__
for the encoding result

## init {doc}
Look for message catalogs in `locale_dirs` and *ensure* that there is at
    least a NullTranslations catalog set in `translators`. If called multiple
    times or if several ``.mo`` files are found, their contents are merged
    together (thus making ``init`` reentrant).
    

## init#if:translator.__class__ is NullTranslations {lead}
ignore previously failed attempts to find message catalogs

## init#assign:has_translation {lead}
the None entry is the system's default locale path

## init#if:language and '_' in language/assign:languages {lead}
for language having country code (like "de_AT")

## init#for:dir_ in locale_dirs {lead}
loading

## init#for:dir_ in locale_dirs/try/except:Exception/pass {lead}
Language couldn't be found in the specified path

## init#if:translator is None {lead}
guarantee translators[(namespace, catalog)] exists

## setlocale {doc}
Update locale settings.

    This does not throw any exception even if update fails.
    This is workaround for Python's bug.

    For more details:

    * https://github.com/sphinx-doc/sphinx/issues/5724
    * https://bugs.python.org/issue18378#msg215215

    .. note:: Only for internal use.  Please don't call this method from extensions.
              This will be removed in future.
    

## init_console {doc}
Initialize locale for console.

    .. versionadded:: 1.8
    

## init_console#try/assign:language, _ {lead}
encoding is ignored

## init_console#try/except:AttributeError/assign:language {lead}
LC_MESSAGES is not always defined. Fallback to the default language
in case it is not.

## _lazy_translate {doc}
Used instead of _ when creating TranslationProxy, because _ is
    not bound yet at that time.
    

## get_translation {doc}
Get a translation function based on the *catalog* and *namespace*.

    The extension can use this API to translate the messages on the
    extension::

        import os
        from sphinx.locale import get_translation

        MESSAGE_CATALOG_NAME = 'myextension'  # name of *.pot, *.po and *.mo files
        _ = get_translation(MESSAGE_CATALOG_NAME)
        text = _('Hello Sphinx!')


        def setup(app):
            package_dir = path.abspath(path.dirname(__file__))
            locale_dir = os.path.join(package_dir, 'locales')
            app.add_message_catalog(MESSAGE_CATALOG_NAME, locale_dir)

    With this code, sphinx searches a message catalog from
    ``${package_dir}/locales/${language}/LC_MESSAGES/myextension.mo``.
    The :confval:`language` is used for the searching.

    .. versionadded:: 1.8
    

## get_translation.gettext#if:not is_translator_registered(catalog, namespace)/return {lead}
not initialized yet

## get_translation.gettext#if:not is_translator_registered(catalog, namespace)/else/if:len(args) <= 1/else {trail}
support pluralization

## _ {lead}
A shortcut for sphinx-core
: Translation function for messages on documentation (menu, labels, themes and so on).
: This function follows :confval:`language` setting.

## __ {lead}
: Translation function for console messages
: This function follows locale setting (`LC_ALL`, `LC_MESSAGES` and so on).

## admonitionlabels {lead}
labels

## versionlabels {lead}
Moved to sphinx.directives.other (will be overriden later)

## pairindextypes {lead}
Moved to sphinx.domains.python (will be overriden later)
