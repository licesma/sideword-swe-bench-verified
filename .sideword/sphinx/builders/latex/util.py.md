---
style: plain
---

## <module> {doc}

    sphinx.builders.latex.util
    ~~~~~~~~~~~~~~~~~~~~~~~~~~

    Utilities for LaTeX builder.

    :copyright: Copyright 2007-2018 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## ExtBabel.language_name#if:language == 'ngerman' and self.use_polyglossia/return {lead}
polyglossia calls new orthography (Neue Rechtschreibung) as
german (with new spelling option).

## ExtBabel.language_name#if:language == 'ngerman' and self.use_polyglossia/elif:language_code.startswith('zh')/return {trail}
fallback to english (behaves like supported)

## ExtBabel.language_name#if:language == 'ngerman' and self.use_polyglossia/else/return {trail}
fallback to english

## ExtBabel.get_mainlanguage_options {doc}
Return options for polyglossia's ``\\setmainlanguage``.
