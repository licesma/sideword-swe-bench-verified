---
style: plain
---

## <module> {doc}
Symbolic primitives + unicode/ASCII abstraction for pretty.py

## <module>#try {lead}
first, setup unicodedate environment

## U {doc}
unicode character by name or None if not found

## __all__ {lead}
prefix conventions when constructing tables
L   - LATIN     i
G   - GREEK     beta
D   - DIGIT     0
S   - SYMBOL    +

## pretty_use_unicode {doc}
Set whether pretty-printer should use unicode by default

## pretty_use_unicode#if:unicode_warnings {lead}
we know that some letters are not supported in Python 2.X so
ignore those warnings. Remove this when 2.X support is dropped.

## pretty_use_unicode#if:unicode_warnings {post}
------------ end of 2.X warning filtering

## pretty_use_unicode#if:flag and unicode_warnings/call:warnings.warn {lead}
print warnings (if any) on first unicode usage

## pretty_try_use_unicode {doc}
See if unicode output is available and leverage it if possible

## pretty_try_use_unicode#try/call:symbols.extend {lead}
see, if we can represent greek alphabet

## pretty_try_use_unicode#try/assign:symbols~2 {lead}
and atoms

## pretty_try_use_unicode#try/for:s in symbols/if:s is None/return {trail}
common symbols not present!

## pretty_try_use_unicode#try/for:s in symbols/if:encoding is None {lead}
this happens when e.g. stdout is redirected through a pipe, or is
e.g. a cStringIO.StringO

## pretty_try_use_unicode#try/for:s in symbols/if:encoding is None/return {trail}
sys.stdout has no encoding

## pretty_try_use_unicode#try/for:s in symbols/call:s.encode {lead}
try to encode

## xstr {doc}
call str or unicode depending on current mode

## g {lead}
GREEK

## greek_letters#arg:greeks {trail}
make a copy

## <module>#assign:greek_letters[greek_letters.index('lambda')] {lead}
deal with Unicode's funny spelling of lambda

## greek_unicode {lead}
{}  greek letter -> (g,G)

## <module>#assign:greek_unicode['lambda'] {lead}
aliases

## b {lead}
BOLD

## gb {lead}
GREEK BOLD

## greek_bold_letters#arg:greeks {trail}
make a copy, not strictly required here

## <module>#assign:greek_bold_letters[greek_bold_letters.index('lambda')] {lead}
deal with Unicode's funny spelling of lambda

## greek_bold_unicode {lead}
{}  greek letter -> (g,G)

## symb_2txt#key:{} {lead}
non-std

## LSUB {lead}
SUBSCRIPT & SUPERSCRIPT

## sub {trail}
symb -> subscript symbol

## sup {trail}
symb -> superscript symbol

## <module>#for:l in 'aeioruvxhklmnpst' {lead}
latin subscripts

## modifier_dict {lead}
Variable modifiers
TODO: Make brackets adjust to height of contents

## modifier_dict#key:mathring {lead}
Accents

## modifier_dict#key:norm {lead}
\# Faces -- these are here for some compatibility with latex printing
'bold': lambda s: s,
'bm': lambda s: s,
'cal': lambda s: s,
'scr': lambda s: s,
'frak': lambda s: s,
Brackets

## HUP {lead}
VERTICAL OBJECTS

## _xobj_unicode {lead}
{} '('  ->  (extension, start, end, middle) 1-character

## _xobj_unicode#key:( {lead}
vertical symbols
      (( ext, top, bot, mid ), c1)

## _xobj_unicode#key:- {lead}
horizontal objects
'-':   '-',

## _xobj_unicode#key:_/arg:'LOW LINE' {post}
We used to use this, but LOW LINE looks better for roots, as it's a
little lower (i.e., it lines up with the / perfectly.  But perhaps this
one would still be wanted for some cases?
'_':    U('HORIZONTAL SCAN LINE-9'),

## _xobj_unicode#key:/ {lead}
diagonal objects '\' & '/' ?

## _xobj_ascii#key:( {lead}
vertical symbols
      (( ext, top, bot, mid ), c1)

## _xobj_ascii#key:[ {lead}
XXX this looks ugly
  '[':    (( '|', '-', '-' ), '['),
  ']':    (( '|', '-', '-' ), ']'),
XXX not so ugly :(

## _xobj_ascii#key:- {lead}
horizontal objects

## _xobj_ascii#key:/ {lead}
diagonal objects '\' & '/' ?

## xobj {doc}
Construct spatial object of given length.

    return: [] of equal-length strings
    

## xobj#if:_use_unicode {lead}
TODO robustify when no unicodedat available

## xobj#if:not isinstance(vinfo, tuple) {trail}
1 entry

## xobj#if:not isinstance(vinfo, tuple)/else/if:isinstance(vinfo[0], tuple) {trail}
(vlong), c1

## xobj#if:not isinstance(vinfo, tuple)/else/if:isinstance(vinfo[0], tuple)/else {trail}
(vlong), c1

## xobj#if:mid is not None/if:(length % 2) == 0/assign:length {lead}
even height, but we have to print it somehow anyway...
XXX is it ok?

## vobj {doc}
Construct vertical object of a given height

       see: xobj
    

## hobj {doc}
Construct horizontal object of a given width

       see: xobj
    

## root {lead}
RADICAL
n -> symbol

## root#key:2/arg:'SQUARE ROOT' {trail}
U('RADICAL SYMBOL BOTTOM')

## VF {lead}
RATIONAL

## frac {lead}
(p,q) -> symbol

## _xsym {lead}
atom symbols

## xsym {doc}
get symbology for a 'character'

## atoms_table {lead}
SYMBOLS

## atoms_table#key:Exp1 {lead}
class                    how-to-display

## atoms_table#key:NegativeInfinity {trail}
XXX what to do here

## atoms_table#key:ImaginaryUnit {lead}
'ImaginaryUnit':          U('GREEK SMALL LETTER IOTA'),
'ImaginaryUnit':          U('MATHEMATICAL ITALIC SMALL I'),

## pretty_atom {doc}
return pretty representation of an atom

## pretty_atom#if:_use_unicode/else/raise:KeyError {trail}
send it default printer

## pretty_symbol {doc}
return pretty representation of a symbol

## pretty_symbol#param:symb_name {post}
let's split symb_name into symbol + index
UC: beta1
UC: f_beta

## pretty_symbol.pretty_list {lead}
Let's prettify sups/subs. If it fails at one of them, pretty sups/subs are
not used at all.

## pretty_symbol.pretty_list#for:s in l/if:pretty is None/try {trail}
match by separate characters

## pretty_symbol#if:pretty_subs is None {lead}
glue the results into one string

## pretty_symbol#if:pretty_subs is None {trail}
nice formatting of sups/subs did not work

## annotated {doc}

    Return a stylised drawing of the letter ``letter``, together with
    information on how to put annotations (super- and subscripts to the
    left and to the right) on it.

    See pretty.py functions _print_meijerg, _print_hyper on how to use this
    information.
    

## center_accent {doc}

    Returns a string with accent inserted on the middle character. Useful to
    put combining accents on symbol names, including multi-character names.

    Parameters
    ==========

    string : string
        The string to place the accent in.
    accent : string
        The combining accent to insert

    References
    ==========

    .. [1] https://en.wikipedia.org/wiki/Combining_character
    .. [2] https://en.wikipedia.org/wiki/Combining_Diacritical_Marks

    

## center_accent#assign:midpoint {lead}
Accent is placed on the previous character, although it may not always look
like that depending on console
