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

## _make_fontconfig_parser#decorator:lru_cache {trail}
The parser instance is a singleton.

## _make_fontconfig_parser#assign:prop {lead}
replace trailing `| name` by oneOf(_CONSTANTS) in mpl 3.9.

## parse_fontconfig_pattern#decorator:lru_cache {lead}
`parse_fontconfig_pattern` is a bottleneck during the tests because it is
repeatedly called when the rcParams are reset (to validate the default
fonts).  In practice, the cache size doesn't grow beyond a few dozen entries
during the test suite.

## parse_fontconfig_pattern {doc}

    Parse a fontconfig *pattern* into a dict that can initialize a
    `.font_manager.FontProperties` object.
    

## parse_fontconfig_pattern#try/except:ParseException/raise:ValueError {lead}
explain becomes a plain method on pyparsing 3 (err.explain(0)).

## generate_fontconfig_pattern {doc}
Convert a `.FontProperties` to a fontconfig pattern string.

## generate_fontconfig_pattern#return {lead}
Families is given first without a leading keyword.  Other entries (which
are necessarily scalar) are given as key=value, skipping Nones.
