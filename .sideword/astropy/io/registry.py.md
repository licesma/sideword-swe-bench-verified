---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## IORegistryError {doc}
Custom error for registry clashes.
    

## _delayed_docs_classes {lead}
If multiple formats are added to one class the update of the docs is quite
expensive. Classes for which the doc update is temporarly delayed are added
to this set.

## delay_doc_updates {doc}
Contextmanager to disable documentation updates when registering
    reader and writer. The documentation is only built once when the
    contextmanager exits.

    .. versionadded:: 1.3

    Parameters
    ----------
    cls : class
        Class for which the documentation updates should be delayed.

    Notes
    -----
    Registering mutliple readers and writers can cause significant overhead
    because the documentation of the corresponding ``read`` and ``write``
    methods are build every time.

    .. warning::
        This contextmanager is experimental and may be replaced by a more
        general approach.

    Examples
    --------
    see for example the source code of ``astropy.table.__init__``.
    

## get_formats {doc}

    Get the list of registered I/O formats as a Table.

    Parameters
    ----------
    data_class : classobj, optional
        Filter readers/writer to match data class (default = all classes).

    readwrite : str or None, optional
        Search only for readers (``"Read"``) or writers (``"Write"``). If None
        search for both.  Default is None.

        .. versionadded:: 1.3

    Returns
    -------
    format_table : Table
        Table of available I/O formats.
    

## get_formats#for:format_class in format_classes/assign:ascii_format_class {lead}
Check if this is a short name (e.g. 'rdb') which is deprecated in
favor of the full 'ascii.rdb'.

## get_formats#if:rows {lead}
Sorting the list of tuples is much faster than sorting it after the table
is created. (#5262)

## get_formats#if:rows/assign:data {lead}
Indices represent "Data Class", "Deprecated" and "Format".

## _update__doc__ {doc}

    Update the docstring to include all the available readers / writers for the
    ``data_class.read`` or ``data_class.write`` functions (respectively).
    

## _update__doc__#assign:class_readwrite_func {lead}
Get the existing read or write method and its docstring

## _update__doc__#if:not isinstance(class_readwrite_func.__doc__, str)/return {lead}
No docstring--could just be test code, or possibly code compiled
without docstrings

## _update__doc__#assign:sep_indices {lead}
Find the location of the existing formats table if it exists

## _update__doc__#if:sep_indices/assign:chop_index {lead}
Chop off the existing formats table, including the initial blank line

## _update__doc__#assign:matches {lead}
Find the minimum indent, skipping the first line because it might be odd

## _update__doc__#assign:format_table {lead}
Get the available unified I/O formats for this class
Include only formats that have a reader, and drop the 'Data class' column

## _update__doc__#assign:new_lines~1 {lead}
Get the available formats as a table, then munge the output of pformat()
a bit and put it into the docstring.

## _update__doc__#if:'Deprecated' in format_table.colnames {lead}
Check for deprecated names and include a warning at the end.

## _update__doc__#try {lead}
Depending on Python version and whether class_readwrite_func is
an instancemethod or classmethod, one of the following will work.

## register_reader {doc}

    Register a reader function.

    Parameters
    ----------
    data_format : str
        The data format identifier. This is the string that will be used to
        specify the data type when reading.
    data_class : classobj
        The class of the object that the reader produces.
    function : function
        The function to read in a data object.
    force : bool, optional
        Whether to override any existing function if already present.
        Default is ``False``.
    

## unregister_reader {doc}

    Unregister a reader function

    Parameters
    ----------
    data_format : str
        The data format identifier.
    data_class : classobj
        The class of the object that the reader produces.
    

## register_writer {doc}

    Register a table writer function.

    Parameters
    ----------
    data_format : str
        The data format identifier. This is the string that will be used to
        specify the data type when writing.
    data_class : classobj
        The class of the object that can be written.
    function : function
        The function to write out a data object.
    force : bool, optional
        Whether to override any existing function if already present.
        Default is ``False``.
    

## unregister_writer {doc}

    Unregister a writer function

    Parameters
    ----------
    data_format : str
        The data format identifier.
    data_class : classobj
        The class of the object that can be written.
    

## unregister_identifier {doc}

    Unregister an identifier function

    Parameters
    ----------
    data_format : str
        The data format identifier.
    data_class : classobj
        The class of the object that can be read/written.
    

## identify_format {doc}
Loop through identifiers to see which formats match.

    Parameters
    ----------
    origin : str
        A string ``"read`` or ``"write"`` identifying whether the file is to be
        opened for reading or writing.
    data_class_required : object
        The specified class for the result of `read` or the class that is to be
        written.
    path : str, other path object or None
        The path to the file or None.
    fileobj : File object or None.
        An open file object to read the file's contents, or ``None`` if the
        file could not be opened.
    args : sequence
        Positional arguments for the `read` or `write` function. Note that
        these must be provided as sequence.
    kwargs : dict-like
        Keyword arguments for the `read` or `write` function. Note that this
        parameter must be `dict`-like.

    Returns
    -------
    valid_formats : list
        List of matching formats.
    

## get_reader {doc}
Get reader for ``data_format``.

    Parameters
    ----------
    data_format : str
        The data format identifier. This is the string that is used to
        specify the data type when reading/writing.
    data_class : classobj
        The class of the object that can be written.

    Returns
    -------
    reader : callable
        The registered reader function for this format and class.
    

## get_writer {doc}
Get writer for ``data_format``.

    Parameters
    ----------
    data_format : str
        The data format identifier. This is the string that is used to
        specify the data type when reading/writing.
    data_class : classobj
        The class of the object that can be written.

    Returns
    -------
    writer : callable
        The registered writer function for this format and class.
    

## read {doc}

    Read in data.

    The arguments passed to this method depend on the format.
    

## read#try/if:format is None/if:len(args)/if:isinstance(args[0], PATH_TYPES)/if:isinstance(args[0], pathlib.Path) {lead}
path might be a pathlib.Path object

## read#try/if:not isinstance(data, cls)/try {lead}
User has read with a subclass where only the parent class is
registered.  This returns the parent class, so try coercing
to desired subclass.

## write {doc}

    Write out data.

    The arguments passed to this method depend on the format.
    

## write#if:format is None/if:len(args)/if:isinstance(args[0], PATH_TYPES)/if:isinstance(args[0], pathlib.Path) {lead}
path might be a pathlib.Path object

## _is_best_match {doc}

    Determine if class2 is the "best" match for class1 in the list
    of classes.  It is assumed that (class2 in classes) is True.
    class2 is the the best match if:

    - ``class1`` is a subclass of ``class2`` AND
    - ``class2`` is the nearest ancestor of ``class1`` that is in classes
      (which includes the case that ``class1 is class2``)
    

## _is_best_match#if:issubclass(class1, class2)/for:parent in class1.__mro__/if:parent is class2 {trail}
class2 is closest registered ancestor

## _is_best_match#if:issubclass(class1, class2)/for:parent in class1.__mro__/if:parent in classes {trail}
class2 was superceded

## _get_valid_format {doc}

    Returns the first valid format that can be used to read/write the data in
    question.  Mode can be either 'read' or 'write'.
    
