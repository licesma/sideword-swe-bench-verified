---
style: plain
---

## <module> {doc}

A module for parsing and generating `fontconfig patterns`_.

.. _fontconfig patterns:
   https://www.freedesktop.org/software/fontconfig/fontconfig-user.html


## <module>#import:functools {lead}
This class logically belongs in `matplotlib.font_manager`, but placing it
there would have created cyclical dependency problems, because it also needs
to be available from `matplotlib.rcsetup` (for parsing matplotlibrc files).

## FontconfigPatternParser {doc}

    A simple pyparsing-based parser for `fontconfig patterns`_.

    .. _fontconfig patterns:
       https://www.freedesktop.org/software/fontconfig/fontconfig-user.html
    

## FontconfigPatternParser.parse {doc}

        Parse the given fontconfig *pattern* and return a dictionary
        of key/value pairs useful for initializing a
        `.font_manager.FontProperties` object.
        

## parse_fontconfig_pattern {lead}
`parse_fontconfig_pattern` is a bottleneck during the tests because it is
repeatedly called when the rcParams are reset (to validate the default
fonts).  In practice, the cache size doesn't grow beyond a few dozen entries
during the test suite.

## _escape_val {doc}

    Given a string value or a list of string values, run each value through
    the input escape function to make the values into legal font config
    strings.  The result is returned as a string.
    

## generate_fontconfig_pattern {doc}

    Given a dictionary of key/value pairs, generates a fontconfig
    pattern string.
    

## generate_fontconfig_pattern#assign:family {lead}
Family is added first w/o a keyword

## generate_fontconfig_pattern#for:key in ['style', 'variant', 'weight', 'stretch', 'file', 'size'] {lead}
The other keys are added as key=value

## generate_fontconfig_pattern#for:key in ['style', 'variant', 'weight', 'stretch', 'file', 'size']/if:val is not None and val != [] {lead}
Don't use 'if not val' because 0 is a valid input.
