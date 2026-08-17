---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## UnifiedReadWrite {lead}
-----------------------------------------------------------------------------

## UnifiedReadWrite {doc}
Base class for the worker object used in unified read() or write() methods.

    This lightweight object is created for each `read()` or `write()` call
    via ``read`` / ``write`` descriptors on the data object class.  The key
    driver is to allow complete format-specific documentation of available
    method options via a ``help()`` method, e.g. ``Table.read.help('fits')``.

    Subclasses must define a ``__call__`` method which is what actually gets
    called when the data object ``read()`` or ``write()`` method is called.

    For the canonical example see the `~astropy.table.Table` class
    implementation (in particular the ``connect.py`` module there).

    Parameters
    ----------
    instance : object
        Descriptor calling instance or None if no instance
    cls : type
        Descriptor calling class (either owner class or instance class)
    method_name : str
        Method name, e.g. 'read' or 'write'
    registry : ``_UnifiedIORegistryBase`` or None, optional
        The IO registry.
    

## UnifiedReadWrite._method_name {trail}
'read' or 'write'

## UnifiedReadWrite.registry {doc}
Unified I/O registry instance.

## UnifiedReadWrite.help {doc}
Output help documentation for the specified unified I/O ``format``.

        By default the help output is printed to the console via ``pydoc.pager``.
        Instead one can supplied a file handle object as ``out`` and the output
        will be written to that handle.

        Parameters
        ----------
        format : str
            Unified I/O format name, e.g. 'fits' or 'ascii.ecsv'
        out : None or path-like
            Output destination (default is stdout via a pager)
        

## UnifiedReadWrite.help#assign:get_func {lead}
Get reader or writer function associated with the registry

## UnifiedReadWrite.help#try/else/if:format/assign:header {lead}
Format-specific

## UnifiedReadWrite.help#try/else/if:format/else/assign:header {lead}
General docs

## UnifiedReadWrite.list_formats {doc}
Print a list of available formats to console (or ``out`` filehandle).

        out : None or file handle object
            Output destination (default is stdout via a pager)
        

## UnifiedReadWriteMethod {lead}
-----------------------------------------------------------------------------

## UnifiedReadWriteMethod {doc}
Descriptor class for creating read() and write() methods in unified I/O.

    The canonical example is in the ``Table`` class, where the ``connect.py``
    module creates subclasses of the ``UnifiedReadWrite`` class.  These have
    custom ``__call__`` methods that do the setup work related to calling the
    registry read() or write() functions.  With this, the ``Table`` class
    defines read and write methods as follows::

      read = UnifiedReadWriteMethod(TableRead)
      write = UnifiedReadWriteMethod(TableWrite)

    Parameters
    ----------
    func : `~astropy.io.registry.UnifiedReadWrite` subclass
        Class that defines read or write functionality

    

## UnifiedReadWriteMethod.__get__ {lead}
We subclass property to ensure that __set__ is defined and that,
therefore, we are a data descriptor, which cannot be overridden.
This also means we automatically inherit the __doc__ of fget (which will
be a UnifiedReadWrite subclass), and that this docstring gets recognized
and properly typeset by sphinx (which was previously an issue; see
gh-11554).
We override __get__ to pass both instance and class to UnifiedReadWrite.
