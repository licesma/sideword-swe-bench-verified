---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## PATH_TYPES#item:str {trail}
TODO! include bytes

## _expand_user_in_args#if:len(args) and isinstance(args[0], PATH_TYPES) {lead}
Conservatively attempt to apply `os.path.expanduser` to the first
argument, which can be either a path or the contents of a table.

## UnifiedInputRegistry {lead}
-----------------------------------------------------------------------------

## UnifiedInputRegistry.__init__#call:super().__init__ {trail}
set _identifiers

## UnifiedInputRegistry.register_reader {lead}
=========================================================================
Read methods

## UnifiedInputRegistry.register_reader {doc}

        Register a reader function.

        Parameters
        ----------
        data_format : str
            The data format identifier. This is the string that will be used to
            specify the data type when reading.
        data_class : class
            The class of the object that the reader produces.
        function : function
            The function to read in a data object.
        force : bool, optional
            Whether to override any existing function if already present.
            Default is ``False``.
        priority : int, optional
            The priority of the reader, used to compare possible formats when
            trying to determine the best reader to use. Higher priorities are
            preferred over lower priorities, with the default priority being 0
            (negative numbers are allowed though).
        

## UnifiedInputRegistry.unregister_reader {doc}

        Unregister a reader function.

        Parameters
        ----------
        data_format : str
            The data format identifier.
        data_class : class
            The class of the object that the reader produces.
        

## UnifiedInputRegistry.get_reader {doc}
Get reader for ``data_format``.

        Parameters
        ----------
        data_format : str
            The data format identifier. This is the string that is used to
            specify the data type when reading/writing.
        data_class : class
            The class of the object that can be written.

        Returns
        -------
        reader : callable
            The registered reader function for this format and class.
        

## UnifiedInputRegistry.read {doc}

        Read in data.

        Parameters
        ----------
        cls : class
        *args
            The arguments passed to this method depend on the format.
        format : str or None
        cache : bool
            Whether to cache the results of reading in the data.
        **kwargs
            The arguments passed to this method depend on the format.

        Returns
        -------
        object or None
            The output of the registered reader.
        

## UnifiedInputRegistry.read#try/assign:args {lead}
Expand a tilde-prefixed path if present in args[0]

## UnifiedInputRegistry.read#try/if:format is None/if:len(args)/if:isinstance(args[0], PATH_TYPES) and not os.path.isdir(args[0])/if:isinstance(args[0], os.PathLike) {lead}
path might be a os.PathLike object

## UnifiedInputRegistry.read#try/if:not isinstance(data, cls)/try {lead}
User has read with a subclass where only the parent class is
registered.  This returns the parent class, so try coercing
to desired subclass.

## UnifiedOutputRegistry {lead}
-----------------------------------------------------------------------------

## UnifiedOutputRegistry {doc}
Write-only Registry.

    .. versionadded:: 5.0
    

## UnifiedOutputRegistry.register_writer {lead}
=========================================================================
Write Methods

## UnifiedOutputRegistry.register_writer {doc}

        Register a table writer function.

        Parameters
        ----------
        data_format : str
            The data format identifier. This is the string that will be used to
            specify the data type when writing.
        data_class : class
            The class of the object that can be written.
        function : function
            The function to write out a data object.
        force : bool, optional
            Whether to override any existing function if already present.
            Default is ``False``.
        priority : int, optional
            The priority of the writer, used to compare possible formats when trying
            to determine the best writer to use. Higher priorities are preferred
            over lower priorities, with the default priority being 0 (negative
            numbers are allowed though).
        

## UnifiedOutputRegistry.unregister_writer {doc}

        Unregister a writer function.

        Parameters
        ----------
        data_format : str
            The data format identifier.
        data_class : class
            The class of the object that can be written.
        

## UnifiedOutputRegistry.get_writer {doc}
Get writer for ``data_format``.

        Parameters
        ----------
        data_format : str
            The data format identifier. This is the string that is used to
            specify the data type when reading/writing.
        data_class : class
            The class of the object that can be written.

        Returns
        -------
        writer : callable
            The registered writer function for this format and class.
        

## UnifiedOutputRegistry.write {doc}

        Write out data.

        Parameters
        ----------
        data : object
            The data to write.
        *args
            The arguments passed to this method depend on the format.
        format : str or None
        **kwargs
            The arguments passed to this method depend on the format.

        Returns
        -------
        object or None
            The output of the registered writer. Most often `None`.

            .. versionadded:: 4.3
        

## UnifiedOutputRegistry.write#assign:args {lead}
Expand a tilde-prefixed path if present in args[0]

## UnifiedOutputRegistry.write#if:format is None/if:len(args)/if:isinstance(args[0], PATH_TYPES)/if:isinstance(args[0], os.PathLike) {lead}
path might be a os.PathLike object

## UnifiedIORegistry {lead}
-----------------------------------------------------------------------------

## UnifiedIORegistry {doc}
Unified I/O Registry.

    .. versionadded:: 5.0
    

## UnifiedIORegistry.get_formats {doc}

        Get the list of registered I/O formats as a `~astropy.table.Table`.

        Parameters
        ----------
        data_class : class, optional
            Filter readers/writer to match data class (default = all classes).

        readwrite : str or None, optional
            Search only for readers (``"Read"``) or writers (``"Write"``).
            If None search for both.  Default is None.

            .. versionadded:: 1.3

        Returns
        -------
        format_table : :class:`~astropy.table.Table`
            Table of available I/O formats.
        
