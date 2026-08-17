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

    Decorator for filters which should only receive unicode objects. The object
    passed as the first positional argument will be converted to a unicode
    object.
    

## stringfilter#assign:_dec._decorated_function {lead}
Include a reference to the real function (used to check original
arguments by the template parser, and to bear the 'is_safe' attribute
when multiple decorators are applied).

## addslashes#decorator:register.filter {lead}
\##################
STRINGS         #
\##################

## addslashes {doc}

    Adds slashes before quotes. Useful for escaping strings in CSV, for
    example. Less useful for escaping JavaScript; use the ``escapejs``
    filter instead.
    

## capfirst {doc}
Capitalizes the first character of the value.

## escapejs_filter {doc}
Hex encodes characters for use in JavaScript strings.

## pos_inf {lead}
Values for testing floatformat input against infinity and NaN representations,
which differ across platforms and Python versions.  Some (i.e. old Windows
ones) are not recognized by Decimal but we want to return them unchanged vs.
returning an empty string as we do for completely invalid input.  Note these
need to be built up from values that are not inf/nan, since inf/nan values do
not reload properly from .pyc files on Windows prior to some level of Python 2.5
(see Python Issue757815 and Issue1080440).

## floatformat {doc}

    Displays a float to a specified number of decimal places.

    If called without an argument, it displays the floating point number with
    one decimal place -- but only if there's a decimal place to be displayed:

    * num1 = 34.23234
    * num2 = 34.00000
    * num3 = 34.26000
    * {{ num1|floatformat }} displays "34.2"
    * {{ num2|floatformat }} displays "34"
    * {{ num3|floatformat }} displays "34.3"

    If arg is positive, it will always display exactly arg number of decimal
    places:

    * {{ num1|floatformat:3 }} displays "34.232"
    * {{ num2|floatformat:3 }} displays "34.000"
    * {{ num3|floatformat:3 }} displays "34.260"

    If arg is negative, it will display arg number of decimal places -- but
    only if there are places to be displayed:

    * {{ num1|floatformat:"-3" }} displays "34.232"
    * {{ num2|floatformat:"-3" }} displays "34"
    * {{ num3|floatformat:"-3" }} displays "34.260"

    If the input float is infinity or NaN, the (platform-dependent) string
    representation of that value will be displayed.
    

## floatformat#try~4/assign:tupl {lead}
Set the precision high enough to avoid an exception, see #15789.

## floatformat#try~4/assign:sign, digits, exponent {lead}
Avoid conversion to scientific notation by accessing `sign`, `digits`
and `exponent` from `Decimal.as_tuple()` directly.

## iriencode {doc}
Escapes an IRI value for use in a URL.

## linenumbers {doc}
Displays text with line numbers.

## linenumbers#assign:width {lead}
Find the maximum width of the line count, for use with zero padding
string format command

## lower {doc}
Converts a string into all lowercase.

## make_list {doc}

    Returns the value turned into a list.

    For an integer, it's a list of digits.
    For a string, it's a list of characters.
    

## slugify {doc}

    Converts to ASCII. Converts spaces to hyphens. Removes characters that
    aren't alphanumerics, underscores, or hyphens. Converts to lowercase.
    Also strips leading and trailing whitespace.
    

## stringformat {doc}

    Formats the variable according to the arg, a string formatting specifier.

    This specifier uses Python string formating syntax, with the exception that
    the leading "%" is dropped.

    See https://docs.python.org/3/library/stdtypes.html#printf-style-string-formatting
    for documentation of Python string formatting.
    

## title {doc}
Converts a string into titlecase.

## truncatechars {doc}

    Truncates a string after a certain number of characters.

    Argument: Number of characters to truncate after.
    

## truncatechars#try/except:ValueError {trail}
Invalid literal for int().

## truncatechars#try/except:ValueError/return {trail}
Fail silently.

## truncatechars_html {doc}

    Truncates HTML after a certain number of chars.

    Argument: Number of chars to truncate after.

    Newlines in the HTML are preserved.
    

## truncatechars_html#try/except:ValueError {trail}
invalid literal for int()

## truncatechars_html#try/except:ValueError/return {trail}
Fail silently.

## truncatewords {doc}

    Truncates a string after a certain number of words.

    Argument: Number of words to truncate after.

    Newlines within the string are removed.
    

## truncatewords#try/except:ValueError {trail}
Invalid literal for int().

## truncatewords#try/except:ValueError/return {trail}
Fail silently.

## truncatewords_html {doc}

    Truncates HTML after a certain number of words.

    Argument: Number of words to truncate after.

    Newlines in the HTML are preserved.
    

## truncatewords_html#try/except:ValueError {trail}
invalid literal for int()

## truncatewords_html#try/except:ValueError/return {trail}
Fail silently.

## upper {doc}
Converts a string into all uppercase.

## urlencode {doc}

    Escapes a value for use in a URL.

    Takes an optional ``safe`` parameter used to determine the characters which
    should not be escaped by Django's ``urlquote`` method. If not provided, the
    default safe characters will be used (but an empty string can be provided
    when *all* characters should be escaped).
    

## urlize {doc}
Converts URLs in plain text into clickable links.

## urlizetrunc {doc}

    Converts URLs into clickable links, truncating URLs to the given character
    limit, and adding 'rel=nofollow' attribute to discourage spamming.

    Argument: Length to truncate URLs to.
    

## wordcount {doc}
Returns the number of words.

## wordwrap {doc}

    Wraps words at specified line length.

    Argument: number of characters to wrap the text at.
    

## ljust {doc}

    Left-aligns the value in a field of a given width.

    Argument: field size.
    

## rjust {doc}

    Right-aligns the value in a field of a given width.

    Argument: field size.
    

## center {doc}
Centers the value in a field of a given width.

## cut {doc}

    Removes all values of arg from the given string.
    

## escape_filter#decorator:register.filter {lead}
\##################
HTML STRINGS    #
\##################

## escape_filter {doc}

    Marks the value as a string that should be auto-escaped.
    

## escape_filter#with:warnings.catch_warnings()/call:warnings.simplefilter {lead}
Ignore mark_for_escaping deprecation -- this will use
conditional_escape() in Django 2.0.

## force_escape {doc}

    Escapes a string's HTML. This returns a new string containing the escaped
    characters (as opposed to "escape", which marks the content for later
    possible escaping).
    

## linebreaks_filter {doc}

    Replaces line breaks in plain text with appropriate HTML; a single
    newline becomes an HTML line break (``<br />``) and a new line
    followed by a blank line becomes a paragraph break (``</p>``).
    

## linebreaksbr {doc}

    Converts all newlines in a piece of plain text to HTML line breaks
    (``<br />``).
    

## safe {doc}

    Marks the value as a string that should not be auto-escaped.
    

## safeseq {doc}

    A "safe" filter for sequences. Marks each element in the sequence,
    individually, as safe, after converting them to unicode. Returns a list
    with the results.
    

## striptags {doc}
Strips all [X]HTML tags.

## _property_resolver {lead}
\##################
LISTS           #
\##################

## dictsort {doc}

    Takes a list of dicts, returns that list sorted by the property given in
    the argument.
    

## dictsortreversed {doc}

    Takes a list of dicts, returns that list sorted in reverse order by the
    property given in the argument.
    

## first {doc}
Returns the first item in a list.

## join {doc}

    Joins a list with a string, like Python's ``str.join(list)``.
    

## join#try/except:AttributeError {trail}
fail silently but nicely

## last {doc}
Returns the last item in a list

## length {doc}
Returns the length of the value - useful for lists.

## length_is {doc}
Returns a boolean of whether the value's length is the argument.

## random {doc}
Returns a random item from the list.

## slice_filter {doc}

    Returns a slice of the list.

    Uses the same syntax as Python's list slicing; see
    http://www.diveintopython3.net/native-datatypes.html#slicinglists
    for an introduction.
    

## slice_filter#try/except:(ValueError, TypeError)/return {trail}
Fail silently.

## unordered_list {doc}

    Recursively takes a self-nested list and returns an HTML unordered list --
    WITHOUT opening and closing <ul> tags.

    The list is assumed to be in the proper format. For example, if ``var``
    contains: ``['States', ['Kansas', ['Lawrence', 'Topeka'], 'Illinois']]``,
    then ``{{ var|unordered_list }}`` would return::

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
Adds the arg to the value.

## get_digit {doc}

    Given a whole number, returns the requested digit of it, where 1 is the
    right-most digit, 2 is the second-right-most digit, etc. Returns the
    original value for invalid input (if input or argument is not an integer,
    or if argument is less than 1). Otherwise, output is always an integer.
    

## get_digit#try~1/except:ValueError/return {trail}
Fail silently for an invalid argument

## date#decorator:register.filter {lead}
\##################
DATES           #
\##################

## date {doc}
Formats a date according to the given format.

## time {doc}
Formats a time according to the given format.

## timesince_filter {doc}
Formats a date as the time since that date (i.e. "4 days, 6 hours").

## timeuntil_filter {doc}
Formats a date as the time until that date (i.e. "4 days, 6 hours").

## default#decorator:register.filter {lead}
\##################
LOGIC           #
\##################

## default {doc}
If value is unavailable, use given default.

## default_if_none {doc}
If value is None, use given default.

## divisibleby {doc}
Returns True if the value is divisible by the argument.

## yesno {doc}

    Given a string mapping values for true, false and (optionally) None,
    returns one of those strings according to the value:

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

    Formats the value like a 'human-readable' file size (i.e. 13 KB, 4.1 MB,
    102 bytes, etc.).
    

## filesizeformat#if:negative~1/assign:bytes_ {trail}
Allow formatting of negative numbers.

## pluralize {doc}

    Returns a plural suffix if the value is not 1. By default, 's' is used as
    the suffix:

    * If value is 0, vote{{ value|pluralize }} displays "0 votes".
    * If value is 1, vote{{ value|pluralize }} displays "1 vote".
    * If value is 2, vote{{ value|pluralize }} displays "2 votes".

    If an argument is provided, that string is used instead:

    * If value is 0, class{{ value|pluralize:"es" }} displays "0 classes".
    * If value is 1, class{{ value|pluralize:"es" }} displays "1 class".
    * If value is 2, class{{ value|pluralize:"es" }} displays "2 classes".

    If the provided argument contains a comma, the text before the comma is
    used for the singular case and the text after the comma is used for the
    plural case:

    * If value is 0, cand{{ value|pluralize:"y,ies" }} displays "0 candies".
    * If value is 1, cand{{ value|pluralize:"y,ies" }} displays "1 candy".
    * If value is 2, cand{{ value|pluralize:"y,ies" }} displays "2 candies".
    

## pluralize#try/except:ValueError {trail}
Invalid string that's not a number.

## pluralize#try/except:TypeError {trail}
Value isn't a string or a number; maybe it's a list?

## pluralize#try/except:TypeError/try/except:TypeError {trail}
len() of unsized object.

## phone2numeric_filter {doc}
Takes a phone number and converts it in to its numerical equivalent.

## pprint {doc}
A wrapper around pprint.pprint -- for debugging, really.
