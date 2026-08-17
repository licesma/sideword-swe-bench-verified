---
style: plain
---

## <module> {doc}
Default variable filters.

## stringfilter {lead}
\######################
STRING DECORATOR    #
\######################

## stringfilter {doc}

    Decorator for filters which should only receive strings. The object
    passed as the first positional argument will be converted to a string.
    

## stringfilter#assign:_dec._decorated_function {lead}
Include a reference to the real function (used to check original
arguments by the template parser, and to bear the 'is_safe' attribute
when multiple decorators are applied).

## addslashes#decorator:register.filter {lead}
\##################
STRINGS         #
\##################

## addslashes {doc}

    Add slashes before quotes. Useful for escaping strings in CSV, for
    example. Less useful for escaping JavaScript; use the ``escapejs``
    filter instead.
    

## capfirst {doc}
Capitalize the first character of the value.

## escapejs_filter {doc}
Hex encode characters for use in JavaScript strings.

## json_script {doc}

    Output value JSON-encoded, wrapped in a <script type="application/json">
    tag.
    

## floatformat {doc}

    Display a float to a specified number of decimal places.

    If called without an argument, display the floating point number with one
    decimal place -- but only if there's a decimal place to be displayed:

    * num1 = 34.23234
    * num2 = 34.00000
    * num3 = 34.26000
    * {{ num1|floatformat }} displays "34.2"
    * {{ num2|floatformat }} displays "34"
    * {{ num3|floatformat }} displays "34.3"

    If arg is positive, always display exactly arg number of decimal places:

    * {{ num1|floatformat:3 }} displays "34.232"
    * {{ num2|floatformat:3 }} displays "34.000"
    * {{ num3|floatformat:3 }} displays "34.260"

    If arg is negative, display arg number of decimal places -- but only if
    there are places to be displayed:

    * {{ num1|floatformat:"-3" }} displays "34.232"
    * {{ num2|floatformat:"-3" }} displays "34"
    * {{ num3|floatformat:"-3" }} displays "34.260"

    If arg has the 'g' suffix, force the result to be grouped by the
    THOUSAND_SEPARATOR for the active locale. When the active locale is
    en (English):

    * {{ 6666.6666|floatformat:"2g" }} displays "6,666.67"
    * {{ 10000|floatformat:"g" }} displays "10,000"

    If arg has the 'u' suffix, force the result to be unlocalized. When the
    active locale is pl (Polish):

    * {{ 66666.6666|floatformat:"2" }} displays "66666,67"
    * {{ 66666.6666|floatformat:"2u" }} displays "66666.67"

    If the input float is infinity or NaN, display the string representation
    of that value.
    

## floatformat#assign:tupl {lead}
Set the precision high enough to avoid an exception (#15789).

## floatformat#assign:rounded_d {lead}
Avoid conversion to scientific notation by accessing `sign`, `digits`,
and `exponent` from Decimal.as_tuple() directly.

## iriencode {doc}
Escape an IRI value for use in a URL.

## linenumbers {doc}
Display text with line numbers.

## linenumbers#assign:width {lead}
Find the maximum width of the line count, for use with zero padding
string format command

## lower {doc}
Convert a string into all lowercase.

## make_list {doc}

    Return the value turned into a list.

    For an integer, it's a list of digits.
    For a string, it's a list of characters.
    

## slugify {doc}

    Convert to ASCII. Convert spaces to hyphens. Remove characters that aren't
    alphanumerics, underscores, or hyphens. Convert to lowercase. Also strip
    leading and trailing whitespace.
    

## stringformat {doc}

    Format the variable according to the arg, a string formatting specifier.

    This specifier uses Python string formatting syntax, with the exception
    that the leading "%" is dropped.

    See https://docs.python.org/library/stdtypes.html#printf-style-string-formatting
    for documentation of Python string formatting.
    

## title {doc}
Convert a string into titlecase.

## truncatechars {doc}
Truncate a string after `arg` number of characters.

## truncatechars#try/except:ValueError {trail}
Invalid literal for int().

## truncatechars#try/except:ValueError/return {trail}
Fail silently.

## truncatechars_html {doc}

    Truncate HTML after `arg` number of chars.
    Preserve newlines in the HTML.
    

## truncatechars_html#try/except:ValueError {trail}
invalid literal for int()

## truncatechars_html#try/except:ValueError/return {trail}
Fail silently.

## truncatewords {doc}

    Truncate a string after `arg` number of words.
    Remove newlines within the string.
    

## truncatewords#try/except:ValueError {trail}
Invalid literal for int().

## truncatewords#try/except:ValueError/return {trail}
Fail silently.

## truncatewords_html {doc}

    Truncate HTML after `arg` number of words.
    Preserve newlines in the HTML.
    

## truncatewords_html#try/except:ValueError {trail}
invalid literal for int()

## truncatewords_html#try/except:ValueError/return {trail}
Fail silently.

## upper {doc}
Convert a string into all uppercase.

## urlencode {doc}

    Escape a value for use in a URL.

    The ``safe`` parameter determines the characters which should not be
    escaped by Python's quote() function. If not provided, use the default safe
    characters (but an empty string can be provided when *all* characters
    should be escaped).
    

## urlize {doc}
Convert URLs in plain text into clickable links.

## urlizetrunc {doc}

    Convert URLs into clickable links, truncating URLs to the given character
    limit, and adding 'rel=nofollow' attribute to discourage spamming.

    Argument: Length to truncate URLs to.
    

## wordcount {doc}
Return the number of words.

## wordwrap {doc}
Wrap words at `arg` line length.

## ljust {doc}
Left-align the value in a field of a given width.

## rjust {doc}
Right-align the value in a field of a given width.

## center {doc}
Center the value in a field of a given width.

## cut {doc}
Remove all values of arg from the given string.

## escape_filter#decorator:register.filter {lead}
\##################
HTML STRINGS    #
\##################

## escape_filter {doc}
Mark the value as a string that should be auto-escaped.

## force_escape {doc}

    Escape a string's HTML. Return a new string containing the escaped
    characters (as opposed to "escape", which marks the content for later
    possible escaping).
    

## linebreaks_filter {doc}

    Replace line breaks in plain text with appropriate HTML; a single
    newline becomes an HTML line break (``<br>``) and a new line
    followed by a blank line becomes a paragraph break (``</p>``).
    

## linebreaksbr {doc}

    Convert all newlines in a piece of plain text to HTML line breaks
    (``<br>``).
    

## safe {doc}
Mark the value as a string that should not be auto-escaped.

## safeseq {doc}

    A "safe" filter for sequences. Mark each element in the sequence,
    individually, as safe, after converting them to strings. Return a list
    with the results.
    

## striptags {doc}
Strip all [X]HTML tags.

## _property_resolver {lead}
\##################
LISTS           #
\##################

## dictsort {doc}

    Given a list of dicts, return that list sorted by the property given in
    the argument.
    

## dictsortreversed {doc}

    Given a list of dicts, return that list sorted in reverse order by the
    property given in the argument.
    

## first {doc}
Return the first item in a list.

## join {doc}
Join a list with a string, like Python's ``str.join(list)``.

## join#try/except:TypeError {trail}
Fail silently if arg isn't iterable.

## last {doc}
Return the last item in a list.

## length {doc}
Return the length of the value - useful for lists.

## length_is {doc}
Return a boolean of whether the value's length is the argument.

## random {doc}
Return a random item from the list.

## slice_filter {doc}

    Return a slice of the list using the same syntax as Python's list slicing.
    

## slice_filter#try/except:(ValueError, TypeError)/return {trail}
Fail silently.

## unordered_list {doc}

    Recursively take a self-nested list and return an HTML unordered list --
    WITHOUT opening and closing <ul> tags.

    Assume the list is in the proper format. For example, if ``var`` contains:
    ``['States', ['Kansas', ['Lawrence', 'Topeka'], 'Illinois']]``, then
    ``{{ var|unordered_list }}`` returns::

        <li>States
        <ul>
                <li>Kansas
                <ul>
                        <li>Lawrence</li>
                        <li>Topeka</li>
                </ul>
                </li>
                <li>Illinois</li>
        </ul>
        </li>
    

## add#decorator:register.filter {lead}
\##################
INTEGERS        #
\##################

## add {doc}
Add the arg to the value.

## get_digit {doc}

    Given a whole number, return the requested digit of it, where 1 is the
    right-most digit, 2 is the second-right-most digit, etc. Return the
    original value for invalid input (if input or argument is not an integer,
    or if argument is less than 1). Otherwise, output is always an integer.
    

## get_digit#try~1/except:ValueError/return {trail}
Fail silently for an invalid argument

## date#decorator:register.filter {lead}
\##################
DATES           #
\##################

## date {doc}
Format a date according to the given format.

## time {doc}
Format a time according to the given format.

## timesince_filter {doc}
Format a date as the time since that date (i.e. "4 days, 6 hours").

## timeuntil_filter {doc}
Format a date as the time until that date (i.e. "4 days, 6 hours").

## default#decorator:register.filter {lead}
\##################
LOGIC           #
\##################

## default {doc}
If value is unavailable, use given default.

## default_if_none {doc}
If value is None, use given default.

## divisibleby {doc}
Return True if the value is divisible by the argument.

## yesno {doc}

    Given a string mapping values for true, false, and (optionally) None,
    return one of those strings according to the value:

    ==========  ======================  ==================================
    Value       Argument                Outputs
    ==========  ======================  ==================================
    ``True``    ``"yeah,no,maybe"``     ``yeah``
    ``False``   ``"yeah,no,maybe"``     ``no``
    ``None``    ``"yeah,no,maybe"``     ``maybe``
    ``None``    ``"yeah,no"``           ``"no"`` (converts None to False
                                        if no mapping for None is given.
    ==========  ======================  ==================================
    

## yesno#if:len(bits) < 2/return {trail}
Invalid arg.

## yesno#try/except:ValueError/assign:yes, no, maybe {lead}
Unpack list of wrong size (no "maybe" value provided).

## filesizeformat#decorator:register.filter {lead}
\##################
MISC            #
\##################

## filesizeformat {doc}

    Format the value like a 'human-readable' file size (i.e. 13 KB, 4.1 MB,
    102 bytes, etc.).
    

## filesizeformat#if:negative~1/assign:bytes_ {trail}
Allow formatting of negative numbers.

## pluralize {doc}

    Return a plural suffix if the value is not 1, '1', or an object of
    length 1. By default, use 's' as the suffix:

    * If value is 0, vote{{ value|pluralize }} display "votes".
    * If value is 1, vote{{ value|pluralize }} display "vote".
    * If value is 2, vote{{ value|pluralize }} display "votes".

    If an argument is provided, use that string instead:

    * If value is 0, class{{ value|pluralize:"es" }} display "classes".
    * If value is 1, class{{ value|pluralize:"es" }} display "class".
    * If value is 2, class{{ value|pluralize:"es" }} display "classes".

    If the provided argument contains a comma, use the text before the comma
    for the singular case and the text after the comma for the plural case:

    * If value is 0, cand{{ value|pluralize:"y,ies" }} display "candies".
    * If value is 1, cand{{ value|pluralize:"y,ies" }} display "candy".
    * If value is 2, cand{{ value|pluralize:"y,ies" }} display "candies".
    

## pluralize#try/except:ValueError {trail}
Invalid string that's not a number.

## pluralize#try/except:TypeError {trail}
Value isn't a string or a number; maybe it's a list?

## pluralize#try/except:TypeError/try/except:TypeError {trail}
len() of unsized object.

## phone2numeric_filter {doc}
Take a phone number and converts it in to its numerical equivalent.

## pprint {doc}
A wrapper around pprint.pprint -- for debugging, really.
