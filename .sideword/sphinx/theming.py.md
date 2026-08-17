---
style: plain
---

## <module> {doc}

    sphinx.theming
    ~~~~~~~~~~~~~~

    Theming support for HTML builders.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## <module>#if:False/import:sphinx.application {lead}
For type annotation

## extract_zip {doc}
Extract zip file to target directory.

## Theme {doc}
A Theme is a set of HTML templates and configurations.

    This class supports both theme directory and theme archive (zipped theme).

## Theme.__init__#if:path.isdir(theme_path)/assign:self.rootdir {lead}
already a directory, do nothing

## Theme.__init__#if:path.isdir(theme_path)/else/assign:self.rootdir {lead}
extract the theme to a temp directory

## Theme.get_theme_dirs {doc}
Return a list of theme directories, beginning with this theme's,
        then the base theme's, then that one's base theme's, etc.
        

## Theme.get_config {doc}
Return the value for a theme configuration setting, searching the
        base theme chain.
        

## Theme.get_options {doc}
Return a dictionary of theme options and their values.

## Theme.cleanup {doc}
Remove temporary directories.

## is_archived_theme {doc}
Check the specified file is an archived theme file or not.

## HTMLThemeFactory {doc}
A factory class for HTML Themes.

## HTMLThemeFactory.load_builtin_themes {doc}
Load built-in themes.

## HTMLThemeFactory.load_additional_themes {doc}
Load additional themes placed at specified directories.

## HTMLThemeFactory.load_extra_theme {doc}
Try to load a theme having specifed name.

## HTMLThemeFactory.load_alabaster_theme {doc}
Load alabaster theme.

## HTMLThemeFactory.load_sphinx_rtd_theme {doc}
Load sphinx_rtd_theme theme (if exists).

## HTMLThemeFactory.load_external_theme {doc}
Try to load a theme using entry_points.

        Sphinx refers to ``sphinx_themes`` entry_points.
        

## HTMLThemeFactory.load_external_theme#assign:entry_points {lead}
look up for new styled entry_points at first

## HTMLThemeFactory.find_themes {doc}
Search themes from specified directory.

## HTMLThemeFactory.create {doc}
Create an instance of theme.
