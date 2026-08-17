---
style: plain
---

## <module> {doc}
Pattern-matching utility functions for Sphinx.

## _translate_pattern {doc}
Translate a shell-style glob pattern to a regular expression.

    Adapted from the fnmatch module, but enhanced so that single stars don't
    match slashes.
    

## _translate_pattern#while:i < n/if:c == '*'/if:i < n and pat[i] == '*'/assign:i {lead}
double star matches slashes too

## _translate_pattern#while:i < n/if:c == '*'/if:i < n and pat[i] == '*'/else/assign:res {lead}
single star doesn't match slashes

## _translate_pattern#while:i < n/if:c == '*'/elif:c == '?'/assign:res {lead}
question mark doesn't match slashes too

## _translate_pattern#while:i < n/if:c == '*'/elif:c == '['/if:j >= n/else/if:stuff[0] == '!'/assign:stuff {lead}
negative pattern mustn't match slashes too

## Matcher {doc}
A pattern matcher for Multiple shell-style glob patterns.

    Note: this modifies the patterns to work with copy_asset().
          For example, "**/index.rst" matches with "index.rst"
    

## patmatch {doc}
Return if name matches the regular expression (pattern)
    ``pat```. Adapted from fnmatch module.

## patfilter {doc}
Return the subset of the list ``names`` that match
    the regular expression (pattern) ``pat``.

    Adapted from fnmatch module.
    

## get_matching_files {doc}
Get all file names in a directory, recursively.

    Filter file names by the glob-style include_patterns and exclude_patterns.
    The default values include all files ("**") and exclude nothing ("").

    Only files matching some pattern in *include_patterns* are included, and
    exclusions from *exclude_patterns* take priority over inclusions.

    

## get_matching_files#assign:dirname {lead}
dirname is a normalized absolute path.

## get_matching_files#for:root, dirs, files in os.walk(dirname, followlinks=True)/if:relative_root == "."/assign:relative_root {trail}
suppress dirname for files on the target dir

## get_matching_files#for:root, dirs, files in os.walk(dirname, followlinks=True)/assign:included_files {lead}
Filter files

## get_matching_files#for:root, dirs, files in os.walk(dirname, followlinks=True)/for:entry in sorted(files)/for:matcher in include_matchers/if:matcher(entry)/break {trail}
break the inner loop

## get_matching_files#for:root, dirs, files in os.walk(dirname, followlinks=True)/for:entry in sorted(files)/for:matcher in exclude_matchers/if:matcher(entry)/break {trail}
break the inner loop

## get_matching_files#for:root, dirs, files in os.walk(dirname, followlinks=True)/assign:filtered_dirs {lead}
Filter directories

## get_matching_files#for:root, dirs, files in os.walk(dirname, followlinks=True)/for:dir_name in sorted(dirs)/for:matcher in exclude_matchers/if:matcher(normalised)/break {trail}
break the inner loop

## get_matching_files#for:root, dirs, files in os.walk(dirname, followlinks=True)/for:dir_name in sorted(dirs)/for:matcher in exclude_matchers/else/call:filtered_dirs.append {lead}
if the loop didn't break

## get_matching_files#for:root, dirs, files in os.walk(dirname, followlinks=True)/yield {lead}
Yield filtered files
