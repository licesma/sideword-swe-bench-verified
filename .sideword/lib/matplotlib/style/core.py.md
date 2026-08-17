---
style: numpy
---

## <module> {doc}

Core functions and attributes for the matplotlib style library:

``use``
    Select style sheet to override the current matplotlib settings.
``context``
    Context manager to use a style sheet temporarily.
``available``
    List available style sheets.
``library``
    A dictionary of style names and matplotlib settings.


## USER_LIBRARY_PATHS {lead}
Users may want multiple library paths, so store a list of paths.

## STYLE_BLACKLIST {lead}
A list of rcParams that should not be applied from styles

## is_style_file {doc}
Return True if the filename looks like a style file.

## use {doc}
Use matplotlib style settings from a style specification.

    The style name of 'default' is reserved for reverting back to
    the default style settings.

    Parameters
    ----------
    style : str, dict, or list
        A style specification. Valid options are:

        +------+-------------------------------------------------------------+
        | str  | The name of a style or a path/URL to a style file. For a    |
        |      | list of available style names, see `style.available`.       |
        +------+-------------------------------------------------------------+
        | dict | Dictionary with valid key/value pairs for                   |
        |      | `matplotlib.rcParams`.                                      |
        +------+-------------------------------------------------------------+
        | list | A list of style specifiers (str or dict) applied from first |
        |      | to last in the list.                                        |
        +------+-------------------------------------------------------------+


    

## use#if:isinstance(style, str) or hasattr(style, 'keys')/assign:styles {lead}
If name is a single str or dict, make it a single element list.

## use#for:style in styles/if:not isinstance(style, str)/elif:style == 'default'/with:cbook._suppress_matplotlib_deprecation_warning() {lead}
Deprecation warnings were already handled when creating
rcParamsDefault, no need to reemit them here.

## context {doc}
Context manager for using style settings temporarily.

    Parameters
    ----------
    style : str, dict, or list
        A style specification. Valid options are:

        +------+-------------------------------------------------------------+
        | str  | The name of a style or a path/URL to a style file. For a    |
        |      | list of available style names, see `style.available`.       |
        +------+-------------------------------------------------------------+
        | dict | Dictionary with valid key/value pairs for                   |
        |      | `matplotlib.rcParams`.                                      |
        +------+-------------------------------------------------------------+
        | list | A list of style specifiers (str or dict) applied from first |
        |      | to last in the list.                                        |
        +------+-------------------------------------------------------------+

    after_reset : bool
        If True, apply style after resetting settings to their defaults;
        otherwise, apply style on top of the current settings.
    

## load_base_library {doc}
Load style library defined in this package.

## update_user_library {doc}
Update style library with user-defined rc files

## iter_style_files {doc}
Yield file path and name of styles in the given directory.

## read_style_directory {doc}
Return dictionary of styles defined in `style_dir`.

## update_nested_dict {doc}
Update nested dict (only level of nesting) with new values.

    Unlike dict.update, this assumes that the values of the parent dict are
    dicts (or dict-like), so you shouldn't replace the nested dict if it
    already exists. Instead you should update the sub-dict.
    

## update_nested_dict#for:name, rc_dict in new_dict.items() {lead}
update named styles specified by user

## _base_library {lead}
Load style library
==================

## reload_library {doc}
Reload style library.
