---
style: sphinx
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## <module>#try/except:ImportError {trail}
isort < 5

## GLOBAL_OPTION_BOOL {lead}
These are types used to overload get_global_option() and refer to the options type

## normalize_text {doc}
Wrap the text on the given line length.

## cmp {lead}
py3k has no more cmp builtin

## diff_string {doc}
Given an old and new int value, return a string representing the
    difference.
    

## get_module_and_frameid {doc}
Return the module name and the frame id in the module.

## get_rst_title {doc}
Permit to get a title formatted as ReStructuredText test (underlined with a chosen character).

## get_rst_section {doc}
Format an option's section using as a ReStructuredText formatted output.

## register_plugins {doc}
Load all module and package in the given directory, looking for a
    'register' function in each one, used to register pylint checkers.
    

## register_plugins#for:filename in os.listdir(directory)/if:extension in PY_EXTS and base != "__init__" or ( not extension and os.path.isdir(os.path.join(directory, base)) and not filename.startswith(".") )/try/except:ValueError/continue {lead}
empty module name (usually Emacs auto-save files)

## get_global_option~7 {doc}
DEPRECATED: Retrieve an option defined by the given *checker* or
    by all known option providers.

    It will look in the list of all options providers
    until the given *option* will be found.
    If the option wasn't found, the *default* value will be returned.
    

## _unquote {doc}
Remove optional quotes (simple or double) from the string.

    :param string: an optionally quoted string
    :return: the unquoted string (or the input string if it wasn't quoted)
    

## _comment {doc}
Return string as a comment.

## _format_option_value {doc}
Return the user input's value from a 'compiled' value.

    TODO: 3.0: Remove deprecated function
    

## _format_option_value#if:optdict.get("type", None) == "py_version"/elif:hasattr(value, "match") {trail}
optdict.get('type') == 'regexp'

## _format_option_value#if:optdict.get("type", None) == "py_version"/elif:hasattr(value, "match")/assign:value {lead}
compiled regexp

## format_section {doc}
Format an option's section using the INI format.

## _ini_format {doc}
Format options using the INI format.

## _ini_format#for:optname, optdict, value in options/if:value is None/else/if:re.match(r"^([\w-]+,)+[\w-]+$", str(value))/assign:value~2 {lead}
remove trailing ',' from last element of the list

## IsortDriver {doc}
A wrapper around isort API that changed between versions 4 and 5.

## IsortDriver.isort5_config#arg:extra_standard_library {lead}
There is no typo here. EXTRA_standard_library is
what most users want. The option has been named
KNOWN_standard_library for ages in pylint, and we
don't want to break compatibility.
