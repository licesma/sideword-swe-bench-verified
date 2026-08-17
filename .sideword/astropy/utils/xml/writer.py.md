---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

Contains a class that makes it simple to stream out well-formed and
nicely-indented XML.


## <module>#import:contextlib {lead}
STDLIB

## xml_escape_cdata {doc}

        Escapes &, < and > in an XML CDATA string.
        

## xml_escape {doc}

        Escapes &, ', ", < and > in an XML attribute value.
        

## XMLWriter {doc}

    A class to write well-formed and nicely indented XML.

    Use like this::

        w = XMLWriter(fh)
        with w.tag('html'):
            with w.tag('body'):
                w.data('This is the content')

    Which produces::

        <html>
         <body>
          This is the content
         </body>
        </html>
    

## XMLWriter.__init__ {doc}

        Parameters
        ----------
        file : writable file-like
        

## XMLWriter._open {trail}
true if start tag is open

## XMLWriter._flush {doc}

        Flush internal buffers.
        

## XMLWriter.start {doc}

        Opens a new element.  Attributes can be given as keyword
        arguments, or as a string/string dictionary.  The method
        returns an opaque identifier that can be passed to the
        :meth:`close` method, to close all open elements up to and
        including this one.

        Parameters
        ----------
        tag : str
            The element name

        attrib : dict of str -> str
            Attribute dictionary.  Alternatively, attributes can
            be given as keyword arguments.

        Returns
        -------
        id : int
            Returns an element identifier.
        

## XMLWriter.start#assign:self._data {lead}
This is just busy work -- we know our tag names are clean
tag = xml_escape_cdata(tag)

## XMLWriter.start#if:attrib or extra/for:k, v in attrib/if:v is not None/assign:v {lead}
This is just busy work -- we know our keys are clean
k = xml_escape_cdata(k)

## XMLWriter.xml_cleaning_method {doc}
Context manager to control how XML data tags are cleaned (escaped) to
        remove potentially unsafe characters or constructs.

        The default (``method='escape_xml'``) applies brute-force escaping of
        certain key XML characters like ``<``, ``>``, and ``&`` to ensure that
        the output is not valid XML.

        In order to explicitly allow certain XML tags (e.g. link reference or
        emphasis tags), use ``method='bleach_clean'``.  This sanitizes the data
        string using the ``clean`` function of the
        `bleach <https://bleach.readthedocs.io/en/latest/clean.html>`_ package.
        Any additional keyword arguments will be passed directly to the
        ``clean`` function.

        Finally, use ``method='none'`` to disable any sanitization. This should
        be used sparingly.

        Example::

          w = writer.XMLWriter(ListWriter(lines))
          with w.xml_cleaning_method('bleach_clean'):
              w.start('td')
              w.data('<a href="https://google.com">google.com</a>')
              w.end()

        Parameters
        ----------
        method : str
            Cleaning method.  Allowed values are "escape_xml",
            "bleach_clean", and "none".

        **clean_kwargs : keyword args
            Additional keyword args that are passed to the
            bleach.clean() function.
        

## XMLWriter.xml_cleaning_method#if:method == 'bleach_clean'/try {lead}
NOTE: bleach is imported locally to avoid importing it when
it is not nocessary

## XMLWriter.comment {doc}

        Adds a comment to the output stream.

        Parameters
        ----------
        comment : str
            Comment text, as a Unicode string.
        

## XMLWriter.data {doc}

        Adds character data to the output stream.

        Parameters
        ----------
        text : str
            Character data, as a Unicode string.
        

## XMLWriter.end {doc}

        Closes the current element (opened by the most recent call to
        `start`).

        Parameters
        ----------
        tag : str
            Element name.  If given, the tag must match the start tag.
            If omitted, the current element is closed.
        

## XMLWriter.close {doc}

        Closes open elements, up to (and including) the element identified
        by the given identifier.

        Parameters
        ----------
        id : int
            Element identifier, as returned by the `start` method.
        

## XMLWriter.element {doc}

        Adds an entire element.  This is the same as calling `start`,
        `data`, and `end` in sequence. The ``text`` argument
        can be omitted.
        

## XMLWriter.flush#pass {trail}
replaced by the constructor

## XMLWriter.get_indentation {doc}

        Returns the number of indentation levels the file is currently
        in.
        

## XMLWriter.get_indentation_spaces {doc}

        Returns a string of spaces that matches the current
        indentation level.
        

## XMLWriter.object_attrs {doc}

        Converts an object with a bunch of attributes on an object
        into a dictionary for use by the `XMLWriter`.

        Parameters
        ----------
        obj : object
            Any Python object

        attrs : sequence of str
            Attribute names to pull from the object

        Returns
        -------
        attrs : dict
            Maps attribute names to the values retrieved from
            ``obj.attr``.  If any of the attributes is `None`, it will
            not appear in the output dictionary.
        
