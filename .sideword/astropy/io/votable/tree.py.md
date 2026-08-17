---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst
TODO: Test FITS parsing

## <module>#import:base64 {lead}
STDLIB

## <module>#import:numpy~1 {lead}
THIRD-PARTY

## <module>#import:astropy {lead}
LOCAL

## DEFAULT_CHUNK_SIZE {lead}
The default number of rows to read in each chunk before converting
to an array.

## _resize {lead}
\#####################################################################
FACTORY FUNCTIONS

## _resize {doc}

    Masked arrays can not be resized inplace, and `np.resize` and
    `ma.resize` are both incompatible with structured arrays.
    Therefore, we do all this.
    

## _lookup_by_attr_factory {doc}

    Creates a function useful for looking up an element by a given
    attribute.

    Parameters
    ----------
    attr : str
        The attribute name

    unique : bool
        Should be `True` if the attribute is unique and therefore this
        should return only one value.  Otherwise, returns a list of
        values.

    iterator : generator
        A generator that iterates over some arbitrary set of elements

    element_name : str
        The XML element name of the elements being iterated over (used
        for error messages only).

    doc : str
        A docstring to apply to the generated function.

    Returns
    -------
    factory : function
        A function that looks up an element by the given attribute.
    

## _lookup_by_attr_factory.lookup_by_attr {doc}

        Given a string *ref*, finds the first element in the iterator
        where the given attribute == *ref*.  If *before* is provided,
        will stop searching at the object *before*.  This is
        important, since "forward references" are not allowed in the
        VOTABLE format.
        

## _lookup_by_id_or_name_factory {doc}

    Like `_lookup_by_attr_factory`, but looks in both the "ID" and
    "name" attributes.
    

## _lookup_by_id_or_name_factory.lookup_by_id_or_name {doc}

        Given an key *ref*, finds the first element in the iterator
        with the attribute ID == *ref* or name == *ref*.  If *before*
        is provided, will stop searching at the object *before*.  This
        is important, since "forward references" are not allowed in
        the VOTABLE format.
        

## _get_default_unit_format {doc}

    Get the default unit format as specified in the VOTable spec.
    

## _get_default_unit_format#if:config["version_1_4_or_later"] {lead}
The unit format changed between VOTable versions 1.3 and 1.4,
see issue #10791.

## _get_unit_format {doc}

    Get the unit format based on the configuration.
    

## check_astroyear {lead}
\#####################################################################
ATTRIBUTE CHECKERS

## check_astroyear {doc}

    Raises a `~astropy.io.votable.exceptions.VOTableSpecError` if
    *year* is not a valid astronomical year as defined by the VOTABLE
    standard.

    Parameters
    ----------
    year : str
        An astronomical year string

    field : str
        The name of the field this year was found in (used for error
        message)

    config, pos : optional
        Information about the source of the value
    

## check_string {doc}

    Raises a `~astropy.io.votable.exceptions.VOTableSpecError` if
    *string* is not a string or Unicode string.

    Parameters
    ----------
    string : str
        An astronomical year string

    attr_name : str
        The name of the field this year was found in (used for error
        message)

    config, pos : optional
        Information about the source of the value
    

## check_ucd {doc}

    Warns or raises a
    `~astropy.io.votable.exceptions.VOTableSpecError` if *ucd* is not
    a valid `unified content descriptor`_ string as defined by the
    VOTABLE standard.

    Parameters
    ----------
    ucd : str
        A UCD string.

    config, pos : optional
        Information about the source of the value
    

## check_ucd#if:config.get("version_1_1_or_later")/try/except:ValueError/if:config.get("verify", "ignore") == "exception" {lead}
This weird construction is for Python 3 compatibility

## _IDProperty {lead}
\#####################################################################
PROPERTY MIXINS

## _IDProperty.ID~1 {doc}

        The XML ID_ of the element.  May be `None` or a string
        conforming to XML ID_ syntax.
        

## _NameProperty.name~1 {doc}
An optional name for the element.

## _XtypeProperty.xtype~1 {doc}
Extended data type information.

## _UtypeProperty.utype~1 {doc}
The usage-specific or `unique type`_ of the element.

## _UcdProperty.ucd~1 {doc}
The `unified content descriptor`_ for the element.

## _DescriptionProperty.description~1 {doc}

        An optional string describing the element.  Corresponds to the
        DESCRIPTION_ element.
        

## Element {lead}
\#####################################################################
ELEMENT CLASSES

## Element {doc}

    A base class for all classes that represent XML elements in the
    VOTABLE file.
    

## Element.parse {doc}

        For internal use. Parse the XML content of the children of the
        element.

        Parameters
        ----------
        iterator : xml iterable
            An iterator over XML elements as returned by
            `~astropy.utils.xml.iterparser.get_xml_iterator`.

        config : dict
            The configuration dictionary that affects how certain
            elements are read.

        Returns
        -------
        self : `~astropy.io.votable.tree.Element`
            Returns self as a convenience.
        

## Element.to_xml {doc}

        For internal use. Output the element to XML.

        Parameters
        ----------
        w : astropy.utils.xml.writer.XMLWriter object
            An XML writer to write to.
        **kwargs : dict
            Any configuration parameters to control the output.
        

## SimpleElement {doc}

    A base class for simple elements, such as FIELD, PARAM and INFO
    that don't require any special parsing or outputting machinery.
    

## SimpleElementWithContent {doc}

    A base class for simple elements, such as FIELD, PARAM and INFO
    that don't require any special parsing or outputting machinery.
    

## SimpleElementWithContent.content~1 {doc}
The content of the element.

## Link {doc}

    LINK_ elements: used to reference external documents and servers through a URI.

    The keyword arguments correspond to setting members of the same
    name, documented below.
    

## Link.content_role~1 {doc}
Defines the MIME role of the referenced object.

        Must be one of:

          None, 'query', 'hints', 'doc', 'location' or 'type'
        

## Link.content_type~1 {doc}
Defines the MIME content type of the referenced object.

## Link.href~1 {doc}

        A URI to an arbitrary protocol.  The vo package only supports
        http and anonymous ftp.
        

## Info {doc}

    INFO_ elements: arbitrary key-value pairs for extensions to the standard.

    The keyword arguments correspond to setting members of the same
    name, documented below.
    

## Info.name~1 {doc}
[*required*] The key of the key-value pair.

## Info.value~1 {doc}

        [*required*] The value of the key-value pair.  (Always stored
        as a string or unicode string).
        

## Info.content~1 {doc}
The content inside the INFO element.

## Info.ref~1 {doc}

        Refer to another INFO_ element by ID_, defined previously in
        the document.
        

## Info._ref {lead}
TODO: actually apply the reference
if ref is not None:
    try:
        other = self._votable.get_values_by_id(ref, before=self)
    except KeyError:
        vo_raise(
            "VALUES ref='%s', which has not already been defined." %
            self.ref, self._config, self._pos, KeyError)
    self.null = other.null
    self.type = other.type
    self.min = other.min
    self.min_inclusive = other.min_inclusive
    self.max = other.max
    self.max_inclusive = other.max_inclusive
    self._options[:] = other.options

## Info.unit~1 {doc}
A string specifying the units_ for the INFO_.

## Info.unit~2#assign:default_format {lead}
First, parse the unit in the default way, so that we can
still emit a warning if the unit is not to spec.

## Values {doc}

    VALUES_ element: used within FIELD_ and PARAM_ elements to define the domain of values.

    The keyword arguments correspond to setting members of the same
    name, documented below.
    

## Values.null~1 {doc}

        For integral datatypes, *null* is used to define the value
        used for missing values.
        

## Values.type~1 {doc}
Defines the applicability of the domain defined by this VALUES_ element [*required*].

        Must be one of the following strings:

          - 'legal': The domain of this column applies in general to
            this datatype. (default)

          - 'actual': The domain of this column applies only to the
            data enclosed in the parent table.
        

## Values.ref~1 {doc}

        Refer to another VALUES_ element by ID_, defined previously in
        the document, for MIN/MAX/OPTION information.
        

## Values.min~1 {doc}

        The minimum value of the domain.  See :attr:`min_inclusive`.
        

## Values.min_inclusive~1 {doc}
When `True`, the domain includes the minimum value.

## Values.max~1 {doc}

        The maximum value of the domain.  See :attr:`max_inclusive`.
        

## Values.max_inclusive~1 {doc}
When `True`, the domain includes the maximum value.

## Values.options {doc}

        A list of string key-value tuples defining other OPTION
        elements for the domain.  All options are ignored -- they are
        stored for round-tripping purposes only.
        

## Values.is_defaults {doc}

        Are the settings on this ``VALUE`` element all the same as the
        XML defaults?.
        

## Values.is_defaults#return {lead}
If there's nothing meaningful or non-default to write,
don't write anything.

## Values.to_table_column#assign:meta {lead}
Have the ref filled in here

## Field {doc}

    FIELD_ element: describes the datatype of a particular column of data.

    The keyword arguments correspond to setting members of the same
    name, documented below.

    If *ID* is provided, it is used for the column name in the
    resulting recarray of the table.  If no *ID* is provided, *name*
    is used instead.  If neither is provided, an exception will be
    raised.
    

## Field.__init__#if:config.get("verify", "ignore") != "exception" and name == "cprojection" and ID == "cprojection" and ucd == "VOX:WCS_CoordProjection" and datatype == "double" {lead}
TODO: REMOVE ME ----------------------------------------
This is a terrible hack to support Simple Image Access
Protocol results from https://astroarchive.noirlab.edu/ .  It creates a field
for the coordinate projection type of type "double", which
actually contains character data.  We have to hack the field
to store character data, or we can't read it in.  A warning
will be raised when this happens.

## Field.__init__#if:config.get("verify", "ignore") != "exception" and name == "cprojection" and ID == "cprojection" and ucd == "VOX:WCS_CoordProjection" and datatype == "double" {post}
----------------------------------------

## Field.__init__#assign:datatype_mapping/key:unsignedInt {lead}
The following appear in some Vizier tables

## Field.uniqify_names {doc}

        Make sure that all names and titles in a list of fields are
        unique, by appending numbers if necessary.
        

## Field.datatype~1 {doc}
The datatype of the column [*required*].

        Valid values (as defined by the spec) are:

          'boolean', 'bit', 'unsignedByte', 'short', 'int', 'long',
          'char', 'unicodeChar', 'float', 'double', 'floatComplex', or
          'doubleComplex'

        Many VOTABLE files in the wild use 'string' instead of 'char',
        so that is also a valid option, though 'string' will always be
        converted to 'char' when writing the file back out.
        

## Field.precision~1 {doc}

        Along with :attr:`width`, defines the `numerical accuracy`_
        associated with the data.  These values are used to limit the
        precision when writing floating point values back to the XML
        file.  Otherwise, it is purely informational -- the Numpy
        recarray containing the data itself does not use this
        information.
        

## Field.width~1 {doc}

        Along with :attr:`precision`, defines the `numerical
        accuracy`_ associated with the data.  These values are used to
        limit the precision when writing floating point values back to
        the XML file.  Otherwise, it is purely informational -- the
        Numpy recarray containing the data itself does not use this
        information.
        

## Field.ref~1#decorator:property {lead}
ref on FIELD and PARAM behave differently than elsewhere -- here
they're just informational, such as to refer to a coordinate
system.

## Field.ref~1 {doc}

        On FIELD_ elements, ref is used only for informational
        purposes, for example to refer to a COOSYS_ or TIMESYS_ element.
        

## Field.unit~1 {doc}
A string specifying the units_ for the FIELD_.

## Field.unit~2#assign:default_format {lead}
First, parse the unit in the default way, so that we can
still emit a warning if the unit is not to spec.

## Field.arraysize~1 {doc}

        Specifies the size of the multidimensional array if this
        FIELD_ contains more than a single value.

        See `multidimensional arrays`_.
        

## Field.type~1 {doc}

        The type attribute on FIELD_ elements is reserved for future
        extensions.
        

## Field.values~1 {doc}

        A :class:`Values` instance (or `None`) defining the domain
        of the column.
        

## Field.links {doc}

        A list of :class:`Link` instances used to reference more
        details about the meaning of the FIELD_.  This is purely
        informational and is not used by the `astropy.io.votable`
        package.
        

## Field.to_table_column {doc}

        Sets the attributes of a given `astropy.table.Column` instance
        to match the information in this `Field`.
        

## Field.to_table_column#if:self.unit is not None/assign:column.unit {lead}
TODO: Use units framework when it's available

## Field.from_table_column {doc}

        Restores a `Field` instance from a given
        `astropy.table.Column` instance.
        

## Field.from_table_column#if:column.info.unit is not None {lead}
TODO: Use the unit framework when available

## Field.from_table_column#return {lead}
TODO: Parse format into precision and width

## Param {doc}

    PARAM_ element: constant-valued columns in the data.

    :class:`Param` objects are a subclass of :class:`Field`, and have
    all of its methods and members.  Additionally, it defines :attr:`value`.
    

## Param.value~1 {doc}

        [*required*] The constant value of the parameter.  Its type is
        determined by the :attr:`~Field.datatype` member.
        

## Param.to_xml#if:self._value is None {lead}
We must always have a value

## CooSys {doc}

    COOSYS_ element: defines a coordinate system.

    The keyword arguments correspond to setting members of the same
    name, documented below.
    

## CooSys.__init__#if:config.get("version_1_2_or_later") and not config.get( "version_1_3_or_later" ) {lead}
COOSYS was deprecated in 1.2 but then re-instated in 1.3

## CooSys.ID~1 {doc}

        [*required*] The XML ID of the COOSYS_ element, used for
        cross-referencing.  May be `None` or a string conforming to
        XML ID_ syntax.
        

## CooSys.system~1 {doc}
Specifies the type of coordinate system.

        Valid choices are:

          'eq_FK4', 'eq_FK5', 'ICRS', 'ecl_FK4', 'ecl_FK5', 'galactic',
          'supergalactic', 'xy', 'barycentric', or 'geo_app'
        

## CooSys.equinox~1 {doc}

        A parameter required to fix the equatorial or ecliptic systems
        (as e.g. "J2000" as the default "eq_FK5" or "B1950" as the
        default "eq_FK4").
        

## CooSys.epoch~1 {doc}

        Specifies the epoch of the positions.  It must be a string
        specifying an astronomical year.
        

## TimeSys {doc}

    TIMESYS_ element: defines a time system.

    The keyword arguments correspond to setting members of the same
    name, documented below.
    

## TimeSys.__init__#if:not config["version_1_4_or_later"] {lead}
TIMESYS is supported starting in version 1.4

## TimeSys.ID~1 {doc}

        [*required*] The XML ID of the TIMESYS_ element, used for
        cross-referencing.  Must be a string conforming to
        XML ID_ syntax.
        

## TimeSys.timeorigin~1 {doc}

        Specifies the time origin of the time coordinate,
        given as a Julian Date for the the time scale and
        reference point defined. It is usually given as a
        floating point literal; for convenience, the magic
        strings "MJD-origin" (standing for 2400000.5) and
        "JD-origin" (standing for 0) are also allowed.

        The timeorigin attribute MUST be given unless the
        time’s representation contains a year of a calendar
        era, in which case it MUST NOT be present. In VOTables,
        these representations currently are Gregorian calendar
        years with xtype="timestamp", or years in the Julian
        or Besselian calendar when a column has yr, a, or Ba as
        its unit and no time origin is given.
        

## TimeSys.timescale~1 {doc}

        [*required*] String specifying the time scale used. Values
        should be taken from the IVOA timescale vocabulary (documented
        at http://www.ivoa.net/rdf/timescale).
        

## TimeSys.refposition~1 {doc}

        [*required*] String specifying the reference position. Values
        should be taken from the IVOA refposition vocabulary (documented
        at http://www.ivoa.net/rdf/refposition).
        

## FieldRef {doc}

    FIELDref_ element: used inside of GROUP_ elements to refer to remote FIELD_ elements.
    

## FieldRef.__init__ {doc}

        *table* is the :class:`Table` object that this :class:`FieldRef`
        is a member of.

        *ref* is the ID to reference a :class:`Field` object defined
        elsewhere.
        

## FieldRef.ref~1 {doc}
The ID_ of the FIELD_ that this FIELDref_ references.

## FieldRef.get_ref {doc}

        Lookup the :class:`Field` instance that this :class:`FieldRef`
        references.
        

## ParamRef {doc}

    PARAMref_ element: used inside of GROUP_ elements to refer to remote PARAM_ elements.

    The keyword arguments correspond to setting members of the same
    name, documented below.

    It contains the following publicly-accessible members:

      *ref*: An XML ID referring to a <PARAM> element.
    

## ParamRef.ref~1 {doc}
The ID_ of the PARAM_ that this PARAMref_ references.

## ParamRef.get_ref {doc}

        Lookup the :class:`Param` instance that this :class:``PARAMref``
        references.
        

## Group {doc}

    GROUP_ element: groups FIELD_ and PARAM_ elements.

    This information is currently ignored by the vo package---that is
    the columns in the recarray are always flat---but the grouping
    information is stored so that it can be written out again to the
    XML file.

    The keyword arguments correspond to setting members of the same
    name, documented below.
    

## Group.ref~1 {doc}

        Currently ignored, as it's not clear from the spec how this is
        meant to work.
        

## Group.entries {doc}

        [read-only] A list of members of the GROUP_.  This list may
        only contain objects of type :class:`Param`, :class:`Group`,
        :class:`ParamRef` and :class:`FieldRef`.
        

## Group.iter_fields_and_params {doc}

        Recursively iterate over all :class:`Param` elements in this
        :class:`Group`.
        

## Group.iter_groups {doc}

        Recursively iterate over all sub-:class:`Group` instances in
        this :class:`Group`.
        

## Table {doc}

    TABLE_ element: optionally contains data.

    It contains the following publicly-accessible and mutable
    attribute:

        *array*: A Numpy masked array of the data itself, where each
        row is a row of votable data, and columns are named and typed
        based on the <FIELD> elements of the table.  The mask is
        parallel to the data array, except for variable-length fields.
        For those fields, the numpy array's column type is "object"
        (``"O"``), and another masked array is stored there.

    If the Table contains no data, (for example, its enclosing
    :class:`Resource` has :attr:`~Resource.type` == 'meta') *array*
    will have zero-length.

    The keyword arguments correspond to setting members of the same
    name, documented below.
    

## Table.ref~2 {doc}

        Refer to another TABLE, previously defined, by the *ref* ID_
        for all metadata (FIELD_, PARAM_ etc.) information.
        

## Table.ref~2#call:xmlutil.check_id {lead}
When the ref changes, we want to verify that it will work
by actually going and looking for the referenced table.
If found, set a bunch of properties in this table based
on the other one.

## Table.format~1 {doc}
The serialization format of the table [*required*].

        Must be one of:

          'tabledata' (TABLEDATA_), 'binary' (BINARY_), 'binary2' (BINARY2_)
          'fits' (FITS_).

        Note that the 'fits' format, since it requires an external
        file, can not be written out.  Any file read in with 'fits'
        format will be read out, by default, in 'tabledata' format.

        See :ref:`astropy:votable-serialization`.
        

## Table.nrows {doc}

        [*immutable*] The number of rows in the table, as specified in
        the XML file.
        

## Table.fields {doc}

        A list of :class:`Field` objects describing the types of each
        of the data columns.
        

## Table.params {doc}

        A list of parameters (constant-valued columns) for the
        table.  Must contain only :class:`Param` objects.
        

## Table.groups {doc}

        A list of :class:`Group` objects describing how the columns
        and parameters are grouped.  Currently this information is
        only kept around for round-tripping and informational
        purposes.
        

## Table.links {doc}

        A list of :class:`Link` objects (pointers to other documents
        or servers through a URI) for the table.
        

## Table.infos {doc}

        A list of :class:`Info` objects for the table.  Allows for
        post-operational diagnostics.
        

## Table.is_empty {doc}

        Returns True if this table doesn't contain any real data
        because it was skipped over by the parser (through use of the
        ``table_number`` kwarg).
        

## Table.create_arrays {doc}

        Create a new array to hold the data based on the current set
        of fields, and store them in the *array* and member variable.
        Any data in the existing array will be lost.

        *nrows*, if provided, is the number of rows to allocate.
        

## Table.create_arrays#if:len(fields) == 0/else/call:Field.uniqify_names {lead}
for field in fields: field._setup(config)

## Table._resize_strategy {doc}

        Return a new (larger) size based on size, used for
        reallocating an array when it fills up.  This is in its own
        function so the resizing strategy can be easily replaced.
        

## Table._resize_strategy#if:size == 0 {lead}
Once we go beyond 0, make a big step -- after that use a
factor of 1.5 to help keep memory usage compact

## Table.parse#assign:table_number {lead}
If we've requested to read in only a specific table, skip
all others

## Table.parse#if:self.ref is not None/assign:self.ref {lead~1}
This table doesn't have its own datatype descriptors, it
just references those from another table.

## Table.parse#if:self.ref is not None/assign:self.ref {lead~2}
This is to call the property setter to go and get the
referenced information

## Table.parse#if:self.ref is not None/else/for:start, tag, data, pos in iterator/if:start/else/if:tag == "DESCRIPTION"/elif:tag == "TABLE"/call:Field.uniqify_names {lead}
For error checking purposes

## Table.parse#if:self.ref is not None/else/for:start, tag, data, pos in iterator/if:start/else/if:tag == "DESCRIPTION"/elif:tag == "TABLE"/call:self.create_arrays {lead}
We still need to create arrays, even if the file
contains no DATA section

## Table.parse#if:not columns {lead}
Deal with a subset of the columns, if requested.

## Table._parse_tabledata#assign:invalid {lead}
Since we don't know the number of rows up front, we'll
reallocate the record array to make room as we go.  This
prevents the need to scan through the XML twice.  The
allocation is by factors of 1.5.

## Table._parse_tabledata#assign:array~1 {lead}
Need to have only one reference so that we can resize the
array

## Table._parse_tabledata#for:start, tag, data, pos in iterator/if:tag == "TR"/assign:row {lead}
Now parse one row

## Table._parse_tabledata#assign:alloc_rows~2 {lead}
Now, resize the array to the exact number of rows we need and
put the last chunk values in there.

## Table._parse_binary#assign:array~1 {lead}
Need to have only one reference so that we can resize the
array

## Table._parse_binary#while:True/if:numrows >= alloc_rows {lead}
Resize result arrays if necessary

## Table._parse_binary#while:True/try/if:mode == 2/for:i, f in enumerate(fields) {lead}
Ignore the mask for string columns (see issue 8995)

## Table.to_table {doc}

        Convert this VO Table to an `astropy.table.Table` instance.

        Parameters
        ----------
        use_names_over_ids : bool, optional
           When `True` use the ``name`` attributes of columns as the
           names of columns in the `astropy.table.Table` instance.
           Since names are not guaranteed to be unique, this may cause
           some columns to be renamed by appending numbers to the end.
           Otherwise (default), use the ID attributes as the column
           names.

        .. warning::
           Variable-length array fields may not be restored
           identically when round-tripping through the
           `astropy.table.Table` instance.
        

## Table.from_table {doc}

        Create a `Table` instance from a given `astropy.table.Table`
        instance.
        

## Table.iter_fields_and_params {doc}

        Recursively iterate over all FIELD and PARAM elements in the
        TABLE.
        

## Table.iter_groups {doc}

        Recursively iterate over all GROUP elements in the TABLE.
        

## Resource {doc}

    RESOURCE_ element: Groups TABLE_ and RESOURCE_ elements.

    The keyword arguments correspond to setting members of the same
    name, documented below.
    

## Resource.type~1 {doc}
The type of the resource [*required*].

        Must be either:

          - 'results': This resource contains actual result values
            (default)

          - 'meta': This resource contains only datatype descriptions
            (FIELD_ elements), but no actual data.
        

## Resource.extra_attributes {doc}
Dictionary of extra attributes of the RESOURCE_ element.

        This is dictionary of string keys to string values containing any
        extra attributes of the RESOURCE_ element that are not defined
        in the specification. The specification explicitly allows
        for extra attributes here, but nowhere else.
        

## Resource.coordinate_systems {doc}

        A list of coordinate system definitions (COOSYS_ elements) for
        the RESOURCE_.  Must contain only `CooSys` objects.
        

## Resource.time_systems {doc}

        A list of time system definitions (TIMESYS_ elements) for
        the RESOURCE_.  Must contain only `TimeSys` objects.
        

## Resource.infos {doc}

        A list of informational parameters (key-value pairs) for the
        resource.  Must only contain `Info` objects.
        

## Resource.groups {doc}

        A list of groups.
        

## Resource.params {doc}

        A list of parameters (constant-valued columns) for the
        resource.  Must contain only `Param` objects.
        

## Resource.links {doc}

        A list of links (pointers to other documents or servers
        through a URI) for the resource.  Must contain only `Link`
        objects.
        

## Resource.tables {doc}

        A list of tables in the resource.  Must contain only
        `Table` objects.
        

## Resource.resources {doc}

        A list of nested resources inside this resource.  Must contain
        only `Resource` objects.
        

## Resource.iter_tables {doc}

        Recursively iterates over all tables in the resource and
        nested resources.
        

## Resource.iter_fields_and_params {doc}

        Recursively iterates over all FIELD_ and PARAM_ elements in
        the resource, its tables and nested resources.
        

## Resource.iter_coosys {doc}

        Recursively iterates over all the COOSYS_ elements in the
        resource and nested resources.
        

## Resource.iter_timesys {doc}

        Recursively iterates over all the TIMESYS_ elements in the
        resource and nested resources.
        

## Resource.iter_info {doc}

        Recursively iterates over all the INFO_ elements in the
        resource and nested resources.
        

## VOTableFile {doc}

    VOTABLE_ element: represents an entire file.

    The keyword arguments correspond to setting members of the same
    name, documented below.

    *version* is settable at construction time only, since conformance
    tests for building the rest of the structure depend on it.
    

## VOTableFile.version~1 {doc}

        The version of the VOTable specification that the file uses.
        

## VOTableFile.coordinate_systems {doc}

        A list of coordinate system descriptions for the file.  Must
        contain only `CooSys` objects.
        

## VOTableFile.time_systems {doc}

        A list of time system descriptions for the file.  Must
        contain only `TimeSys` objects.
        

## VOTableFile.params {doc}

        A list of parameters (constant-valued columns) that apply to
        the entire file.  Must contain only `Param` objects.
        

## VOTableFile.infos {doc}

        A list of informational parameters (key-value pairs) for the
        entire file.  Must only contain `Info` objects.
        

## VOTableFile.resources {doc}

        A list of resources, in the order they appear in the file.
        Must only contain `Resource` objects.
        

## VOTableFile.groups {doc}

        A list of groups, in the order they appear in the file.  Only
        supported as a child of the VOTABLE element in VOTable 1.2 or
        later.
        

## VOTableFile._version_namespace_map {lead}
Map VOTable version numbers to namespace URIs and schema information.

## VOTableFile._version_namespace_map#key:1.1 {lead}
Version 1.0 isn't well-supported, but is allowed on parse (with a warning).
It used DTD rather than schema, so this information would not be useful.
By omitting 1.0 from this dict we can use the keys as the list of versions
that are allowed in various other checks.

## VOTableFile._version_namespace_map#key:1.3 {lead}
With 1.3 we'll be more explicit with the schema location.
- xsi:schemaLocation uses the namespace name along with the URL
  to reference it.
- For convenience, but somewhat confusingly, the namespace URIs
  are also usable URLs for accessing an applicable schema.
  However to avoid confusion, we'll use the explicit schema URL.

## VOTableFile._version_namespace_map#key:1.4 {lead}
With 1.4 namespace URIs stopped incrementing with minor version changes
so we use the same URI as with 1.3.  See this IVOA note for more info:
http://www.ivoa.net/documents/Notes/XMLVers/20180529/

## VOTableFile.to_xml {doc}

        Write to an XML file.

        Parameters
        ----------
        fd : str or file-like
            Where to write the file. If a file-like object, must be writable.

        compressed : bool, optional
            When `True`, write to a gzip-compressed file.  (Default:
            `False`)

        tabledata_format : str, optional
            Override the format of the table(s) data to write.  Must
            be one of ``tabledata`` (text representation), ``binary`` or
            ``binary2``.  By default, use the format that was specified
            in each `Table` object as it was created or read in.  See
            :ref:`astropy:votable-serialization`.
        

## VOTableFile.to_xml#with:util.convert_to_writable_filelike(fd, compressed=compressed)/assign:votable_attr {lead}
Build the VOTABLE tag attributes.

## VOTableFile.iter_tables {doc}

        Iterates over all tables in the VOTable file in a "flat" way,
        ignoring the nesting of resources etc.
        

## VOTableFile.get_first_table {doc}

        Often, you know there is only one table in the file, and
        that's all you need.  This method returns that first table.
        

## VOTableFile.get_table_by_index {doc}

        Get a table by its ordinal position in the file.
        

## VOTableFile.iter_fields_and_params {doc}

        Recursively iterate over all FIELD_ and PARAM_ elements in the
        VOTABLE_ file.
        

## VOTableFile.iter_values {doc}

        Recursively iterate over all VALUES_ elements in the VOTABLE_
        file.
        

## VOTableFile.iter_groups {doc}

        Recursively iterate over all GROUP_ elements in the VOTABLE_
        file.
        

## VOTableFile.iter_coosys {doc}

        Recursively iterate over all COOSYS_ elements in the VOTABLE_
        file.
        

## VOTableFile.iter_timesys {doc}

        Recursively iterate over all TIMESYS_ elements in the VOTABLE_
        file.
        

## VOTableFile.iter_info {doc}

        Recursively iterate over all INFO_ elements in the VOTABLE_
        file.
        

## VOTableFile.set_all_tables_format {doc}

        Set the output storage format of all tables in the file.
        

## VOTableFile.from_table {doc}

        Create a `VOTableFile` instance from a given
        `astropy.table.Table` instance.

        Parameters
        ----------
        table_id : str, optional
            Set the given ID attribute on the returned Table instance.
        
