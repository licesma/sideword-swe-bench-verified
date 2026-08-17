---
style: plain
---

## <module> {doc}

    sphinx.builders.latex.theming
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

    Theming support for LaTeX builder.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## Theme {doc}
A set of LaTeX configurations.

## Theme.update {doc}
Override theme settings by user's configuration.

## BuiltInTheme {doc}
A built-in LaTeX theme.

## BuiltInTheme.__init__#if:name == 'howto' and not self.docclass.startswith('j') {lead}
we assume LaTeX class provides \chapter command except in case
of non-Japanese 'howto' case

## UserTheme {doc}
A user defined LaTeX theme.

## ThemeFactory {doc}
A factory class for LaTeX Themes.

## ThemeFactory.load_builtin_themes {doc}
Load built-in themes.

## ThemeFactory.get {doc}
Get a theme for given *name*.

## ThemeFactory.find_user_theme {doc}
Find a theme named as *name* from latex_theme_path.
