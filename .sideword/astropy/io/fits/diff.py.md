---
style: numpy
---

## <module>#import:fnmatch {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

Facilities for diffing two FITS files.  Includes objects for diffing entire
FITS files, individual HDUs, FITS headers, or just FITS data.

Used to implement the fitsdiff program.


## <module>#import:.hdu.hdulist {lead}
HDUList is used in one of the doctests

## _COL_ATTRS {lead}
Column attributes of interest for comparison

## _BaseDiff {doc}

    Base class for all FITS diff objects.

    When instantiating a FITS diff object, the first two arguments are always
    the two objects to diff (two FITS files, two FITS headers, etc.).
    Instantiating a ``_BaseDiff`` also causes the diff itself to be executed.
    The returned ``_BaseDiff`` instance has a number of attribute that describe
    the results of the diff operation.

    The most basic attribute, present on all ``_BaseDiff`` instances, is
    ``.identical`` which is `True` if the two objects being compared are
    identical according to the diff method for objects of that type.
    

## _BaseDiff.__init__ {doc}

        The ``_BaseDiff`` class does not implement a ``_diff`` method and
        should not be instantiated directly. Instead instantiate the
        appropriate subclass of ``_BaseDiff`` for the objects being compared
        (for example, use `HeaderDiff` to compare two `Header` objects.
        

## _BaseDiff._fileobj {lead}
For internal use in report output

## _BaseDiff.__bool__ {doc}

        A ``_BaseDiff`` object acts as `True` in a boolean context if the two
        objects compared are different.  Otherwise it acts as `False`.
        

## _BaseDiff.fromdiff#assign:kwargs {lead}
The first 3 arguments of any Diff initializer are self, a, and b.

## _BaseDiff.identical {doc}

        `True` if all the ``.diff_*`` attributes on this diff instance are
        empty, implying that no differences were found.

        Any subclass of ``_BaseDiff`` must have at least one ``.diff_*``
        attribute, which contains a non-empty value if and only if some
        difference was found between the two objects being compared.
        

## _BaseDiff.report {doc}

        Generates a text report on the differences (if any) between two
        objects, and either returns it as a string or writes it to a file-like
        object.

        Parameters
        ----------
        fileobj : file-like, string, or None, optional
            If `None`, this method returns the report as a string. Otherwise it
            returns `None` and writes the report to the given file-like object
            (which must have a ``.write()`` method at a minimum), or to a new
            file at the path specified.

        indent : int
            The number of 4 space tabs to indent the report.

        overwrite : bool, optional
            If ``True``, overwrite the output file if it exists. Raises an
            ``OSError`` if ``False`` and the output file exists. Default is
            ``False``.

        Returns
        -------
        report : str or None
        

## _BaseDiff.report#assign:self._indent {trail}
This is used internally by _writeln

## FITSDiff {doc}
Diff two FITS files by filename, or two `HDUList` objects.

    `FITSDiff` objects have the following diff attributes:

    - ``diff_hdu_count``: If the FITS files being compared have different
      numbers of HDUs, this contains a 2-tuple of the number of HDUs in each
      file.

    - ``diff_hdus``: If any HDUs with the same index are different, this
      contains a list of 2-tuples of the HDU index and the `HDUDiff` object
      representing the differences between the two HDUs.
    

## FITSDiff.__init__ {doc}

        Parameters
        ----------
        a : str or `HDUList`
            The filename of a FITS file on disk, or an `HDUList` object.

        b : str or `HDUList`
            The filename of a FITS file on disk, or an `HDUList` object to
            compare to the first file.

        ignore_hdus : sequence, optional
            HDU names to ignore when comparing two FITS files or HDU lists; the
            presence of these HDUs and their contents are ignored.  Wildcard
            strings may also be included in the list.

        ignore_keywords : sequence, optional
            Header keywords to ignore when comparing two headers; the presence
            of these keywords and their values are ignored.  Wildcard strings
            may also be included in the list.

        ignore_comments : sequence, optional
            A list of header keywords whose comments should be ignored in the
            comparison.  May contain wildcard strings as with ignore_keywords.

        ignore_fields : sequence, optional
            The (case-insensitive) names of any table columns to ignore if any
            table data is to be compared.

        numdiffs : int, optional
            The number of pixel/table values to output when reporting HDU data
            differences.  Though the count of differences is the same either
            way, this allows controlling the number of different values that
            are kept in memory or output.  If a negative value is given, then
            numdiffs is treated as unlimited (default: 10).

        rtol : float, optional
            The relative difference to allow when comparing two float values
            either in header values, image arrays, or table columns
            (default: 0.0). Values which satisfy the expression

            .. math::

                \\left| a - b \\right| > \\text{atol} + \\text{rtol} \\cdot \\left| b \\right|

            are considered to be different.
            The underlying function used for comparison is `numpy.allclose`.

            .. versionadded:: 2.0

        atol : float, optional
            The allowed absolute difference. See also ``rtol`` parameter.

            .. versionadded:: 2.0

        ignore_blanks : bool, optional
            Ignore extra whitespace at the end of string values either in
            headers or data. Extra leading whitespace is not ignored
            (default: True).

        ignore_blank_cards : bool, optional
            Ignore all cards that are blank, i.e. they only contain
            whitespace (default: True).
        

## FITSDiff.ignore_hdus {lead}
Normalize keywords/fields to ignore to upper case

## FITSDiff.ignore_hdu_patterns {lead}
Some hdu names may be pattern wildcards.  Find them.

## FITSDiff.filenamea {lead}
Record filenames for use later in _report

## FITSDiff._diff#for:idx in range(min(len(self.a), len(self.b))) {lead~1}
For now, just compare the extensions one by one in order.
Might allow some more sophisticated types of diffing later.

## FITSDiff._diff#for:idx in range(min(len(self.a), len(self.b))) {lead~2}
TODO: Somehow or another simplify the passing around of diff
options--this will become important as the number of options grows

## FITSDiff._report#for:idx, hdu_diff, extname, extver in self.diff_hdus/if:idx == 0 {lead}
print out the extension heading

## HDUDiff {doc}

    Diff two HDU objects, including their headers and their data (but only if
    both HDUs contain the same type of data (image, table, or unknown).

    `HDUDiff` objects have the following diff attributes:

    - ``diff_extnames``: If the two HDUs have different EXTNAME values, this
      contains a 2-tuple of the different extension names.

    - ``diff_extvers``: If the two HDUS have different EXTVER values, this
      contains a 2-tuple of the different extension versions.

    - ``diff_extlevels``: If the two HDUs have different EXTLEVEL values, this
      contains a 2-tuple of the different extension levels.

    - ``diff_extension_types``: If the two HDUs have different XTENSION values,
      this contains a 2-tuple of the different extension types.

    - ``diff_headers``: Contains a `HeaderDiff` object for the headers of the
      two HDUs. This will always contain an object--it may be determined
      whether the headers are different through ``diff_headers.identical``.

    - ``diff_data``: Contains either a `ImageDataDiff`, `TableDataDiff`, or
      `RawDataDiff` as appropriate for the data in the HDUs, and only if the
      two HDUs have non-empty data of the same type (`RawDataDiff` is used for
      HDUs containing non-empty data of an indeterminate type).
    

## HDUDiff.__init__ {doc}

        Parameters
        ----------
        a : BaseHDU
            An HDU object.

        b : BaseHDU
            An HDU object to compare to the first HDU object.

        ignore_keywords : sequence, optional
            Header keywords to ignore when comparing two headers; the presence
            of these keywords and their values are ignored.  Wildcard strings
            may also be included in the list.

        ignore_comments : sequence, optional
            A list of header keywords whose comments should be ignored in the
            comparison.  May contain wildcard strings as with ignore_keywords.

        ignore_fields : sequence, optional
            The (case-insensitive) names of any table columns to ignore if any
            table data is to be compared.

        numdiffs : int, optional
            The number of pixel/table values to output when reporting HDU data
            differences.  Though the count of differences is the same either
            way, this allows controlling the number of different values that
            are kept in memory or output.  If a negative value is given, then
            numdiffs is treated as unlimited (default: 10).

        rtol : float, optional
            The relative difference to allow when comparing two float values
            either in header values, image arrays, or table columns
            (default: 0.0). Values which satisfy the expression

            .. math::

                \\left| a - b \\right| > \\text{atol} + \\text{rtol} \\cdot \\left| b \\right|

            are considered to be different.
            The underlying function used for comparison is `numpy.allclose`.

            .. versionadded:: 2.0

        atol : float, optional
            The allowed absolute difference. See also ``rtol`` parameter.

            .. versionadded:: 2.0

        ignore_blanks : bool, optional
            Ignore extra whitespace at the end of string values either in
            headers or data. Extra leading whitespace is not ignored
            (default: True).

        ignore_blank_cards : bool, optional
            Ignore all cards that are blank, i.e. they only contain
            whitespace (default: True).
        

## HDUDiff._diff#if:self.a.data is None or self.b.data is None/pass {lead}
TODO: Perhaps have some means of marking this case

## HDUDiff._diff#if:self.a.data is None or self.b.data is None/elif:self.a.is_image and self.b.is_image/assign:self.diff_data.a {lead}
Clean up references to (possibly) memmapped arrays so they can
be closed by .close()

## HDUDiff._diff#if:self.a.data is None or self.b.data is None/elif:isinstance(self.a, _TableLikeHDU) and isinstance(self.b, _TableLikeHDU)/assign:self.diff_data {lead}
TODO: Replace this if/when _BaseHDU grows a .is_table property

## HDUDiff._diff#if:self.a.data is None or self.b.data is None/elif:isinstance(self.a, _TableLikeHDU) and isinstance(self.b, _TableLikeHDU)/assign:self.diff_data.a {lead}
Clean up references to (possibly) memmapped arrays so they can
be closed by .close()

## HDUDiff._diff#if:self.a.data is None or self.b.data is None/elif:not self.diff_extension_types/assign:self.diff_data {lead}
Don't diff the data for unequal extension types that are not
recognized image or table types

## HDUDiff._diff#if:self.a.data is None or self.b.data is None/elif:not self.diff_extension_types/assign:self.diff_data.a {lead}
Clean up references to (possibly) memmapped arrays so they can
be closed by .close()

## HeaderDiff {doc}

    Diff two `Header` objects.

    `HeaderDiff` objects have the following diff attributes:

    - ``diff_keyword_count``: If the two headers contain a different number of
      keywords, this contains a 2-tuple of the keyword count for each header.

    - ``diff_keywords``: If either header contains one or more keywords that
      don't appear at all in the other header, this contains a 2-tuple
      consisting of a list of the keywords only appearing in header a, and a
      list of the keywords only appearing in header b.

    - ``diff_duplicate_keywords``: If a keyword appears in both headers at
      least once, but contains a different number of duplicates (for example, a
      different number of HISTORY cards in each header), an item is added to
      this dict with the keyword as the key, and a 2-tuple of the different
      counts of that keyword as the value.  For example::

          {'HISTORY': (20, 19)}

      means that header a contains 20 HISTORY cards, while header b contains
      only 19 HISTORY cards.

    - ``diff_keyword_values``: If any of the common keyword between the two
      headers have different values, they appear in this dict.  It has a
      structure similar to ``diff_duplicate_keywords``, with the keyword as the
      key, and a 2-tuple of the different values as the value.  For example::

          {'NAXIS': (2, 3)}

      means that the NAXIS keyword has a value of 2 in header a, and a value of
      3 in header b.  This excludes any keywords matched by the
      ``ignore_keywords`` list.

    - ``diff_keyword_comments``: Like ``diff_keyword_values``, but contains
      differences between keyword comments.

    `HeaderDiff` objects also have a ``common_keywords`` attribute that lists
    all keywords that appear in both headers.
    

## HeaderDiff.__init__ {doc}

        Parameters
        ----------
        a : `~astropy.io.fits.Header` or string or bytes
            A header.

        b : `~astropy.io.fits.Header` or string or bytes
            A header to compare to the first header.

        ignore_keywords : sequence, optional
            Header keywords to ignore when comparing two headers; the presence
            of these keywords and their values are ignored.  Wildcard strings
            may also be included in the list.

        ignore_comments : sequence, optional
            A list of header keywords whose comments should be ignored in the
            comparison.  May contain wildcard strings as with ignore_keywords.

        numdiffs : int, optional
            The number of pixel/table values to output when reporting HDU data
            differences.  Though the count of differences is the same either
            way, this allows controlling the number of different values that
            are kept in memory or output.  If a negative value is given, then
            numdiffs is treated as unlimited (default: 10).

        rtol : float, optional
            The relative difference to allow when comparing two float values
            either in header values, image arrays, or table columns
            (default: 0.0). Values which satisfy the expression

            .. math::

                \\left| a - b \\right| > \\text{atol} + \\text{rtol} \\cdot \\left| b \\right|

            are considered to be different.
            The underlying function used for comparison is `numpy.allclose`.

            .. versionadded:: 2.0

        atol : float, optional
            The allowed absolute difference. See also ``rtol`` parameter.

            .. versionadded:: 2.0

        ignore_blanks : bool, optional
            Ignore extra whitespace at the end of string values either in
            headers or data. Extra leading whitespace is not ignored
            (default: True).

        ignore_blank_cards : bool, optional
            Ignore all cards that are blank, i.e. they only contain
            whitespace (default: True).
        

## HeaderDiff.common_keywords {lead}
Keywords appearing in each header

## HeaderDiff.diff_keyword_count {lead}
Set to the number of keywords in each header if the counts differ

## HeaderDiff.diff_keyword_positions {lead}
Set if the keywords common to each header (excluding ignore_keywords)
appear in different positions within the header
TODO: Implement this

## HeaderDiff.diff_keywords {lead}
Keywords unique to each header (excluding keywords in
ignore_keywords)

## HeaderDiff.diff_duplicate_keywords {lead}
Keywords that have different numbers of duplicates in each header
(excluding keywords in ignore_keywords)

## HeaderDiff.diff_keyword_values {lead}
Keywords common to each header but having different values (excluding
keywords in ignore_keywords)

## HeaderDiff.diff_keyword_comments {lead}
Keywords common to each header but having different comments
(excluding keywords in ignore_keywords or in ignore_comments)

## HeaderDiff._diff {lead}
TODO: This doesn't pay much attention to the *order* of the keywords,
except in the case of duplicate keywords.  The order should be checked
too, or at least it should be an option.

## HeaderDiff._diff.get_header_values_comments {lead}
build dictionaries of keyword values and comments

## HeaderDiff._diff#assign:keywordsa~1 {lead}
Normalize all keyword to upper-case for comparison's sake;
TODO: HIERARCH keywords should be handled case-sensitively I think

## HeaderDiff._diff#assign:keywordsa~2 {lead}
Any other diff attributes should exclude ignored keywords

## HeaderDiff._diff#if:"*" in self.ignore_keywords/return {lead}
Any other differences between keywords are to be ignored

## HeaderDiff._diff#for:keyword in self.common_keywords {lead}
Compare count of each common keyword

## HeaderDiff._diff#for:keyword in self.common_keywords/for:a, b in zip(valuesa[keyword], valuesb[keyword]) {lead}
Compare keywords' values and comments

## HeaderDiff._diff#for:keyword in self.common_keywords/for:a, b in zip(valuesa[keyword], valuesb[keyword])/if:diff_values(a, b, rtol=self.rtol, atol=self.atol)/else/call:self.diff_keyword_values[keyword].append {lead}
If there are duplicate keywords we need to be able to
index each duplicate; if the values of a duplicate
are identical use None here

## HeaderDiff._diff#for:keyword in self.common_keywords/if:not any(self.diff_keyword_values[keyword])/del:self.diff_keyword_values[keyword] {lead}
No differences found; delete the array of Nones

## ImageDataDiff {lead}
TODO: It might be good if there was also a threshold option for percentage of
different pixels: For example ignore if only 1% of the pixels are different
within some threshold.  There are lots of possibilities here, but hold off
for now until specific cases come up.

## ImageDataDiff {doc}

    Diff two image data arrays (really any array from a PRIMARY HDU or an IMAGE
    extension HDU, though the data unit is assumed to be "pixels").

    `ImageDataDiff` objects have the following diff attributes:

    - ``diff_dimensions``: If the two arrays contain either a different number
      of dimensions or different sizes in any dimension, this contains a
      2-tuple of the shapes of each array.  Currently no further comparison is
      performed on images that don't have the exact same dimensions.

    - ``diff_pixels``: If the two images contain any different pixels, this
      contains a list of 2-tuples of the array index where the difference was
      found, and another 2-tuple containing the different values.  For example,
      if the pixel at (0, 0) contains different values this would look like::

          [(0, 0), (1.1, 2.2)]

      where 1.1 and 2.2 are the values of that pixel in each array.  This
      array only contains up to ``self.numdiffs`` differences, for storage
      efficiency.

    - ``diff_total``: The total number of different pixels found between the
      arrays.  Although ``diff_pixels`` does not necessarily contain all the
      different pixel values, this can be used to get a count of the total
      number of differences found.

    - ``diff_ratio``: Contains the ratio of ``diff_total`` to the total number
      of pixels in the arrays.
    

## ImageDataDiff.__init__ {doc}

        Parameters
        ----------
        a : BaseHDU
            An HDU object.

        b : BaseHDU
            An HDU object to compare to the first HDU object.

        numdiffs : int, optional
            The number of pixel/table values to output when reporting HDU data
            differences.  Though the count of differences is the same either
            way, this allows controlling the number of different values that
            are kept in memory or output.  If a negative value is given, then
            numdiffs is treated as unlimited (default: 10).

        rtol : float, optional
            The relative difference to allow when comparing two float values
            either in header values, image arrays, or table columns
            (default: 0.0). Values which satisfy the expression

            .. math::

                \\left| a - b \\right| > \\text{atol} + \\text{rtol} \\cdot \\left| b \\right|

            are considered to be different.
            The underlying function used for comparison is `numpy.allclose`.

            .. versionadded:: 2.0

        atol : float, optional
            The allowed absolute difference. See also ``rtol`` parameter.

            .. versionadded:: 2.0
        

## ImageDataDiff.diff_total {lead}
self.diff_pixels only holds up to numdiffs differing pixels, but this
self.diff_total stores the total count of differences between
the images, but not the different values

## ImageDataDiff._diff#if:self.a.shape != self.b.shape/return {lead}
Don't do any further comparison if the dimensions differ
TODO: Perhaps we could, however, diff just the intersection
between the two images

## ImageDataDiff._diff#if:not ( np.issubdtype(self.a.dtype, np.inexact) or np.issubdtype(self.b.dtype, np.inexact) ) {lead}
Find the indices where the values are not equal
If neither a nor b are floating point (or complex), ignore rtol and
atol

## ImageDataDiff._diff#if:self.diff_total == 0/return {lead}
Then we're done

## ImageDataDiff._report#if:self.diff_dimensions/call:self._writeln~4 {lead}
For now we don't do any further comparison if the dimensions
differ; though in the future it might be nice to be able to
compare at least where the images intersect

## RawDataDiff {doc}

    `RawDataDiff` is just a special case of `ImageDataDiff` where the images
    are one-dimensional, and the data is treated as a 1-dimensional array of
    bytes instead of pixel values.  This is used to compare the data of two
    non-standard extension HDUs that were not recognized as containing image or
    table data.

    `ImageDataDiff` objects have the following diff attributes:

    - ``diff_dimensions``: Same as the ``diff_dimensions`` attribute of
      `ImageDataDiff` objects. Though the "dimension" of each array is just an
      integer representing the number of bytes in the data.

    - ``diff_bytes``: Like the ``diff_pixels`` attribute of `ImageDataDiff`
      objects, but renamed to reflect the minor semantic difference that these
      are raw bytes and not pixel values.  Also the indices are integers
      instead of tuples.

    - ``diff_total`` and ``diff_ratio``: Same as `ImageDataDiff`.
    

## RawDataDiff.__init__ {doc}

        Parameters
        ----------
        a : BaseHDU
            An HDU object.

        b : BaseHDU
            An HDU object to compare to the first HDU object.

        numdiffs : int, optional
            The number of pixel/table values to output when reporting HDU data
            differences.  Though the count of differences is the same either
            way, this allows controlling the number of different values that
            are kept in memory or output.  If a negative value is given, then
            numdiffs is treated as unlimited (default: 10).
        

## RawDataDiff._report#if:self.diff_dimensions/call:self._writeln~4 {lead}
For now we don't do any further comparison if the dimensions
differ; though in the future it might be nice to be able to
compare at least where the images intersect

## TableDataDiff {doc}

    Diff two table data arrays. It doesn't matter whether the data originally
    came from a binary or ASCII table--the data should be passed in as a
    recarray.

    `TableDataDiff` objects have the following diff attributes:

    - ``diff_column_count``: If the tables being compared have different
      numbers of columns, this contains a 2-tuple of the column count in each
      table.  Even if the tables have different column counts, an attempt is
      still made to compare any columns they have in common.

    - ``diff_columns``: If either table contains columns unique to that table,
      either in name or format, this contains a 2-tuple of lists. The first
      element is a list of columns (these are full `Column` objects) that
      appear only in table a.  The second element is a list of tables that
      appear only in table b.  This only lists columns with different column
      definitions, and has nothing to do with the data in those columns.

    - ``diff_column_names``: This is like ``diff_columns``, but lists only the
      names of columns unique to either table, rather than the full `Column`
      objects.

    - ``diff_column_attributes``: Lists columns that are in both tables but
      have different secondary attributes, such as TUNIT or TDISP.  The format
      is a list of 2-tuples: The first a tuple of the column name and the
      attribute, the second a tuple of the different values.

    - ``diff_values``: `TableDataDiff` compares the data in each table on a
      column-by-column basis.  If any different data is found, it is added to
      this list.  The format of this list is similar to the ``diff_pixels``
      attribute on `ImageDataDiff` objects, though the "index" consists of a
      (column_name, row) tuple.  For example::

          [('TARGET', 0), ('NGC1001', 'NGC1002')]

      shows that the tables contain different values in the 0-th row of the
      'TARGET' column.

    - ``diff_total`` and ``diff_ratio``: Same as `ImageDataDiff`.

    `TableDataDiff` objects also have a ``common_columns`` attribute that lists
    the `Column` objects for columns that are identical in both tables, and a
    ``common_column_names`` attribute which contains a set of the names of
    those columns.
    

## TableDataDiff.__init__ {doc}

        Parameters
        ----------
        a : BaseHDU
            An HDU object.

        b : BaseHDU
            An HDU object to compare to the first HDU object.

        ignore_fields : sequence, optional
            The (case-insensitive) names of any table columns to ignore if any
            table data is to be compared.

        numdiffs : int, optional
            The number of pixel/table values to output when reporting HDU data
            differences.  Though the count of differences is the same either
            way, this allows controlling the number of different values that
            are kept in memory or output.  If a negative value is given, then
            numdiffs is treated as unlimited (default: 10).

        rtol : float, optional
            The relative difference to allow when comparing two float values
            either in header values, image arrays, or table columns
            (default: 0.0). Values which satisfy the expression

            .. math::

                \\left| a - b \\right| > \\text{atol} + \\text{rtol} \\cdot \\left| b \\right|

            are considered to be different.
            The underlying function used for comparison is `numpy.allclose`.

            .. versionadded:: 2.0

        atol : float, optional
            The allowed absolute difference. See also ``rtol`` parameter.

            .. versionadded:: 2.0
        

## TableDataDiff.diff_rows {lead}
self.diff_columns contains columns with different column definitions,
but not different column data. Column data is only compared in
columns that have the same definitions

## TableDataDiff.diff_column_attributes {lead}
If two columns have the same name+format, but other attributes are
different (such as TUNIT or such) they are listed here

## TableDataDiff.diff_column_names {lead}
Like self.diff_columns, but just contains a list of the column names
unique to each table, and in the order they appear in the tables

## TableDataDiff._diff#assign:colsa~1 {lead}
Much of the code for comparing columns is similar to the code for
comparing headers--consider refactoring

## TableDataDiff._diff#assign:colsa~2 {lead}
Even if the number of columns are unequal, we still do comparison of
any common columns

## TableDataDiff._diff#if:"*" in self.ignore_fields/return {lead}
If all columns are to be ignored, ignore any further differences
between the columns

## TableDataDiff._diff#assign:ignore_fields {lead}
Keep the user's original ignore_fields list for reporting purposes,
but internally use a case-insensitive version

## TableDataDiff._diff#for:fieldname in ignore_fields {lead}
It might be nice if there were a cleaner way to do this, but for now
it'll do

## TableDataDiff._diff#if:len(self.a) != len(self.b) {lead}
If the tables have a different number of rows, we don't compare the
columns right now.
TODO: It might be nice to optionally compare the first n rows where n
is the minimum of the row counts between the two tables.

## TableDataDiff._diff#if:len(self.a) == len(self.b) == 0 {lead}
If the tables contain no rows there's no data to compare, so we're
done at this point. (See ticket #178)

## TableDataDiff._diff#for:col in self.common_columns {lead}
Like in the old fitsdiff, compare tables on a column by column basis
The difficulty here is that, while FITS column names are meant to be
case-insensitive, Astropy still allows, for the sake of flexibility,
two columns with the same name but different case.  When columns are
accessed in FITS tables, a case-sensitive is tried first, and failing
that a case-insensitive match is made.
It's conceivable that the same column could appear in both tables
being compared, but with different case.
Though it *may* lead to inconsistencies in these rare cases, this
just assumes that there are no duplicated column names in either
table, and that the column names can be treated case-insensitively.

## TableDataDiff._diff#for:col in self.common_columns/if:self.numdiffs >= 0/if:len(self.diff_values) >= self.numdiffs/continue {lead}
Don't save any more diff values

## TableDataDiff._diff#for:col in self.common_columns/if:self.numdiffs >= 0/assign:max_diffs {lead}
Add no more diff'd values than this

## TableDataDiff._diff#for:col in self.common_columns/for:idx in islice(diffs[0], 0, max_diffs)/if:idx == last_seen_idx/continue {lead}
Skip duplicate indices, which my occur when the column
data contains multi-dimensional values; we're only
interested in storing row-by-row differences

## TableDataDiff._report#if:self.diff_column_names/for:name in self.diff_column_names[0] {lead}
Show columns with names unique to either table

## TableDataDiff._report#for:col_attr, vals in self.diff_column_attributes {lead}
Now go through each table again and show columns with common
names but other property differences...

## TableDataDiff._report#for:indx, values in self.diff_values {lead}
Finally, let's go through and report column data differences:

## report_diff_keyword_attr {doc}

    Write a diff between two header keyword values or comments to the specified
    file-like object.
    
