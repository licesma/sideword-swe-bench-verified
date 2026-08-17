---
style: plain
---

## pretty_name {doc}
Convert 'first_name' to 'First name'.

## flatatt {doc}

    Convert a dictionary of attributes to a single string.
    The returned string will contain a leading space followed by key="value",
    XML-style pairs. In the case of a boolean value, the key will appear
    without a value. It is assumed that the keys do not need to be
    XML-escaped. If the passed dictionary is empty, then return an empty
    string.

    The result is passed through 'mark_safe' (by way of 'format_html_join').
    

## RenderableFormMixin.as_p {doc}
Render as <p> elements.

## RenderableFormMixin.as_table {doc}
Render as <tr> elements excluding the surrounding <table> tag.

## RenderableFormMixin.as_ul {doc}
Render as <li> elements excluding the surrounding <ul> tag.

## ErrorDict {doc}

    A collection of errors that knows how to display itself in various formats.

    The dictionary keys are the field names, and the values are the errors.
    

## ErrorList {doc}

    A collection of errors that knows how to display itself in various formats.
    

## ErrorList.__reduce_ex__#assign:info {lead}
The `list` reduce function returns an iterator as the fourth element
that is normally used for repopulating. Since we only inherit from
`list` for `isinstance` backward compatibility (Refs #17413) we
nullify this iterator as it would otherwise result in duplicate
entries. (Refs #23594)

## from_current_timezone {lead}
Utilities for time zone support in DateTimeField et al.

## from_current_timezone {doc}

    When time zone support is enabled, convert naive datetimes
    entered in the current time zone to aware datetimes.
    

## to_current_timezone {doc}

    When time zone support is enabled, convert aware datetimes
    to naive datetimes in the current time zone for display.
    
