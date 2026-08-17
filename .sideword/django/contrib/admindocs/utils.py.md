---
style: plain
---

## <module> {doc}
Misc. utility functions/classes for admin documentation generator.

## parse_docstring {doc}

    Parse out the parts of a docstring.  Return (title, body, metadata).
    

## parse_rst {doc}

    Convert the string from reST to an XHTML fragment.
    

## parse_rst#assign:source {lead}
Wrap ``text`` in some reST that sets the default role to ``cmsreference``,
then restores it.

## ROLES {lead}

reST roles


## named_group_matcher {lead}
Match the beginning of a named or unnamed group.

## replace_metacharacters {doc}
Remove unescaped metacharacters from the pattern.

## replace_named_groups {doc}

    Find named groups in `pattern` and replace them with the group name. E.g.,
    1. ^(?P<a>\w+)/b/(\w+)$ ==> ^<a>/b/(\w+)$
    2. ^(?P<a>\w+)/b/(?P<c>\w+)/$ ==> ^<a>/b/<c>/$
    3. ^(?P<a>\w+)/b/(\w+) ==> ^<a>/b/(\w+)
    4. ^(?P<a>\w+)/b/(?P<c>\w+) ==> ^<a>/b/<c>
    

## replace_named_groups#assign:group_pattern_and_name {lead}
Tuples of (named capture group pattern, group name).

## replace_named_groups#for:start, end, group_name in named_group_indices {lead}
Loop over the groups and their start and end indices.

## replace_named_groups#for:start, end, group_name in named_group_indices/assign:unmatched_open_brackets, prev_char {lead}
Handle nested parentheses, e.g. '^(?P<a>(x|y))/b'.

## replace_named_groups#for:start, end, group_name in named_group_indices/for:idx, val in enumerate(pattern[end:])/if:val == '(' and prev_char != '\\' {lead}
Check for unescaped `(` and `)`. They mark the start and end of a
nested group.

## replace_named_groups#for:start, end, group_name in named_group_indices/for:idx, val in enumerate(pattern[end:])/if:unmatched_open_brackets == 0 {lead}
If brackets are balanced, the end of the string for the current
named capture group pattern has been reached.

## replace_named_groups#for:group_pattern, group_name in group_pattern_and_name {lead}
Replace the string for named capture groups with their group names.

## replace_unnamed_groups {doc}

    Find unnamed groups in `pattern` and replace them with '<var>'. E.g.,
    1. ^(?P<a>\w+)/b/(\w+)$ ==> ^(?P<a>\w+)/b/<var>$
    2. ^(?P<a>\w+)/b/((x|y)\w+)$ ==> ^(?P<a>\w+)/b/<var>$
    3. ^(?P<a>\w+)/b/(\w+) ==> ^(?P<a>\w+)/b/<var>
    4. ^(?P<a>\w+)/b/((x|y)\w+) ==> ^(?P<a>\w+)/b/<var>
    

## replace_unnamed_groups#assign:group_indices {lead}
Indices of the start of unnamed capture groups.

## replace_unnamed_groups#for:start in unnamed_group_indices {lead}
Loop over the start indices of the groups.

## replace_unnamed_groups#for:start in unnamed_group_indices/assign:unmatched_open_brackets, prev_char {lead}
Handle nested parentheses, e.g. '^b/((x|y)\w+)$'.

## replace_unnamed_groups#for:start in unnamed_group_indices/for:idx, val in enumerate(pattern[start + 1:])/if:val == '(' and prev_char != '\\' {lead}
Check for unescaped `(` and `)`. They mark the start and end of
a nested group.

## replace_unnamed_groups#assign:group_start_end_indices {lead}
Remove unnamed group matches inside other unnamed capture groups.

## replace_unnamed_groups#if:group_start_end_indices/assign:final_pattern, prev_end {lead}
Replace unnamed groups with <var>. Handle the fact that replacing the
string between indices will change string length and thus indices
will point to the wrong substring if not corrected.
