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


## __getattr__#decorator:_api.caching_module_getattr {trail}
module-level deprecations

## USER_LIBRARY_PATHS {lead}
Users may want multiple library paths, so store a list of paths.

## STYLE_BLACKLIST {lead}
A list of rcParams that should not be applied from styles

## _remove_blacklisted_style_params#for:key in d {trail}
prevent triggering RcParams.__getitem__('backend')

## use {doc}

    Use Matplotlib style settings from a style specification.

    The style name of 'default' is reserved for reverting back to
    the default style settings.

    .. note::

       This updates the `.rcParams` with the settings from the style.
       `.rcParams` not defined in the style are kept.

    Parameters
    ----------
    style : str, dict, Path or list
        A style specification. Valid options are:

        +------+-------------------------------------------------------------+
        | str  | The name of a style or a path/URL to a style file. For a    |
        |      | list of available style names, see `.style.available`.      |
        +------+-------------------------------------------------------------+
        | dict | Dictionary with valid key/value pairs for                   |
        |      | `matplotlib.rcParams`.                                      |
        +------+-------------------------------------------------------------+
        | Path | A path-like object which is a path to a style file.         |
        +------+-------------------------------------------------------------+
        | list | A list of style specifiers (str, Path or dict) applied from |
        |      | first to last in the list.                                  |
        +------+-------------------------------------------------------------+

    Notes
    -----
    The following `.rcParams` are not related to style and will be ignored if
    found in a style specification:

    %s
    

## use#if:isinstance(style, (str, Path)) or hasattr(style, 'keys')/assign:styles {lead}
If name is a single str, Path or dict, make it a single element list.

## use#for:style in map(fix_style, styles)/if:not isinstance(style, (str, Path))/elif:style == 'default'/with:_api.suppress_matplotlib_deprecation_warning() {lead}
Deprecation warnings were already handled when creating
rcParamsDefault, no need to reemit them here.

## context {doc}

    Context manager for using style settings temporarily.

    Parameters
    ----------
    style : str, dict, Path or list
        A style specification. Valid options are:

        +------+-------------------------------------------------------------+
        | str  | The name of a style or a path/URL to a style file. For a    |
        |      | list of available style names, see `.style.available`.      |
        +------+-------------------------------------------------------------+
        | dict | Dictionary with valid key/value pairs for                   |
        |      | `matplotlib.rcParams`.                                      |
        +------+-------------------------------------------------------------+
        | Path | A path-like object which is a path to a style file.         |
        +------+-------------------------------------------------------------+
        | list | A list of style specifiers (str, Path or dict) applied from |
        |      | first to last in the list.                                  |
        +------+-------------------------------------------------------------+

    after_reset : bool
        If True, apply style after resetting settings to their defaults;
        otherwise, apply style on top of the current settings.
    

## load_base_library {doc}
Load style library defined in this package.

## update_user_library {doc}
Update style library with user-defined rc files.

## read_style_directory {doc}
Return dictionary of styles defined in *style_dir*.

## update_nested_dict {doc}

    Update nested dict (only level of nesting) with new values.

    Unlike `dict.update`, this assumes that the values of the parent dict are
    dicts (or dict-like), so you shouldn't replace the nested dict if it
    already exists. Instead you should update the sub-dict.
    

## update_nested_dict#for:name, rc_dict in new_dict.items() {lead}
update named styles specified by user

## _base_library {lead}
Load style library
==================

## reload_library {doc}
Reload the style library.
