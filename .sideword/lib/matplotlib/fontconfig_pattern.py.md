---
style: plain
---

## <module> {doc}

A module for parsing and generating `fontconfig patterns`_.

.. _fontconfig patterns:
   https://www.freedesktop.org/software/fontconfig/fontconfig-user.html


## <module> {lead}
This class is defined here because it must be available in:
  - The old-style config framework (:file:`rcsetup.py`)
  - The font manager (:file:`font_manager.py`)

## <module>#import:functools {lead}
It probably logically belongs in :file:`font_manager.py`, but placing it
there would have created cyclical dependency problems.

## FontconfigPatternParser {doc}

    A simple pyparsing-based parser for `fontconfig patterns`_.

    .. _fontconfig patterns:
       https://www.freedesktop.org/software/fontconfig/fontconfig-user.html
    

## FontconfigPatternParser.parse {doc}

        Parse the given fontconfig *pattern* and return a dictionary
        of key/value pairs useful for initializing a
        :class:`font_manager.FontProperties` object.
        

## parse_fontconfig_pattern {lead}
`parse_fontconfig_pattern` is a bottleneck during the tests because it is
repeatedly called when the rcParams are reset (to validate the default
fonts).  In practice, the cache size doesn't grow beyond a few dozen entries
during the test suite.

## generate_fontconfig_pattern {doc}

    Given a dictionary of key/value pairs, generates a fontconfig
    pattern string.
    
