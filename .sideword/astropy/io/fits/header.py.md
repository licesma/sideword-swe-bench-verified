---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see PYFITS.rst

## BLOCK_SIZE {trail}
the FITS block size

## HEADER_END_RE {lead}
This regular expression can match a *valid* END card which just consists of
the string 'END' followed by all spaces, or an *invalid* end card which
consists of END, followed by any character that is *not* a valid character
for a valid FITS keyword (that is, this is not a keyword like 'ENDER' which
starts with 'END' but is not 'END'), followed by any arbitrary bytes.  An
invalid end card may also consist of just 'END' with no trailing bytes.

## VALID_HEADER_CHARS {lead}
According to the FITS standard the only characters that may appear in a
header record are the restricted ASCII chars from 0x20 through 0x7E.

## Header.__init__ {doc}

        Construct a `Header` from an iterable and/or text file.

        Parameters
        ----------
        cards : list of `Card`, optional
            The cards to initialize the header with. Also allowed are other
            `Header` (or `dict`-like) objects.

            .. versionchanged:: 1.2
                Allowed ``cards`` to be a `dict`-like object.

        copy : bool, optional

            If ``True`` copies the ``cards`` if they were another `Header`
            instance.
            Default is ``False``.

            .. versionadded:: 1.3
        

## Header.__contains__#if:keyword in self._keyword_indices or keyword in self._rvkc_indices/return {lead}
For the most common case (single, standard form keyword lookup)
this will work and is an O(1) check.  If it fails that doesn't
guarantee absence, just that we have to perform the full set of
checks in self._cardindex

## Header.__getitem__#if:isinstance(key, slice)/elif:isinstance(key, str)/if:key.upper() in Card._commentary_keywords/return {lead}
Special case for commentary cards

## Header.__getitem__#if:card.field_specifier is not None and keyword == card.rawkeyword/return {lead}
This is RVKC; if only the top-level keyword was specified return
the raw value, not the parsed out float value

## Header.__setitem__#if:card/else/call:self._update {lead}
If we get an IndexError that should be raised; we don't allow
assignment to non-existing indices

## Header.__delitem__#if:isinstance(key, slice) or self._haswildcard(key)/if:isinstance(key, slice) {lead}
This is very inefficient but it's not a commonly used feature.
If someone out there complains that they make heavy use of slice
deletions and it's too slow, well, we can worry about it then
[the solution is not too complicated--it would be wait 'til all
the cards are deleted before updating _keyword_indices rather
than updating it once for each card that gets deleted]

## Header.__delitem__#if:isinstance(key, slice) or self._haswildcard(key)/if:isinstance(key, slice)/if:key.step and key.step < 0 {lead}
If the slice step is backwards we want to reverse it, because
it will be reversed in a few lines...

## Header.__delitem__#if:isinstance(key, slice) or self._haswildcard(key)/elif:isinstance(key, str)/assign:key {lead}
delete ALL cards with the same keyword name

## Header.__delitem__#if:isinstance(key, slice) or self._haswildcard(key)/elif:isinstance(key, str)/if:key not in indices/raise:KeyError {lead}
if keyword is not present raise KeyError.
To delete keyword without caring if they were present,
Header.remove(Keyword) can be used with optional argument ignore_missing as True

## Header.__delitem__#if:isinstance(key, slice) or self._haswildcard(key)/elif:isinstance(key, str)/for:idx in reversed(indices[key])/del:self[idx] {lead}
Have to copy the indices list since it will be modified below

## Header.__delitem__#if:card.field_specifier is not None {lead}
Also update RVKC indices if necessary :/

## Header.__delitem__#call:self._updateindices {lead}
We also need to update all other indices

## Header.__eq__ {doc}

        Two Headers are equal only if they have the exact same string
        representation.
        

## Header.cards {doc}

        The underlying physical cards that make up this Header; it can be
        looked at, but it should not be modified directly.
        

## Header._modified~1 {doc}

        Whether or not the header has been modified; this is a property so that
        it can also check each card for modifications--cards may have been
        modified directly without the header containing it otherwise knowing.
        

## Header._modified~1#if:modified_cards/assign:self.__dict__['_modified'] {lead}
If any cards were modified then by definition the header was
modified

## Header.fromstring#assign:require_full_cardlength {lead}
If the card separator contains characters that may validly appear in
a card, the only way to unambiguously distinguish between cards is to
require that they be Card.length long.  However, if the separator
contains non-valid characters (namely \n) the cards may be split
immediately at the separator

## Header.fromstring#if:isinstance(data, bytes)/assign:CONTINUE {lead}
FITS supports only ASCII, but decode as latin1 and just take all
bytes for now; if it results in mojibake due to e.g. UTF-8
encoded data in a FITS header that's OK because it shouldn't be
there in the first place--accepting it here still gives us the
opportunity to display warnings later during validation

## Header.fromstring#assign:idx {lead}
Split the header into individual cards

## Header.fromstring#if:image {lead}
Add the last image that was found before the end, if any

## Header.fromfile {doc}

        Similar to :meth:`Header.fromstring`, but reads the header string from
        a given file-like object or filename.

        Parameters
        ----------
        fileobj : str, file-like
            A filename or an open file-like object from which a FITS header is
            to be read.  For open file handles the file pointer must be at the
            beginning of the header.

        sep : str, optional
            The string separating cards from each other, such as a newline.  By
            default there is no card separator (as is the case in a raw FITS
            file).

        endcard : bool, optional
            If True (the default) the header must end with an END card in order
            to be considered valid.  If an END card is not found an
            `OSError` is raised.

        padding : bool, optional
            If True (the default) the header will be required to be padded out
            to a multiple of 2880, the FITS header block size.  Otherwise any
            padding, or lack thereof, is ignored.

        Returns
        -------
        `Header`
            A new `Header` instance.
        

## Header.fromfile#if:isinstance(fileobj, path_like)/if:sep {lead}
If sep is non-empty we are trying to read a header printed to a
text file, so open in text mode by default to support newline
handling; if a binary-mode file object is passed in, the user is
then on their own w.r.t. newline handling.

Otherwise assume we are reading from an actual FITS file and open
in binary mode.

## Header._from_blocks {doc}

        The meat of `Header.fromfile`; in a separate method so that
        `Header.fromfile` itself is just responsible for wrapping file
        handling.  Also used by `_BaseHDU.fromstring`.

        ``block_iter`` should be a callable which, given a block size n
        (typically 2880 bytes as used by the FITS standard) returns an iterator
        of byte strings of that block size.

        ``is_binary`` specifies whether the returned blocks are bytes or text

        Returns both the entire header *string*, and the `Header` object
        returned by Header.fromstring on that string.
        

## Header._from_blocks#try {lead}
Read the first header block.

## Header._from_blocks#if:not is_binary/assign:block {lead}
TODO: There needs to be error handling at *this* level for
non-ASCII characters; maybe at this stage decoding latin-1 might
be safer

## Header._from_blocks#while:True {lead}
continue reading header blocks until END card or EOF is reached

## Header._from_blocks#while:True/assign:end_found, block {lead}
find the END card

## Header._from_blocks#if:not end_found and is_eof and endcard/raise:OSError {lead}
TODO: Pass this error to validation framework as an ERROR,
rather than raising an exception

## Header._find_end_card {doc}

        Utility method to search a header block for the END card and handle
        invalid END cards.

        This method can also returned a modified copy of the input header block
        in case an invalid end card needs to be sanitized.
        

## Header._find_end_card#for:mo in HEADER_END_RE.finditer(block)/if:mo.start() % card_len != 0 {lead}
Ensure the END card was found, and it started on the
boundary of a new card (see ticket #142)

## Header._find_end_card#for:mo in HEADER_END_RE.finditer(block)/if:mo.group('invalid') {lead}
This must be the last header block, otherwise the
file is malformatted

## Header._find_end_card#for:mo in HEADER_END_RE.finditer(block)/if:mo.group('invalid')/if:trailing/call:warnings.warn {lead}
TODO: Pass this warning up to the validation framework

## Header._find_end_card#for:mo in HEADER_END_RE.finditer(block)/if:mo.group('invalid')/if:trailing/else/call:warnings.warn {lead}
TODO: Pass this warning up to the validation framework

## Header._find_end_card#for:mo in HEADER_END_RE.finditer(block)/if:mo.group('invalid')/assign:block {lead}
Sanitize out invalid END card now that the appropriate
warnings have been issued

## Header.tostring {doc}

        Returns a string representation of the header.

        By default this uses no separator between cards, adds the END card, and
        pads the string with spaces to the next multiple of 2880 bytes.  That
        is, it returns the header exactly as it would appear in a FITS file.

        Parameters
        ----------
        sep : str, optional
            The character or string with which to separate cards.  By default
            there is no separator, but one could use ``'\\n'``, for example, to
            separate each card with a new line

        endcard : bool, optional
            If True (default) adds the END card to the end of the header
            string

        padding : bool, optional
            If True (default) pads the string with spaces out to the next
            multiple of 2880 characters

        Returns
        -------
        str
            A string representing a FITS header.
        

## Header.tostring#for:card in self._cards/while:s {lead}
Cards with CONTINUE cards may be longer than 80 chars; so break
them into multiple lines

## Header.tofile {doc}

        Writes the header to file or file-like object.

        By default this writes the header exactly as it would be written to a
        FITS file, with the END card included and padding to the next multiple
        of 2880 bytes.  However, aspects of this may be controlled.

        Parameters
        ----------
        fileobj : path-like or file-like, optional
            Either the pathname of a file, or an open file handle or file-like
            object.

        sep : str, optional
            The character or string with which to separate cards.  By default
            there is no separator, but one could use ``'\\n'``, for example, to
            separate each card with a new line

        endcard : bool, optional
            If `True` (default) adds the END card to the end of the header
            string

        padding : bool, optional
            If `True` (default) pads the string with spaces out to the next
            multiple of 2880 characters

        overwrite : bool, optional
            If ``True``, overwrite the output file if it exists. Raises an
            ``OSError`` if ``False`` and the output file exists. Default is
            ``False``.
        

## Header.clear {doc}

        Remove all cards from the header.
        

## Header.copy {doc}

        Make a copy of the :class:`Header`.

        .. versionchanged:: 1.3
            `copy.copy` and `copy.deepcopy` on a `Header` will call this
            method.

        Parameters
        ----------
        strip : bool, optional
            If `True`, strip any headers that are specific to one of the
            standard HDU types, so that this header can be used in a different
            HDU.

        Returns
        -------
        `Header`
            A new :class:`Header` instance.
        

## Header.fromkeys {doc}

        Similar to :meth:`dict.fromkeys`--creates a new `Header` from an
        iterable of keywords and an optional default value.

        This method is not likely to be particularly useful for creating real
        world FITS headers, but it is useful for testing.

        Parameters
        ----------
        iterable
            Any iterable that returns strings representing FITS keywords.

        value : optional
            A default value to assign to each keyword; must be a valid type for
            FITS keywords.

        Returns
        -------
        `Header`
            A new `Header` instance.
        

## Header.get {doc}

        Similar to :meth:`dict.get`--returns the value associated with keyword
        in the header, or a default value if the keyword is not found.

        Parameters
        ----------
        key : str
            A keyword that may or may not be in the header.

        default : optional
            A default value to return if the keyword is not found in the
            header.

        Returns
        -------
        value: str, number, complex, bool, or ``astropy.io.fits.card.Undefined``
            The value associated with the given keyword, or the default value
            if the keyword is not in the header.
        

## Header.set#if:len(keyword) <= KEYWORD_LENGTH and Card._keywd_FSC_RE.match(keyword) and keyword not in self._keyword_indices {lead}
Create a temporary card that looks like the one being set; if the
temporary card turns out to be a RVKC this will make it easier to
deal with the idiosyncrasies thereof
Don't try to make a temporary card though if they keyword looks like
it might be a HIERARCH card or is otherwise invalid--this step is
only for validating RVKCs.

## Header.items {doc}
Like :meth:`dict.items`.

## Header.keys {doc}

        Like :meth:`dict.keys`--iterating directly over the `Header`
        instance has the same behavior.
        

## Header.values {doc}
Like :meth:`dict.values`.

## Header.pop {doc}

        Works like :meth:`list.pop` if no arguments or an index argument are
        supplied; otherwise works like :meth:`dict.pop`.
        

## Header.popitem {doc}
Similar to :meth:`dict.popitem`.

## Header.setdefault {doc}
Similar to :meth:`dict.setdefault`.

## Header.append {doc}

        Appends a new keyword+value card to the end of the Header, similar
        to `list.append`.

        By default if the last cards in the Header have commentary keywords,
        this will append the new keyword before the commentary (unless the new
        keyword is also commentary).

        Also differs from `list.append` in that it can be called with no
        arguments: In this case a blank card is appended to the end of the
        Header.  In the case all the keyword arguments are ignored.

        Parameters
        ----------
        card : str, tuple
            A keyword or a (keyword, value, [comment]) tuple representing a
            single header card; the comment is optional in which case a
            2-tuple may be used

        useblanks : bool, optional
            If there are blank cards at the end of the Header, replace the
            first blank card so that the total number of cards in the Header
            does not increase.  Otherwise preserve the number of blank cards.

        bottom : bool, optional
            If True, instead of appending after the last non-commentary card,
            append after the last non-blank card.

        end : bool, optional
            If True, ignore the useblanks and bottom options, and append at the
            very end of the Header.

        

## Header.append#if:not end and card.is_blank/assign:end {lead}
Blank cards should always just be appended to the end

## Header.append#if:not end/if:not bottom and card.keyword in Card._commentary_keywords {lead}
If the appended card was a commentary card, and it was appended
before existing cards with the same keyword, the indices for
cards with that keyword may have changed

## Header.append#if:not end/if:useblanks and self._countblanks() {lead}
Finally, if useblanks, delete a blank cards from the end

## Header.append#if:not end/if:useblanks and self._countblanks()/call:self._useblanks {lead}
Don't do this unless there is at least one blanks at the end
of the header; we need to convert the card to its string
image to see how long it is.  In the vast majority of cases
this will just be 80 (Card.length) but it may be longer for
CONTINUE cards

## Header.extend {doc}

        Appends multiple keyword+value cards to the end of the header, similar
        to `list.extend`.

        Parameters
        ----------
        cards : iterable
            An iterable of (keyword, value, [comment]) tuples; see
            `Header.append`.

        strip : bool, optional
            Remove any keywords that have meaning only to specific types of
            HDUs, so that only more general keywords are added from extension
            Header or Card list (default: `True`).

        unique : bool, optional
            If `True`, ensures that no duplicate keywords are appended;
            keywords already in this header are simply discarded.  The
            exception is commentary keywords (COMMENT, HISTORY, etc.): they are
            only treated as duplicates if their values match.

        update : bool, optional
            If `True`, update the current header with the values and comments
            from duplicate keywords in the input header.  This supersedes the
            ``unique`` argument.  Commentary keywords are treated the same as
            if ``unique=True``.

        update_first : bool, optional
            If the first keyword in the header is 'SIMPLE', and the first
            keyword in the input header is 'XTENSION', the 'SIMPLE' keyword is
            replaced by the 'XTENSION' keyword.  Likewise if the first keyword
            in the header is 'XTENSION' and the first keyword in the input
            header is 'SIMPLE', the 'XTENSION' keyword is replaced by the
            'SIMPLE' keyword.  This behavior is otherwise dumb as to whether or
            not the resulting header is a valid primary or extension header.
            This is mostly provided to support backwards compatibility with the
            old ``Header.fromTxtFile`` method, and only applies if
            ``update=True``.

        useblanks, bottom, end : bool, optional
            These arguments are passed to :meth:`Header.append` while appending
            new cards to the header.
        

## Header.extend#assign:extend_cards {lead}
We don't immediately modify the header, because first we need to sift
out any duplicates in the new header prior to adding them to the
existing header, but while *allowing* duplicates from the header
being extended from (see ticket #156)

## Header.extend#for:idx, card in enumerate(temp.cards)/if:keyword not in Card._commentary_keywords/if:unique and not update and keyword in self/elif:update/if:idx == 0 and update_first/if:(keyword == 'SIMPLE' and first == 'XTENSION') or (keyword == 'XTENSION' and first == 'SIMPLE') {lead}
Dumbly update the first keyword to either SIMPLE or
XTENSION as the case may be, as was in the case in
Header.fromTxtFile

## Header.count {doc}

        Returns the count of the given keyword in the header, similar to
        `list.count` if the Header object is treated as a list of keywords.

        Parameters
        ----------
        keyword : str
            The keyword to count instances of in the header

        

## Header.count#if:keyword not in self._keyword_indices {lead}
We have to look before we leap, since otherwise _keyword_indices,
being a defaultdict, will create an entry for the nonexistent keyword

## Header.index {doc}

        Returns the index if the first instance of the given keyword in the
        header, similar to `list.index` if the Header object is treated as a
        list of keywords.

        Parameters
        ----------
        keyword : str
            The keyword to look up in the list of all keywords in the header

        start : int, optional
            The lower bound for the index

        stop : int, optional
            The upper bound for the index

        

## Header.insert {doc}

        Inserts a new keyword+value card into the Header at a given location,
        similar to `list.insert`.

        Parameters
        ----------
        key : int, str, or tuple
            The index into the list of header keywords before which the
            new keyword should be inserted, or the name of a keyword before
            which the new keyword should be inserted.  Can also accept a
            (keyword, index) tuple for inserting around duplicate keywords.

        card : str, tuple
            A keyword or a (keyword, value, [comment]) tuple; see
            `Header.append`

        useblanks : bool, optional
            If there are blank cards at the end of the Header, replace the
            first blank card so that the total number of cards in the Header
            does not increase.  Otherwise preserve the number of blank cards.

        after : bool, optional
            If set to `True`, insert *after* the specified index or keyword,
            rather than before it.  Defaults to `False`.
        

## Header.insert#if:not isinstance(key, numbers.Integral)/assign:idx {lead}
Don't pass through ints to _cardindex because it will not take
kindly to indices outside the existing number of cards in the
header, which insert needs to be able to support (for example
when inserting into empty headers)

## Header.insert#if:idx >= len(self._cards)/call:self.append {lead}
This is just an append (Though it must be an append absolutely to
the bottom, ignoring blanks, etc.--the point of the insert method
is that you get exactly what you asked for with no surprises)

## Header.insert#if:idx < 0 {lead}
If idx was < 0, determine the actual index according to the rules
used by list.insert()

## Header.insert#call:self._updateindices {lead}
All the keyword indices above the insertion point must be updated

## Header.insert#if:count > 1/if:keyword not in Card._commentary_keywords {lead}
There were already keywords with this same name

## Header.insert#if:card.field_specifier is not None/assign:rvkc_indices {lead}
Update the index of RVKC as well

## Header.remove {doc}

        Removes the first instance of the given keyword from the header similar
        to `list.remove` if the Header object is treated as a list of keywords.

        Parameters
        ----------
        keyword : str
            The keyword of which to remove the first instance in the header.

        ignore_missing : bool, optional
            When True, ignores missing keywords.  Otherwise, if the keyword
            is not present in the header a KeyError is raised.

        remove_all : bool, optional
            When True, all instances of keyword will be removed.
            Otherwise only the first instance of the given keyword is removed.

        

## Header.rename_keyword {doc}

        Rename a card's keyword in the header.

        Parameters
        ----------
        oldkeyword : str or int
            Old keyword or card index

        newkeyword : str
            New keyword

        force : bool, optional
            When `True`, if the new keyword already exists in the header, force
            the creation of a duplicate keyword. Otherwise a
            `ValueError` is raised.
        

## Header.add_history {doc}

        Add a ``HISTORY`` card.

        Parameters
        ----------
        value : str
            History text to be added.

        before : str or int, optional
            Same as in `Header.update`

        after : str or int, optional
            Same as in `Header.update`
        

## Header.add_comment {doc}

        Add a ``COMMENT`` card.

        Parameters
        ----------
        value : str
            Text to be added.

        before : str or int, optional
            Same as in `Header.update`

        after : str or int, optional
            Same as in `Header.update`
        

## Header.add_blank {doc}

        Add a blank card.

        Parameters
        ----------
        value : str, optional
            Text to be added.

        before : str or int, optional
            Same as in `Header.update`

        after : str or int, optional
            Same as in `Header.update`
        

## Header.strip {doc}

        Strip cards specific to a certain kind of header.

        Strip cards like ``SIMPLE``, ``BITPIX``, etc. so the rest of
        the header can be used to reconstruct another kind of header.
        

## Header.strip#assign:naxis {lead}
TODO: Previously this only deleted some cards specific to an HDU if
_hdutype matched that type.  But it seemed simple enough to just
delete all desired cards anyways, and just ignore the KeyErrors if
they don't exist.
However, it might be desirable to make this extendable somehow--have
a way for HDU classes to specify some headers that are specific only
to that type, and should be removed otherwise.

## Header.data_size {doc}

        Return the size (in bytes) of the data portion following the `Header`.
        

## Header.data_size_padded {doc}

        Return the size (in bytes) of the data portion following the `Header`
        including padding.
        

## Header._update {doc}

        The real update code.  If keyword already exists, its value and/or
        comment will be updated.  Otherwise a new card will be appended.

        This will not create a duplicate keyword except in the case of
        commentary cards.  The only other way to force creation of a duplicate
        is to use the insert(), append(), or extend() methods.
        

## Header._update#assign:keyword {lead}
Lookups for existing/known keywords are case-insensitive

## Header._update#if:keyword not in Card._commentary_keywords and keyword in self._keyword_indices/assign:idx {lead}
Easy; just update the value/comment

## Header._update#if:keyword not in Card._commentary_keywords and keyword in self._keyword_indices/if:comment is not None/assign:existing_card.comment {lead}
'' should be used to explicitly blank a comment

## Header._update#if:keyword not in Card._commentary_keywords and keyword in self._keyword_indices/elif:keyword in Card._commentary_keywords/if:keyword in self._keyword_indices/assign:idx {lead}
Append after the last keyword of the same type

## Header._update#if:keyword not in Card._commentary_keywords and keyword in self._keyword_indices/else/call:self.append {lead}
A new keyword! self.append() will handle updating _modified

## Header._cardindex {doc}
Returns an index into the ._cards list given a valid lookup key.

## Header._cardindex#if:isinstance(key, str) {lead}
This used to just set key = (key, 0) and then go on to act as if the
user passed in a tuple, but it's much more common to just be given a
string as the key, so optimize more for that case

## Header._cardindex#if:isinstance(key, str)/elif:isinstance(key, numbers.Integral)/if:key < 0 {lead}
If < 0, determine the actual index

## Header._cardindex#assign:indices {lead}
Returns the index into _cards for the n-th card with the given
keyword (where n is 0-based)

## Header._cardindex#if:keyword and not indices/if:len(keyword) > KEYWORD_LENGTH or '.' in keyword/else/assign:indices {lead}
Maybe it's a RVKC?

## Header._keyword_from_index {doc}

        Given an integer index, return the (keyword, repeat) tuple that index
        refers to.  For most keywords the repeat will always be zero, but it
        may be greater than zero for keywords that are duplicated (especially
        commentary keywords).

        In a sense this is the inverse of self.index, except that it also
        supports duplicates.
        

## Header._relativeinsert {doc}

        Inserts a new card before or after an existing card; used to
        implement support for the legacy before/after keyword arguments to
        Header.update().

        If replace=True, move an existing card with the same keyword.
        

## Header._relativeinsert#if:replace/assign:old_idx {lead}
The card presumably already exists somewhere in the header.
Check whether or not we actually have to move it; if it does need
to be moved we just delete it and then it will be reinserted
below

## Header._relativeinsert#if:replace/if:insertion_idx >= len(self._cards) and old_idx == len(self._cards) - 1/return {lead}
The card would be appended to the end, but it's already at
the end

## Header._relativeinsert#assign:idx {lead}
Even if replace=True, the insertion idx may have changed since the
old card was deleted

## Header._updateindices {doc}

        For all cards with index above idx, increment or decrement its index
        value in the keyword_indices dict.
        

## Header._updateindices#if:idx > len(self._cards)/return {lead}
Save us some effort

## Header._countblanks {doc}
Returns the number of blank cards at the end of the Header.

## Header._haswildcard {doc}
Return `True` if the input keyword contains a wildcard pattern.

## Header._wildcardmatch {doc}

        Returns a list of indices of the cards matching the given wildcard
        pattern.

         * '*' matches 0 or more characters
         * '?' matches a single character
         * '...' matches 0 or more of any non-whitespace character
        

## Header._set_slice {doc}

        Used to implement Header.__setitem__ and CardAccessor.__setitem__.
        

## Header._splitcommentary {doc}

        Given a commentary keyword and value, returns a list of the one or more
        cards needed to represent the full value.  This is primarily used to
        create the multiple commentary cards needed to represent a long value
        that won't fit into a single commentary card.
        

## Header._splitcommentary#assign:maxlen {lead}
The maximum value in each card can be the maximum card length minus
the maximum key length (which can include spaces if they key length
less than 8

## Header._splitcommentary#if:len(valuestr) <= maxlen/assign:cards {lead}
The value can fit in a single card

## Header._splitcommentary#if:len(valuestr) <= maxlen/else/assign:idx {lead}
The value must be split across multiple consecutive commentary
cards

## Header._add_commentary {doc}

        Add a commentary card.

        If ``before`` and ``after`` are `None`, add to the last occurrence
        of cards of the same name (except blank card).  If there is no
        card (or blank card), append at the end.
        

## _DelayedHeader {doc}

    Descriptor used to create the Header object from the header string that
    was stored in HDU._header_str when parsing the file.
    

## _BasicHeaderCards {doc}

    This class allows to access cards with the _BasicHeader.cards attribute.

    This is needed because during the HDU class detection, some HDUs uses
    the .cards interface.  Cards cannot be modified here as the _BasicHeader
    object will be deleted once the HDU object is created.

    

## _BasicHeaderCards.__getitem__#assign:key {lead}
.cards is a list of cards, so key here is an integer.
get the keyword name from its index.

## _BasicHeaderCards.__getitem__#try {lead}
then we get the card from the _BasicHeader._cards list, or parse it
if needed.

## _BasicHeader {doc}
This class provides a fast header parsing, without all the additional
    features of the Header class. Here only standard keywords are parsed, no
    support for CONTINUE, HIERARCH, COMMENT, HISTORY, or rvkc.

    The raw card images are stored and parsed only if needed. The idea is that
    to create the HDU objects, only a small subset of standard cards is needed.
    Once a card is parsed, which is deferred to the Card class, the Card object
    is kept in a cache. This is useful because a small subset of cards is used
    a lot in the HDU creation process (NAXIS, XTENSION, ...).

    

## _BasicHeader._raw_cards {lead}
dict of (keywords, card images)

## _BasicHeader._cards {lead}
dict of (keyword, Card object) storing the parsed cards

## _BasicHeader.cards {lead}
the _BasicHeaderCards object allows to access Card objects from
keyword indices

## _BasicHeader.__getitem__#try/except:KeyError/assign:cardstr {lead}
parse the Card and store it

## _BasicHeader.data_size {doc}

        Return the size (in bytes) of the data portion following the `Header`.
        

## _BasicHeader.data_size_padded {doc}

        Return the size (in bytes) of the data portion following the `Header`
        including padding.
        

## _BasicHeader.fromfile {doc}
The main method to parse a FITS header from a file. The parsing is
        done with the parse_header function implemented in Cython.

## _CardAccessor {doc}

    This is a generic class for wrapping a Header in such a way that you can
    use the header's slice/filtering capabilities to return a subset of cards
    and do something with them.

    This is sort of the opposite notion of the old CardList class--whereas
    Header used to use CardList to get lists of cards, this uses Header to get
    lists of cards.
    

## _CardAccessor.__init__ {lead}
TODO: Consider giving this dict/list methods like Header itself

## _CardAccessor.__eq__#if:not isiterable(other) or isinstance(other, str) {lead}
If the `other` item is a scalar we will still treat it as equal if
this _CardAccessor only contains one item

## _CardAccessor._setslice {doc}

        Helper for implementing __setitem__ on _CardAccessor subclasses; slices
        should always be handled in this same way.
        

## _HeaderComments {doc}

    A class used internally by the Header class for the Header.comments
    attribute access.

    This object can be used to display all the keyword comments in the Header,
    or look up the comments on specific keywords.  It allows all the same forms
    of keyword lookup as the Header class itself, but returns comments instead
    of values.
    

## _HeaderComments.__repr__ {doc}
Returns a simple list of all keywords and their comments.

## _HeaderComments.__getitem__ {doc}

        Slices and filter strings return a new _HeaderComments containing the
        returned cards.  Otherwise the comment of a single card is returned.
        

## _HeaderComments.__getitem__#if:isinstance(item, _HeaderComments)/return {lead}
The item key was a slice

## _HeaderComments.__setitem__ {doc}

        Set/update the comment on specified card or cards.

        Slice/filter updates work similarly to how Header.__setitem__ works.
        

## _HeaderComments.__setitem__#assign:idx {lead}
In this case, key/index errors should be raised; don't update
comments of nonexistent cards

## _HeaderCommentaryCards {doc}

    This is used to return a list-like sequence over all the values in the
    header for a given commentary keyword, such as HISTORY.
    

## _HeaderCommentaryCards.__len__ {lead}
__len__ and __iter__ need to be overridden from the base class due to the
different approach this class has to take for slicing

## _HeaderCommentaryCards.__setitem__ {doc}

        Set the value of a specified commentary card or cards.

        Slice/filter updates work similarly to how Header.__setitem__ works.
        

## _HeaderCommentaryCards.__setitem__#assign:self._header[(self._keyword, item)] {lead}
In this case, key/index errors should be raised; don't update
comments of nonexistent cards

## _block_size {doc}

    Determine the size of a FITS header block if a non-blank separator is used
    between cards.
    

## _pad_length {doc}
Bytes needed to pad the input stringlen to the next FITS block.

## _check_padding#if:header_str and header_str[-1] == '\0' {lead}
Strip any zero-padding (see ticket #106)

## _check_padding#if:header_str and header_str[-1] == '\0'/if:is_eof and header_str.strip('\0') == ''/call:warnings.warn {lead}
TODO: Pass this warning to validation framework

## _check_padding#if:header_str and header_str[-1] == '\0'/if:is_eof and header_str.strip('\0') == ''/else/call:warnings.warn {lead}
Replace the illegal null bytes with spaces as required by
the FITS standard, and issue a nasty warning
TODO: Pass this warning to validation framework

## _check_padding#if:check_block_size and (len(header_str) % block_size) != 0/assign:actual_len {lead}
This error message ignores the length of the separator for
now, but maybe it shouldn't?

## _check_padding#if:check_block_size and (len(header_str) % block_size) != 0/raise:ValueError {lead}
TODO: Pass this error to validation framework

## _hdr_data_size {doc}
Calculate the data size (in bytes) following the given `Header`
