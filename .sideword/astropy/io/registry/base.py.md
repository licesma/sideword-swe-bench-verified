---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## IORegistryError {doc}
Custom error for registry clashes.
    

## _UnifiedIORegistryBase {lead}
-----------------------------------------------------------------------------

## _UnifiedIORegistryBase {doc}
Base class for registries in Astropy's Unified IO.

    This base class provides identification functions and miscellaneous
    utilities. For an example how to build a registry subclass we suggest
    :class:`~astropy.io.registry.UnifiedInputRegistry`, which enables
    read-only registries. These higher-level subclasses will probably serve
    better as a baseclass, for instance
    :class:`~astropy.io.registry.UnifiedIORegistry` subclasses both
    :class:`~astropy.io.registry.UnifiedInputRegistry` and
    :class:`~astropy.io.registry.UnifiedOutputRegistry` to enable both
    reading from and writing to files.

    .. versionadded:: 5.0

    

## _UnifiedIORegistryBase._identifiers {lead}
registry of identifier functions

## _UnifiedIORegistryBase._registries {lead}
what this class can do: e.g. 'read' &/or 'write'

## _UnifiedIORegistryBase._registries_order#item:"identify" {trail}
match keys in `_registries`

## _UnifiedIORegistryBase._delayed_docs_classes {lead}
If multiple formats are added to one class the update of the docs is quite
expensive. Classes for which the doc update is temporarly delayed are added
to this set.

## _UnifiedIORegistryBase.available_registries {doc}
Available registries.

        Returns
        -------
        ``dict_keys``
        

## _UnifiedIORegistryBase.get_formats {doc}

        Get the list of registered formats as a `~astropy.table.Table`.

        Parameters
        ----------
        data_class : class or None, optional
            Filter readers/writer to match data class (default = all classes).
        filter_on : str or None, optional
            Which registry to show. E.g. "identify"
            If None search for both.  Default is None.

        Returns
        -------
        format_table : :class:`~astropy.table.Table`
            Table of available I/O formats.

        Raises
        ------
        ValueError
            If ``filter_on`` is not None nor a registry name.
        

## _UnifiedIORegistryBase.get_formats#assign:colnames {lead}
set up the column names

## _UnifiedIORegistryBase.get_formats#assign:regs {lead}
registries

## _UnifiedIORegistryBase.get_formats#assign:format_classes/arg:key/arg:0 {post}
the format classes from all registries except "identify"

## _UnifiedIORegistryBase.get_formats#for:(fmt, cls) in format_classes/if:data_class is not None and not self._is_best_match( data_class, cls, format_classes) {lead}
see if can skip, else need to document in row

## _UnifiedIORegistryBase.get_formats#for:(fmt, cls) in format_classes/assign:has_ {lead}
flags for each registry

## _UnifiedIORegistryBase.get_formats#for:(fmt, cls) in format_classes/assign:ascii_format_class {lead}
Check if this is a short name (e.g. 'rdb') which is deprecated in
favor of the full 'ascii.rdb'.

## _UnifiedIORegistryBase.get_formats#for:(fmt, cls) in format_classes/assign:deprecated {lead}
deprecation flag

## _UnifiedIORegistryBase.get_formats#for:(fmt, cls) in format_classes/call:rows.append {lead}
add to rows

## _UnifiedIORegistryBase.get_formats#if:str(filter_on).lower() in self._registries_order {lead}
filter_on can be in self_registries_order or None

## _UnifiedIORegistryBase.get_formats#if:rows {lead}
Sorting the list of tuples is much faster than sorting it after the
table is created. (#5262)

## _UnifiedIORegistryBase.get_formats#if:rows/assign:data {lead}
Indices represent "Data Class", "Deprecated" and "Format".

## _UnifiedIORegistryBase.get_formats#with:warnings.catch_warnings() {lead}
make table
need to filter elementwise comparison failure issue
https://github.com/numpy/numpy/issues/6784

## _UnifiedIORegistryBase.delay_doc_updates {doc}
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
        Registering multiple readers and writers can cause significant overhead
        because the documentation of the corresponding ``read`` and ``write``
        methods are build every time.

        Examples
        --------
        see for example the source code of ``astropy.table.__init__``.
        

## _UnifiedIORegistryBase.register_identifier {lead}
=========================================================================
Identifier methods

## _UnifiedIORegistryBase.register_identifier {doc}

        Associate an identifier function with a specific data type.

        Parameters
        ----------
        data_format : str
            The data format identifier. This is the string that is used to
            specify the data type when reading/writing.
        data_class : class
            The class of the object that can be written.
        identifier : function
            A function that checks the argument specified to `read` or `write` to
            determine whether the input can be interpreted as a table of type
            ``data_format``. This function should take the following arguments:

               - ``origin``: A string ``"read"`` or ``"write"`` identifying whether
                 the file is to be opened for reading or writing.
               - ``path``: The path to the file.
               - ``fileobj``: An open file object to read the file's contents, or
                 `None` if the file could not be opened.
               - ``*args``: Positional arguments for the `read` or `write`
                 function.
               - ``**kwargs``: Keyword arguments for the `read` or `write`
                 function.

            One or both of ``path`` or ``fileobj`` may be `None`.  If they are
            both `None`, the identifier will need to work from ``args[0]``.

            The function should return True if the input can be identified
            as being of format ``data_format``, and False otherwise.
        force : bool, optional
            Whether to override any existing function if already present.
            Default is ``False``.

        Examples
        --------
        To set the identifier based on extensions, for formats that take a
        filename as a first argument, you can do for example

        .. code-block:: python

            from astropy.io.registry import register_identifier
            from astropy.table import Table
            def my_identifier(*args, **kwargs):
                return isinstance(args[0], str) and args[0].endswith('.tbl')
            register_identifier('ipac', Table, my_identifier)
            unregister_identifier('ipac', Table)
        

## _UnifiedIORegistryBase.unregister_identifier {doc}

        Unregister an identifier function

        Parameters
        ----------
        data_format : str
            The data format identifier.
        data_class : class
            The class of the object that can be read/written.
        

## _UnifiedIORegistryBase.identify_format {doc}
Loop through identifiers to see which formats match.

        Parameters
        ----------
        origin : str
            A string ``"read`` or ``"write"`` identifying whether the file is to be
            opened for reading or writing.
        data_class_required : object
            The specified class for the result of `read` or the class that is to be
            written.
        path : str or path-like or None
            The path to the file or None.
        fileobj : file-like or None.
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
        

## _UnifiedIORegistryBase._get_format_table_str {lead}
=========================================================================
Utils

## _UnifiedIORegistryBase._get_format_table_str {doc}
``get_formats()``, without column "Data class", as a str.

## _UnifiedIORegistryBase._is_best_match {doc}

        Determine if class2 is the "best" match for class1 in the list
        of classes.  It is assumed that (class2 in classes) is True.
        class2 is the the best match if:

        - ``class1`` is a subclass of ``class2`` AND
        - ``class2`` is the nearest ancestor of ``class1`` that is in classes
          (which includes the case that ``class1 is class2``)
        

## _UnifiedIORegistryBase._is_best_match#if:issubclass(class1, class2)/for:parent in class1.__mro__/if:parent is class2 {trail}
class2 is closest registered ancestor

## _UnifiedIORegistryBase._is_best_match#if:issubclass(class1, class2)/for:parent in class1.__mro__/if:parent in classes {trail}
class2 was superceded

## _UnifiedIORegistryBase._get_valid_format {doc}

        Returns the first valid format that can be used to read/write the data in
        question.  Mode can be either 'read' or 'write'.
        

## _UnifiedIORegistryBase._get_highest_priority_format {doc}

        Returns the reader or writer with the highest priority. If it is a tie,
        error.
        

## _UnifiedIORegistryBase._get_highest_priority_format#for:format in valid_formats/try/except:KeyError/assign:priority {lead}
We could throw an exception here, but get_reader/get_writer handle
this case better, instead maximally deprioritise the format.

## _UnifiedIORegistryBase._update__doc__ {doc}

        Update the docstring to include all the available readers / writers for
        the ``data_class.read``/``data_class.write`` functions (respectively).
        Don't update if the data_class does not have the relevant method.
        

## _UnifiedIORegistryBase._update__doc__#if:not hasattr(data_class, readwrite) {lead}
abort if method "readwrite" isn't on data_class

## _UnifiedIORegistryBase._update__doc__#assign:class_readwrite_func {lead}
Get the existing read or write method and its docstring

## _UnifiedIORegistryBase._update__doc__#if:not isinstance(class_readwrite_func.__doc__, str)/return {lead}
No docstring--could just be test code, or possibly code compiled
without docstrings

## _UnifiedIORegistryBase._update__doc__#assign:sep_indices {lead}
Find the location of the existing formats table if it exists

## _UnifiedIORegistryBase._update__doc__#if:sep_indices/assign:chop_index {lead}
Chop off the existing formats table, including the initial blank line

## _UnifiedIORegistryBase._update__doc__#assign:matches {lead}
Find the minimum indent, skipping the first line because it might be odd

## _UnifiedIORegistryBase._update__doc__#assign:format_table {lead}
Get the available unified I/O formats for this class
Include only formats that have a reader, and drop the 'Data class' column

## _UnifiedIORegistryBase._update__doc__#assign:new_lines~1 {lead}
Get the available formats as a table, then munge the output of pformat()
a bit and put it into the docstring.

## _UnifiedIORegistryBase._update__doc__#if:'Deprecated' in format_table.colnames {lead}
Check for deprecated names and include a warning at the end.

## _UnifiedIORegistryBase._update__doc__#if:isinstance(class_readwrite_func, UnifiedReadWrite) {lead}
Depending on Python version and whether class_readwrite_func is
an instancemethod or classmethod, one of the following will work.
