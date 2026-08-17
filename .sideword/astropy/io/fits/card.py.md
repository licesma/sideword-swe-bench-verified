---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see PYFITS.rst

## KEYWORD_LENGTH {trail}
The max length for FITS-standard keywords

## VALUE_INDICATOR {trail}
The standard FITS value indicator

## HIERARCH_VALUE_INDICATOR {trail}
HIERARCH cards may use a shortened indicator

## Undefined {doc}
Undefined value.

## Undefined.__init__#pass {lead}
This __init__ is required to be here for Sphinx documentation

## Card._keywd_FSC_RE {lead}
String for a FITS standard compliant (FSC) keyword.

## Card._keywd_hierarch_RE {lead}
This will match any printable ASCII character excluding '='

## Card._digits_FSC {lead}
A number sub-string, either an integer or a float in fixed or
scientific notation.  One for FSC and one for non-FSC (NFSC) format:
NFSC allows lower case of DE for exponent, allows space between sign,
digits, exponent sign, and exponents

## Card._number_FSC_RE {lead}
This regex helps delete leading zeros from numbers, otherwise
Python might evaluate them as octal values (this is not-greedy, however,
so it may not strip leading zeros from a float, which is fine)

## Card._strg {lead}
Used in cards using the CONTINUE convention which expect a string
followed by an optional comment

## Card._ascii_text_re {lead}
FSC commentary card string which must contain printable ASCII characters.
Note: \Z matches the end of the string without allowing newlines

## Card._value_FSC_RE {lead}
Checks for a valid value/comment string.  It returns a match object
for a valid value/comment string.
The valu group will return a match if a FITS string, boolean,
number, or complex value is found, otherwise it will return
None, meaning the keyword is undefined.  The comment field will
return a match if the comment separator is found, though the
comment maybe an empty string.

## Card._value_FSC_RE#arg:r'(?P<valu_field> *' r'(?P<valu>' rf'{_strg}|' r'(?P<bool>[FT])|' r'(?P<numr>' + _numr_FSC + r')|' r'(?P<cplx>\( *' r'(?P<real>' + _numr_FSC + r') *, *' r'(?P<imag>' + _numr_FSC + r') *\))' r')? *)' r'(?P<comm_field>' r'(?P<sepr>/ *)' r'(?P<comm>[!-~][ -~]*)?' r')?$' {lead}
 The <strg> regex is not correct for all cases, but
 it comes pretty darn close.  It appears to find the
 end of a string rather well, but will accept
 strings with an odd number of single quotes,
 instead of issuing an error.  The FITS standard
 appears vague on this issue and only states that a
 string should not end with two single quotes,
 whereas it should not end with an even number of
 quotes to be precise.

 Note that a non-greedy match is done for a string,
 since a greedy match will find a single-quote after
 the comment separator resulting in an incorrect
 match.

## Card._rvkc_keyword_name_RE {lead}
regular expression to extract the key and the field specifier from a
string that is being used to index into a card list that contains
record value keyword cards (ex. 'DP1.AXIS.1')

## Card._rvkc_keyword_val_comm_RE {lead}
regular expression to extract the field specifier and value and comment
from the string value of a record value keyword card
(ex "'AXIS.1: 1' / a comment")

## Card._value_indicator {lead}
The default value indicator; may be changed if required by a convention
(namely HIERARCH cards)

## Card.__init__#if:keyword is None and "key" in kwargs {lead}
For backwards compatibility, support the 'key' keyword argument:

## Card._verified {lead}
This attribute is set to False when creating the card from a card
image to ensure that the contents of the image get verified at some
point

## Card._hierarch {lead}
A flag to conveniently mark whether or not this was a valid HIERARCH
card

## Card._invalid {lead}
If the card could not be parsed according the the FITS standard or
any recognized non-standard conventions, this will be True

## Card._rawkeyword {lead}
These are used primarily only by RVKCs

## Card.__init__#if:not ( keyword is not None and value is not None and self._check_if_rvkc(keyword, value) )/if:keyword is not None {lead}
If _check_if_rvkc passes, it will handle setting the keyword and
value

## Card.keyword~1 {doc}
Returns the keyword name parsed from the card image.

## Card.keyword~2 {doc}
Set the key attribute; once set it cannot be modified.

## Card.keyword~2#if:self._keyword is not None/elif:isinstance(keyword, str)/assign:keyword {lead}
Be nice and remove trailing whitespace--some FITS code always
pads keywords out with spaces; leading whitespace, however,
should be strictly disallowed.

## Card.keyword~2#if:self._keyword is not None/elif:isinstance(keyword, str)/if:len(keyword) <= KEYWORD_LENGTH and self._keywd_FSC_RE.match( keyword_upper )/if:keyword_upper == "END" {lead}
For keywords with length > 8 they will be HIERARCH cards,
and can have arbitrary case keywords

## Card.keyword~2#if:self._keyword is not None/elif:isinstance(keyword, str)/if:len(keyword) <= KEYWORD_LENGTH and self._keywd_FSC_RE.match( keyword_upper )/elif:self._keywd_hierarch_RE.match(keyword)/assign:self._hierarch {lead}
In prior versions of PyFITS (*) HIERARCH cards would only be
created if the user-supplied keyword explicitly started with
'HIERARCH '.  Now we will create them automatically for long
keywords, but we still want to support the old behavior too;
the old behavior makes it possible to create HIERARCH cards
that would otherwise be recognized as RVKCs
(*) This has never affected Astropy, because it was changed
before PyFITS was merged into Astropy!

## Card.keyword~2#if:self._keyword is not None/elif:isinstance(keyword, str)/if:len(keyword) <= KEYWORD_LENGTH and self._keywd_FSC_RE.match( keyword_upper )/elif:self._keywd_hierarch_RE.match(keyword)/if:keyword_upper[:9] == "HIERARCH "/assign:keyword {lead}
The user explicitly asked for a HIERARCH card, so don't
bug them about it...

## Card.keyword~2#if:self._keyword is not None/elif:isinstance(keyword, str)/if:len(keyword) <= KEYWORD_LENGTH and self._keywd_FSC_RE.match( keyword_upper )/elif:self._keywd_hierarch_RE.match(keyword)/if:keyword_upper[:9] == "HIERARCH "/else/call:warnings.warn {lead}
We'll gladly create a HIERARCH card, but a warning is
also displayed

## Card.value~1 {doc}
The value associated with the keyword stored in this card.

## Card.value~2#try/except:VerifyError/assign:oldvalue {lead}
probably a parsing error, falling back to the internal _value
which should be None. This may happen while calling _fix_value.

## Card.value~2#if:isinstance(value, (float, np.float32)) and ( np.isnan(value) or np.isinf(value) )/raise:ValueError {lead}
value is checked for both float and np.float32 instances
since np.float32 is not considered a Python float.

## Card.value~2#if:conf.strip_header_whitespace and ( isinstance(oldvalue, str) and isinstance(value, str) )/assign:different {lead}
Ignore extra whitespace when comparing the new value to the old

## Card.rawkeyword {doc}
On record-valued keyword cards this is the name of the standard <= 8
        character FITS keyword that this RVKC is stored in.  Otherwise it is
        the card's normal keyword.
        

## Card.rawvalue {doc}
On record-valued keyword cards this is the raw string value in
        the ``<field-specifier>: <value>`` format stored in the card in order
        to represent a RVKC.  Otherwise it is the card's normal value.
        

## Card.comment~1 {doc}
Get the comment attribute from the card image if not already set.

## Card.comment~2#try/except:VerifyError/assign:oldcomment {lead}
probably a parsing error, falling back to the internal _comment
which should be None.

## Card.field_specifier~1 {doc}

        The field-specifier of record-valued keyword cards; always `None` on
        normal cards.
        

## Card.field_specifier~1#if:self.keyword {lead}
Ensure that the keyword exists and has been parsed--the will set the
internal _field_specifier attribute if this is a RVKC.

## Card.field_specifier~2#if:not field_specifier/elif:field_specifier != self.field_specifier/assign:keyword {lead}
The keyword need also be updated

## Card.image {doc}

        The card "image", that is, the 80 byte character string that represents
        this card in an actual FITS header.
        

## Card.is_blank {doc}

        `True` if the card is completely blank--that is, it has no keyword,
        value, or comment.  It appears in the header as 80 spaces.

        Returns `False` otherwise.
        

## Card.is_blank#if:not self._verified/return {lead}
The card image has not been parsed yet; compare directly with the
string representation of a blank card

## Card.is_blank#return {lead}
If the keyword, value, and comment are all empty (for self.value
explicitly check that it is a string value, since a blank value is
returned as '')

## Card.fromstring {doc}

        Construct a `Card` object from a (raw) string. It will pad the string
        if it is not the length of a card image (80 columns).  If the card
        image is longer than 80 columns, assume it contains ``CONTINUE``
        card(s).
        

## Card.fromstring#if:isinstance(image, bytes)/assign:image {lead}
FITS supports only ASCII, but decode as latin1 and just take all
bytes for now; if it results in mojibake due to e.g. UTF-8
encoded data in a FITS header that's OK because it shouldn't be
there in the first place

## Card.normalize_keyword {doc}

        `classmethod` to convert a keyword value that may contain a
        field-specifier to uppercase.  The effect is to raise the key to
        uppercase and leave the field specifier in its original case.

        Parameters
        ----------
        keyword : or str
            A keyword value or a ``keyword.field-specifier`` value
        

## Card.normalize_keyword#if:len(keyword) <= KEYWORD_LENGTH and cls._keywd_FSC_RE.match(keyword) {lead}
Test first for the most common case: a standard FITS keyword provided
in standard all-caps

## Card.normalize_keyword#assign:match {lead}
Test if this is a record-valued keyword

## Card.normalize_keyword#if:match/elif:len(keyword) > 9 and keyword[:9].upper() == "HIERARCH "/return {lead}
Remove 'HIERARCH' from HIERARCH keywords; this could lead to
ambiguity if there is actually a keyword card containing
"HIERARCH HIERARCH", but shame on you if you do that.

## Card.normalize_keyword#if:match/else/return {lead}
A normal FITS keyword, but provided in non-standard case

## Card._check_if_rvkc {doc}

        Determine whether or not the card is a record-valued keyword card.

        If one argument is given, that argument is treated as a full card image
        and parsed as such.  If two arguments are given, the first is treated
        as the card keyword (including the field-specifier if the card is
        intended as a RVKC), and the second as the card value OR the first value
        can be the base keyword, and the second value the 'field-specifier:
        value' string.

        If the check passes the ._keyword, ._value, and .field_specifier
        keywords are set.

        Examples
        --------
        ::

            self._check_if_rvkc('DP1', 'AXIS.1: 2')
            self._check_if_rvkc('DP1.AXIS.1', 2)
            self._check_if_rvkc('DP1     = AXIS.1: 2')
        

## Card._check_if_rvkc#if:len(args) == 1/elif:len(args) == 2/if:isinstance(value, str) and value.find(": ") > 0 {lead}
Testing for ': ' is a quick way to avoid running the full regular
expression, speeding this up for the majority of cases

## Card._check_if_rvkc_image {doc}

        Implements `Card._check_if_rvkc` for the case of an unparsed card
        image.  If given one argument this is the full intact image.  If given
        two arguments the card has already been split between keyword and
        value+comment at the standard value indicator '= '.
        

## Card._check_if_rvkc_image#if:not rest or rest[0] != "'" or rest.find(": ") < 2 {lead}
This test allows us to skip running the full regular expression for
the majority of cards that do not contain strings or that definitely
do not contain RVKC field-specifiers; it's very much a
micro-optimization but it does make a measurable difference

## Card._init_rvkc {doc}

        Sort of addendum to Card.__init__ to set the appropriate internal
        attributes if the card was determined to be a RVKC.
        

## Card._parse_keyword#if:keyword_upper in self._special_keywords/elif:keyword_upper == "HIERARCH" and self._image[8] == " " and HIERARCH_VALUE_INDICATOR in self._image/assign:self._hierarch {lead}
This is valid HIERARCH card as described by the HIERARCH keyword
convention:
http://fits.gsfc.nasa.gov/registry/hierarch_keyword.html

## Card._parse_keyword#if:keyword_upper in self._special_keywords/else/if:0 <= val_ind_idx <= KEYWORD_LENGTH/if:val_ind_idx < KEYWORD_LENGTH {lead}
The value indicator should appear in byte 8, but we are
flexible and allow this to be fixed

## Card._parse_keyword#if:keyword_upper in self._special_keywords/else/if:0 <= val_ind_idx <= KEYWORD_LENGTH/if:self._check_if_rvkc_image(keyword, rest) {lead}
So far this looks like a standard FITS keyword; check whether
the value represents a RVKC; if so then we pass things off to
the RVKC parser

## Card._parse_value {doc}
Extract the keyword value from the card image.

## Card._parse_value#if:self.keyword.upper() in self._commentary_keywords or self._invalid {lead}
for commentary cards, no need to parse further
Likewise for invalid cards

## Card._parse_value#if:m.group("bool") is not None/elif:m.group("numr") is not None/assign:numr {lead}
 Check for numbers with leading 0s.

## Card._parse_value#if:m.group("bool") is not None/elif:m.group("cplx") is not None/assign:real {lead}
 Check for numbers with leading 0s.

## Card._parse_comment {doc}
Extract the keyword value from the card image.

## Card._parse_comment#if:self.keyword in Card._commentary_keywords or self._invalid {lead}
for commentary cards, no need to parse further
likewise for invalid/unparsable cards

## Card._parse_comment#if:m is not None/if:m.group("comm") {lead}
Don't combine this if statement with the one above, because
we only want the elif case to run if this was not a valid
card at all

## Card._parse_comment#if:m is not None/elif:"/" in valuecomment/assign:comment {lead}
The value in this FITS file was not in a valid/known format.  In
this case the best we can do is guess that everything after the
first / was meant to be the comment

## Card._split {doc}

        Split the card image between the keyword and the rest of the card.
        

## Card._split#if:self._image is not None/assign:image {lead}
If we already have a card image, don't try to rebuild a new card
image, which self.image would do

## Card._split#if:len(self._image) > self.length {lead}
Split cards with CONTINUE cards or commentary keywords with long
values

## Card._split#if:len(self._image) > self.length/for:card in self._itersubcards()/assign:m {lead}
Should match a string followed by a comment; if not it
might be an invalid Card, so we just take it verbatim

## Card._split#if:len(self._image) > self.length/if:keyword in self._commentary_keywords/else/assign:valuecomment {lead}
CONTINUE card

## Card._split#if:self.keyword in self._special_keywords/else/if:delim_index is None {lead}
The equal sign may not be any higher than column 10; anything
past that must be considered part of the card value

## Card._fix_value {doc}
Fix the card image for fixable non-standard compliance.

## Card._fix_value#if:m is None {lead}
for the unparsable case

## Card._fix_value#assign:self._modified {lead}
The value itself has not been modified, but its serialized
representation (as stored in self._valuestring) has been changed, so
still set this card as having been modified (see ticket #137)

## Card._format_value#assign:float_types {lead}
value string

## Card._format_value#assign:value~1 {lead}
Force the value to be parsed out first

## Card._format_value#assign:value~2 {lead}
But work with the underlying raw value instead (to preserve
whitespace, for now...)

## Card._format_value#if:self.keyword in self._commentary_keywords/assign:value {lead}
The value of a commentary card must be just a raw unprocessed
string

## Card._format_value#if:self.keyword in self._commentary_keywords/elif:self._valuestring and not self._valuemodified and isinstance(self.value, float_types)/assign:value {lead}
Keep the existing formatting for float/complex numbers

## Card._format_value#if:not self.field_specifier and len(self.keyword) > KEYWORD_LENGTH {lead}
For HIERARCH cards the value should be shortened to conserve space

## Card._format_image#assign:delimiter {lead}
equal sign string
by default use the standard value indicator even for HIERARCH cards;
later we may abbreviate it if necessary

## Card._format_image#assign:output {lead}
put all parts together

## Card._format_image#assign:keywordvalue_length {lead}
For HIERARCH cards we can save a bit of space if necessary by
removing the space between the keyword and the equals sign; I'm
guessing this is part of the HIEARCH card specification

## Card._format_image#if:keywordvalue_length > self.length and keyword.startswith("HIERARCH")/if:keywordvalue_length == self.length + 1 and keyword[-1] == " "/else/raise:ValueError {lead}
I guess the HIERARCH card spec is incompatible with CONTINUE
cards

## Card._format_image#if:len(output) <= self.length/else/if:isinstance(self.value, str) and len(value) > (self.length - 10) {lead}
longstring case (CONTINUE card)
try not to use CONTINUE if the string value can fit in one line.
Instead, just truncate the comment

## Card._format_long_image {doc}

        Break up long string value/comment into ``CONTINUE`` cards.
        This is a primitive implementation: it will put the value
        string in one block and the comment string in another.  Also,
        it does not break at the blank space between words.  So it may
        not look pretty.
        

## Card._format_long_image#assign:value {lead}
do the value string

## Card._format_long_image#for:idx, word in enumerate(words)/if:not self.comment and idx == len(words) - 1 {lead}
If this is the final CONTINUE remove the '&'

## Card._format_long_image#assign:comment_format {lead}
do the comment string

## Card._format_long_image#if:self.comment/for:idx, word in enumerate(words)/if:idx == len(words) - 1 {lead}
If this is the final CONTINUE remove the '&'

## Card._format_long_commentary_image {doc}

        If a commentary card's value is too long to fit on a single card, this
        will render the card as multiple consecutive commentary card of the
        same type.
        

## Card._verify#if:self._invalid {lead}
Don't try to verify cards that already don't meet any recognizable
standard

## Card._verify#if:self.keyword not in self._commentary_keywords and ( self._image and self._image[:9].upper() != "HIERARCH " and self._image.find("=") != 8 ) {lead}
verify the equal sign position

## Card._verify#if:(self._image and self._image[:8].upper() == "HIERARCH") or self._hierarch {lead}
verify the key, it is never fixable
always fix silently the case where "=" is before column 9,
since there is no way to communicate back to the _keys.

## Card._verify#if:(self._image and self._image[:8].upper() == "HIERARCH") or self._hierarch/else/if:self._image/assign:keyword {lead}
PyFITS will auto-uppercase any standard keyword, so lowercase
keywords can only occur if they came from the wild

## Card._verify#if:(self._image and self._image[:8].upper() == "HIERARCH") or self._hierarch/else/if:self._image/if:keyword != keyword.upper()/call:errs.append {lead}
Keyword should be uppercase unless it's a HIERARCH card

## Card._verify#assign:keyword, valuecomment {lead}
verify the value, it may be fixable

## Card._verify#if:self.keyword in self._commentary_keywords/if:not self._ascii_text_re.match(valuecomment) {lead}
For commentary keywords all that needs to be ensured is that it
contains only printable ASCII characters

## Card._verify#if:self.keyword in self._commentary_keywords/else/if:not self._valuemodified/if:m is None {lead}
If the value of a card was replaced before the card was ever
even verified, the new value can be considered valid, so we
don't bother verifying the old value.  See
https://github.com/astropy/astropy/issues/5408

## Card._verify#assign:m {lead}
verify the comment (string), it is never fixable

## Card._itersubcards {doc}

        If the card image is greater than 80 characters, it should consist of a
        normal card followed by one or more CONTINUE card.  This method returns
        the subcards that make up this logical card.

        This can also support the case where a HISTORY or COMMENT card has a
        long value that is stored internally as multiple concatenated card
        images.
        

## _int_or_float {doc}

    Converts an a string to an int if possible, or to a float.

    If the string is neither a string or a float a value error is raised.
    

## _int_or_float#if:isinstance(s, float)/return {lead}
Already a float so just pass through

## _format_value {doc}

    Converts a card value to its appropriate string representation as
    defined by the FITS format.
    

## _format_value#if:isinstance(value, str) {lead}
string value should occupies at least 8 columns, unless it is
a null string

## _format_value#if:isinstance(value, str)/elif:isinstance(value, (bool, np.bool_)) {lead}
must be before int checking since bool is also int

## _format_value#if:isinstance(value, str)/elif:isinstance(value, (bool, np.bool_))/return {trail}
T or F

## _format_float {doc}
Format a floating number to make sure it is at most 20 characters.

## _format_float#if:(str_len := len(value_str)) > 20 {lead}
Limit the value string to at most 20 characters.

## _format_float#if:(str_len := len(value_str)) > 20/if:idx < 0/assign:value_str {lead}
No scientific notation, truncate decimal places

## _format_float#if:(str_len := len(value_str)) > 20/if:idx < 0/else/assign:value_str {lead}
Scientific notation, truncate significand (mantissa)

## _pad {doc}
Pad blank space to the input string to be multiple of 80.

## _pad#if:_len == Card.length/else {lead}
minimum length is 80
