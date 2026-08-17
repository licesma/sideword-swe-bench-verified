---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}
Classes to read AAS MRT table format.

Ref: https://journals.aas.org/mrt-standards

:Copyright: Smithsonian Astrophysical Observatory (2021)
:Author: Tom Aldcroft (aldcroft@head.cfa.harvard.edu), \
         Suyog Garg (suyog7130@gmail.com)


## MrtSplitter {doc}

    Contains the join function to left align the MRT columns
    when writing to a file.
    

## MrtHeader._split_float_format {doc}

        Splits a Float string into different parts to find number
        of digits after decimal and check if the value is in Scientific
        notation.

        Parameters
        ----------
        value : str
            String containing the float value to split.

        Returns
        -------
        fmt: (int, int, int, bool, bool)
            List of values describing the Float string.
            (size, dec, ent, sign, exp)
            size, length of the given string.
            ent, number of digits before decimal point.
            dec, number of digits after decimal point.
            sign, whether or not given value signed.
            exp, is value in Scientific notation?
        

## MrtHeader._set_column_val_limits {doc}

        Sets the ``col.min`` and ``col.max`` column attributes,
        taking into account columns with Null values.
        

## MrtHeader.column_float_formatter {doc}

        String formatter function for a column containing Float values.
        Checks if the values in the given column are in Scientific notation,
        by splitting the value string. It is assumed that the column either has
        float values or Scientific notation.

        A ``col.formatted_width`` attribute is added to the column. It is not added
        if such an attribute is already present, say when the ``formats`` argument
        is passed to the writer. A properly formatted format string is also added as
        the ``col.format`` attribute.

        Parameters
        ----------
        col : A ``Table.Column`` object.
        

## MrtHeader.column_float_formatter#assign:maxsize, maxprec, maxent, maxdec {lead}
maxsize: maximum length of string containing the float value.
maxent: maximum number of digits places before decimal point.
maxdec: maximum number of digits places after decimal point.
maxprec: maximum precision of the column values, sum of maxent and maxdec.

## MrtHeader.column_float_formatter#for:val in col.str_vals {lead}
Find maximum sized value in the col

## MrtHeader.column_float_formatter#for:val in col.str_vals/if:val is None or val == "" {lead}
Skip null values

## MrtHeader.column_float_formatter#for:val in col.str_vals/assign:fmt {lead}
Find format of the Float string

## MrtHeader.column_float_formatter#for:val in col.str_vals/if:fmt[4] is True {lead}
If value is in Scientific notation

## MrtHeader.column_float_formatter#for:val in col.str_vals/if:fmt[4] is True/if:fformat == "F" {lead}
if the previous column value was in normal Float format
set maxsize, maxprec and maxdec to default.

## MrtHeader.column_float_formatter#for:val in col.str_vals/if:fmt[4] is True/assign:fformat {lead}
Designate the column to be in Scientific notation.

## MrtHeader.column_float_formatter#for:val in col.str_vals/if:fmt[4] is True/else/if:fformat == "E" {lead}
Move to next column value if
current value is not in Scientific notation
but the column is designated as such because
one of the previous values was.

## MrtHeader.column_float_formatter#if:fformat == "E"/if:getattr(col, "formatted_width", None) is None {lead}
If ``formats`` not passed.

## MrtHeader.column_float_formatter#if:fformat == "E"/assign:col.fortran_format {lead}
Number of digits after decimal is replaced by the precision
for values in Scientific notation, when writing that Format.

## MrtHeader.column_float_formatter#if:fformat == "E"/else/if:getattr(col, "formatted_width", None) is None {trail}
If ``formats`` not passed.

## MrtHeader.column_float_formatter#if:fformat == "E"/else/if:getattr(col, "formatted_width", None) is None/elif:col.format.startswith("0")/assign:lead {lead}
Keep leading zero, if already set in format - primarily for `seconds` columns
in coordinates; may need extra case if this is to be also supported with `sign`.

## MrtHeader.write_byte_by_byte {doc}

        Writes the Byte-By-Byte description of the table.

        Columns that are `astropy.coordinates.SkyCoord` or `astropy.time.TimeSeries`
        objects or columns with values that are such objects are recognized as such,
        and some predefined labels and description is used for them.
        See the Vizier MRT Standard documentation in the link below for more details
        on these. An example Byte-By-Byte table is shown here.

        See: http://vizier.u-strasbg.fr/doc/catstd-3.1.htx

        Example::

        --------------------------------------------------------------------------------
        Byte-by-byte Description of file: table.dat
        --------------------------------------------------------------------------------
        Bytes Format Units  Label     Explanations
        --------------------------------------------------------------------------------
         1- 8  A8     ---    names   Description of names
        10-14  E5.1   ---    e       [-3160000.0/0.01] Description of e
        16-23  F8.5   ---    d       [22.25/27.25] Description of d
        25-31  E7.1   ---    s       [-9e+34/2.0] Description of s
        33-35  I3     ---    i       [-30/67] Description of i
        37-39  F3.1   ---    sameF   [5.0/5.0] Description of sameF
        41-42  I2     ---    sameI   [20] Description of sameI
        44-45  I2     h      RAh     Right Ascension (hour)
        47-48  I2     min    RAm     Right Ascension (minute)
        50-67  F18.15 s      RAs     Right Ascension (second)
           69  A1     ---    DE-     Sign of Declination
        70-71  I2     deg    DEd     Declination (degree)
        73-74  I2     arcmin DEm     Declination (arcmin)
        76-91  F16.13 arcsec DEs     Declination (arcsec)

        --------------------------------------------------------------------------------
        

## MrtHeader.write_byte_by_byte#assign:vals_list {lead}
Get column widths

## MrtHeader.write_byte_by_byte#assign:startb {trail}
Byte count starts at 1.

## MrtHeader.write_byte_by_byte#assign:byte_count_width {lead}
Set default width of the Bytes count column of the Byte-By-Byte table.
This ``byte_count_width`` value helps align byte counts with respect
to the hyphen using a format string.

## MrtHeader.write_byte_by_byte#assign:singlebfmt~1 {lead}
Format string for Start Byte and End Byte

## MrtHeader.write_byte_by_byte#assign:singlebfmt~2 {lead}
Add trailing single whitespaces to Bytes column for better visibility.

## MrtHeader.write_byte_by_byte#assign:max_label_width, max_descrip_size {lead}
Set default width of Label and Description Byte-By-Byte columns.

## MrtHeader.write_byte_by_byte#for:i, col in enumerate(self.cols)~2 {lead}
Iterate over the columns to write Byte-By-Byte rows.

## MrtHeader.write_byte_by_byte#for:i, col in enumerate(self.cols)~2/assign:col.has_null {lead}
Check if column is MaskedColumn

## MrtHeader.write_byte_by_byte#for:i, col in enumerate(self.cols)~2/if:np.issubdtype(col.dtype, np.integer) {lead}
Set MRTColumn type, size and format.

## MrtHeader.write_byte_by_byte#for:i, col in enumerate(self.cols)~2/if:np.issubdtype(col.dtype, np.integer)/call:self._set_column_val_limits {lead}
Integer formatter

## MrtHeader.write_byte_by_byte#for:i, col in enumerate(self.cols)~2/if:np.issubdtype(col.dtype, np.integer)/if:getattr(col, "formatted_width", None) is None {lead}
If ``formats`` not passed.

## MrtHeader.write_byte_by_byte#for:i, col in enumerate(self.cols)~2/if:np.issubdtype(col.dtype, np.integer)/elif:np.issubdtype(col.dtype, np.dtype(float).type)/call:self._set_column_val_limits {lead}
Float formatter

## MrtHeader.write_byte_by_byte#for:i, col in enumerate(self.cols)~2/if:np.issubdtype(col.dtype, np.integer)/else/assign:dtype {lead}
String formatter, ``np.issubdtype(col.dtype, str)`` is ``True``.

## MrtHeader.write_byte_by_byte#for:i, col in enumerate(self.cols)~2/if:np.issubdtype(col.dtype, np.integer)/else/if:getattr(col, "formatted_width", None) is None {lead}
If ``formats`` not passed.

## MrtHeader.write_byte_by_byte#for:i, col in enumerate(self.cols)~2/if:col.name is None {lead}
``mixin`` columns converted to string valued columns will not have a name
attribute. In those cases, a ``Unknown`` column label is put, indicating that
such columns can be better formatted with some manipulation before calling
the MRT writer.

## MrtHeader.write_byte_by_byte#for:i, col in enumerate(self.cols)~2/if:col.description is not None {lead}
Set column description.

## MrtHeader.write_byte_by_byte#for:i, col in enumerate(self.cols)~2/assign:nullflag {lead}
Set null flag in column description

## MrtHeader.write_byte_by_byte#for:i, col in enumerate(self.cols)~2/if:col.unit is not None {lead}
Set column unit

## MrtHeader.write_byte_by_byte#for:i, col in enumerate(self.cols)~2/if:col.unit is not None/elif:col.name.lower().find("magnitude") > -1/assign:col_unit {lead}
``col.unit`` can still be ``None``, if the unit of column values
is ``Magnitude``, because ``astropy.units.Magnitude`` is actually a class.
Unlike other units which are instances of ``astropy.units.Unit``,
application of the ``Magnitude`` unit calculates the logarithm
of the values. Thus, the only way to check for if the column values
have ``Magnitude`` unit is to check the column name.

## MrtHeader.write_byte_by_byte#for:i, col in enumerate(self.cols)~2/assign:lim_vals {lead}
Add col limit values to col description

## MrtHeader.write_byte_by_byte#for:i, col in enumerate(self.cols)~2/if:col.min and col.max and not any( x in col.name for x in ["RA", "DE", "LON", "LAT", "PLN", "PLT"] )/if:col.fortran_format[0] == "I" {lead}
No col limit values for coordinate columns.

## MrtHeader.write_byte_by_byte#for:i, col in enumerate(self.cols)~2/if:len(col.name) > max_label_width {lead}
Find the maximum label and description column widths.

## MrtHeader.write_byte_by_byte#for:i, col in enumerate(self.cols)~2/if:col.name == "DEd" {lead}
Add a row for the Sign of Declination in the bbb table

## MrtHeader.write_byte_by_byte#for:i, col in enumerate(self.cols)~2/call:bbb.add_row {lead}
Add Byte-By-Byte row to bbb table

## MrtHeader.write_byte_by_byte#assign:bbblines~1 {lead}
Properly format bbb columns

## MrtHeader.write_byte_by_byte#assign:bbblines~2 {lead}
Get formatted bbb lines

## MrtHeader.write_byte_by_byte#assign:nsplit {lead}
``nsplit`` is the number of whitespaces to prefix to long description
lines in order to wrap them. It is the sum of the widths of the
previous 4 columns plus the number of single spacing between them.
The hyphen in the Bytes column is also counted.

## MrtHeader.write_byte_by_byte#assign:buff~1 {lead}
Wrap line if it is too long

## MrtHeader.linewidth {lead}
Last value of ``endb`` is the sum of column widths after formatting.

## MrtHeader.write_byte_by_byte#assign:buff~2 {lead}
Remove the last extra newline character from Byte-By-Byte.

## MrtHeader.write {doc}

        Writes the Header of the MRT table, aka ReadMe, which
        also contains the Byte-By-Byte description of the table.
        

## MrtHeader.write#assign:coord_systems {lead}
Recognised ``SkyCoord.name`` forms with their default column names (helio* require SunPy).

## MrtHeader.write#assign:coord_systems/key:ecliptic/item:"ELAT" {trail}
'geocentric*ecliptic'

## MrtHeader.write#assign:coord_systems/key:heliographic/item:"HLAT" {trail}
'_carrington|stonyhurst'

## MrtHeader.write#assign:to_pop {lead}
list to store indices of columns that are modified.

## MrtHeader.write#for:i, col in enumerate(self.cols) {lead}
For columns that are instances of ``SkyCoord`` and other ``mixin`` columns
or whose values are objects of these classes.

## MrtHeader.write#for:i, col in enumerate(self.cols)/if:not isinstance(col, SkyCoord) and isinstance(col[0], SkyCoord) {lead}
If col is a ``Column`` object but its values are ``SkyCoord`` objects,
convert the whole column to ``SkyCoord`` object, which helps in applying
SkyCoord methods directly.

## MrtHeader.write#for:i, col in enumerate(self.cols)/if:not isinstance(col, SkyCoord) and isinstance(col[0], SkyCoord)/try/except:(ValueError, TypeError)/if:not isinstance(col, Column) {lead}
If only the first value of the column is a ``SkyCoord`` object,
the column cannot be converted to a ``SkyCoord`` object.
These columns are converted to ``Column`` object and then converted
to string valued column.

## MrtHeader.write#for:i, col in enumerate(self.cols)/if:isinstance(col, SkyCoord) {lead}
Replace single ``SkyCoord`` column by its coordinate components if no coordinate
columns of the corresponding type exist yet.

## MrtHeader.write#for:i, col in enumerate(self.cols)/if:isinstance(col, SkyCoord)/if:"ra" in col.representation_component_names.keys() and len(set(eqtnames) - set(self.colnames)) == 6 {lead}
If coordinates are given in RA/DEC, divide each them into hour/deg,
minute/arcminute, second/arcsecond columns.

## MrtHeader.write#for:i, col in enumerate(self.cols)/if:isinstance(col, SkyCoord)/if:"ra" in col.representation_component_names.keys() and len(set(eqtnames) - set(self.colnames)) == 6/for:coord, name, coord_unit, descrip in zip( coords, eqtnames, coord_units, coord_descrip )/if:name in ["DEm", "DEs"] {lead}
Have Sign of Declination only in the DEd column.

## MrtHeader.write#for:i, col in enumerate(self.cols)/if:isinstance(col, SkyCoord)/if:"ra" in col.representation_component_names.keys() and len(set(eqtnames) - set(self.colnames)) == 6/for:coord, name, coord_unit, descrip in zip( coords, eqtnames, coord_units, coord_descrip )/if:name == "RAs" {lead}
Set default number of digits after decimal point for the
second values, and deg-min to (signed) 2-digit zero-padded integer.

## MrtHeader.write#for:i, col in enumerate(self.cols)/if:isinstance(col, SkyCoord)/if:"ra" in col.representation_component_names.keys() and len(set(eqtnames) - set(self.colnames)) == 6/call:to_pop.append/arg:i {trail}
Delete original ``SkyCoord`` column.

## MrtHeader.write#for:i, col in enumerate(self.cols)/if:isinstance(col, SkyCoord)/if:"ra" in col.representation_component_names.keys() and len(set(eqtnames) - set(self.colnames)) == 6/else {lead}
For all other coordinate types, simply divide into two columns
for latitude and longitude resp. with the unit used been as it is.

## MrtHeader.write#for:i, col in enumerate(self.cols)/if:isinstance(col, SkyCoord)/if:"ra" in col.representation_component_names.keys() and len(set(eqtnames) - set(self.colnames)) == 6/else/for:frame, latlon in coord_systems.items()/if:frame in col.name and len(set(latlon[:2]) - set(self.colnames)) == 2/call:to_pop.append/arg:i {trail}
Delete original ``SkyCoord`` column.

## MrtHeader.write#for:i, col in enumerate(self.cols)/if:isinstance(col, SkyCoord)/if:i not in to_pop {lead}
Convert all other ``SkyCoord`` columns that are not in the above three
representations to string valued columns. Those could either be types not
supported yet (e.g. 'helioprojective'), or already present and converted.
If there were any extra ``SkyCoord`` columns of one kind after the first one,
then their decomposition into their component columns has been skipped.
This is done in order to not create duplicate component columns.
Explicit renaming of the extra coordinate component columns by appending some
suffix to their name, so as to distinguish them, is not yet implemented.

## MrtHeader.write#for:i, col in enumerate(self.cols)/if:isinstance(col, SkyCoord)/if:i not in to_pop/call:to_pop.append/arg:i {trail}
Delete original ``SkyCoord`` column.

## MrtHeader.write#for:i, col in enumerate(self.cols)/if:isinstance(col, SkyCoord)/elif:not isinstance(col, Column) {lead}
Convert all other ``mixin`` columns to ``Column`` objects.
Parsing these may still lead to errors!

## MrtHeader.write#for:i, col in enumerate(self.cols)/if:isinstance(col, SkyCoord)/elif:not isinstance(col, Column)/if:np.issubdtype(col.dtype, np.dtype(object).type) {lead}
If column values are ``object`` types, convert them to string.

## MrtHeader.write#for:i in to_pop[::-1] {lead}
Delete original ``SkyCoord`` columns, if there were any.

## MrtHeader.write#if:any(x in self.colnames for x in ["RAh", "DEd", "ELON", "GLAT"]) {lead}
Check for any left over extra coordinate columns.

## MrtHeader.write#if:any(x in self.colnames for x in ["RAh", "DEd", "ELON", "GLAT"])/for:i, col in enumerate(self.cols) {lead}
At this point any extra ``SkyCoord`` columns should have been converted to string
valued columns, together with issuance of a warning, by the coordinate parser above.
This test is just left here as a safeguard.

## MrtHeader.write#assign:bbb_template {lead}
Get Byte-By-Byte description and fill the template

## MrtHeader.write#assign:rm_template {lead}
Fill up the full ReadMe

## MrtData {doc}
MRT table data reader.

## Mrt.write#if:len(table) == 0 {lead}
Construct for writing empty table is not yet done.

## Mrt.write#assign:table {lead}
Create a copy of the ``table``, so that it the copy gets modified and
written to the file, while the original table remains as it is.
