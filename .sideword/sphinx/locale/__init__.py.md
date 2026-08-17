---
style: plain
---

## <module> {doc}
Locale utilities.

## _TranslationProxy {doc}

    The proxy implementation attempts to be as complete as possible, so that
    the lazy objects should mostly work as expected, for example for sorting.
    

## _TranslationProxy.__str__#try/except:KeyError/return {lead}
NullTranslations().gettext(self._message) == self._message

## init {doc}
Look for message catalogs in `locale_dirs` and *ensure* that there is at
    least a NullTranslations catalog set in `translators`. If called multiple
    times or if several ``.mo`` files are found, their contents are merged
    together (thus making ``init`` reentrant).
    

## init#if:translator.__class__ is NullTranslations {lead}
ignore previously failed attempts to find message catalogs

## init#if:language/if:'_' in language/assign:languages {lead}
for language having country code (like "de_AT")

## init#for:dir_ in locale_dirs {lead}
loading
the None entry is the system's default locale path

## init#for:dir_ in locale_dirs/try/except:Exception/pass {lead}
Language couldn't be found in the specified path

## init#assign:translators[namespace, catalog] {lead}
guarantee translators[(namespace, catalog)] exists

## init_console {doc}
Initialize locale for console.

    .. versionadded:: 1.8
    

## init_console#try/assign:language, _ {lead}
encoding is ignored

## init_console#try/except:AttributeError/assign:language {lead}
LC_MESSAGES is not always defined. Fallback to the default language
in case it is not.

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
            package_dir = os.path.abspath(os.path.dirname(__file__))
            locale_dir = os.path.join(package_dir, 'locales')
            app.add_message_catalog(MESSAGE_CATALOG_NAME, locale_dir)

    With this code, sphinx searches a message catalog from
    ``${package_dir}/locales/${language}/LC_MESSAGES/myextension.mo``.
    The :confval:`language` is used for the searching.

    .. versionadded:: 1.8
    

## get_translation.gettext#if:not is_translator_registered(catalog, namespace)/return {lead}
not initialized yet

## _ {lead}
A shortcut for sphinx-core
: Translation function for messages on documentation (menu, labels, themes and so on).
: This function follows :confval:`language` setting.

## __ {lead}
: Translation function for console messages
: This function follows locale setting (`LC_ALL`, `LC_MESSAGES` and so on).

## admonitionlabels {lead}
labels
