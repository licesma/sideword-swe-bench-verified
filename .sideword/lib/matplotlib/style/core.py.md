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


## <module>#if:sys.version_info >= (3, 10)/else/import:importlib_resources {lead}
Even though Py3.9 has importlib.resources, it doesn't properly handle
modules added in sys.path.

## USER_LIBRARY_PATHS {lead}
Users may want multiple library paths, so store a list of paths.

## STYLE_BLACKLIST {lead}
A list of rcParams that should not be applied from styles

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

        str
            - One of the style names in `.style.available` (a builtin style or
              a style installed in the user library path).

            - A dotted name of the form "package.style_name"; in that case,
              "package" should be an importable Python package name, e.g. at
              ``/path/to/package/__init__.py``; the loaded style file is
              ``/path/to/package/style_name.mplstyle``.  (Style files in
              subpackages are likewise supported.)

            - The path or URL to a style file, which gets loaded by
              `.rc_params_from_file`.

        dict
            A mapping of key/value pairs for `matplotlib.rcParams`.

        Path
            The path to a style file, which gets loaded by
            `.rc_params_from_file`.

        list
            A list of style specifiers (str, Path or dict), which are applied
            from first to last in the list.

    Notes
    -----
    The following `.rcParams` are not related to style and will be ignored if
    found in a style specification:

    %s
    

## use#if:isinstance(style, (str, Path)) or hasattr(style, 'keys')/assign:styles {lead}
If name is a single str, Path or dict, make it a single element list.

## use#for:style in styles/if:isinstance(style, str)/if:style == "default"/with:_api.suppress_matplotlib_deprecation_warning() {lead}
Deprecation warnings were already handled when creating
rcParamsDefault, no need to reemit them here.

## use#for:style in styles/if:isinstance(style, str)/if:style == "default"/with:_api.suppress_matplotlib_deprecation_warning()/assign:style {lead}
don't trigger RcParams.__getitem__('backend')

## use#for:style in styles/if:isinstance(style, str)/if:style == "default"/elif:"." in style/try/except:(ModuleNotFoundError, OSError, TypeError)/pass {lead}
There is an ambiguity whether a dotted name refers to a
package.style_name or to a dotted file path.  Currently,
we silently try the first form and then the second one;
in the future, we may consider forcing file paths to
either use Path objects or be prepended with "./" and use
the slash as marker for file paths.

## use#for:style in styles/for:k in style {trail}
don't trigger RcParams.__getitem__('backend')

## context {doc}

    Context manager for using style settings temporarily.

    Parameters
    ----------
    style : str, dict, Path or list
        A style specification. Valid options are:

        str
            - One of the style names in `.style.available` (a builtin style or
              a style installed in the user library path).

            - A dotted name of the form "package.style_name"; in that case,
              "package" should be an importable Python package name, e.g. at
              ``/path/to/package/__init__.py``; the loaded style file is
              ``/path/to/package/style_name.mplstyle``.  (Style files in
              subpackages are likewise supported.)

            - The path or URL to a style file, which gets loaded by
              `.rc_params_from_file`.
        dict
            A mapping of key/value pairs for `matplotlib.rcParams`.

        Path
            The path to a style file, which gets loaded by
            `.rc_params_from_file`.

        list
            A list of style specifiers (str, Path or dict), which are applied
            from first to last in the list.

    after_reset : bool
        If True, apply style after resetting settings to their defaults;
        otherwise, apply style on top of the current settings.
    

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
