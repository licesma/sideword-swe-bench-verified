---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

A "grab bag" of relatively small general-purpose utilities that don't have
a clear module/package to live in.


## __doctest_skip__ {lead}
Because they are deprecated.

## _NOT_OVERWRITING_MSG_MATCH {lead}
A useful regex for tests.

## isiterable {doc}
Returns `True` if the given object is iterable.

## indent {doc}
Indent a block of text.  The indentation is applied to each line.

## _DummyFile {doc}
A noop writeable object.

## silence {doc}
A context manager that silences sys.stdout and sys.stderr.

## format_exception {doc}
Fill in information about the exception that occurred.

    Given an exception message string, uses new-style formatting arguments
    ``{filename}``, ``{lineno}``, ``{func}`` and/or ``{text}`` to fill in
    information about the exception that occurred.  For example:

        try:
            1/0
        except:
            raise ZeroDivisionError(
                format_except('A divide by zero occurred in {filename} at '
                              'line {lineno} of function {func}.'))

    Any additional positional or keyword arguments passed to this function are
    also used to format the message.

    .. note::
        This uses `sys.exc_info` to gather up the information needed to fill
        in the formatting arguments. Since `sys.exc_info` is not carried
        outside a handled exception, it's not wise to use this
        outside of an ``except`` clause - if it is, this will substitute
        '<unknown>' for the 4 formatting arguments.
    

## NumpyRNGContext {doc}

    A context manager (for use with the ``with`` statement) that will seed the
    numpy random number generator (RNG) to a specific value, and then restore
    the RNG state back to whatever it was before.

    This is primarily intended for use in the astropy testing suit, but it
    may be useful in ensuring reproducibility of Monte Carlo simulations in a
    science context.

    Parameters
    ----------
    seed : int
        The value to use to seed the numpy RNG

    Examples
    --------
    A typical use case might be::

        with NumpyRNGContext(<some seed value you pick>):
            from numpy import random

            randarr = random.randn(100)
            ... run your test using `randarr` ...

        #Any code using numpy.random at this indent level will act just as it
        #would have if it had been before the with statement - e.g. whatever
        #the default seed is.


    

## find_api_page {doc}

    Determines the URL of the API page for the specified object, and
    optionally open that page in a web browser.

    .. note::
        You must be connected to the internet for this to function even if
        ``openinbrowser`` is `False`, unless you provide a local version of
        the documentation to ``version`` (e.g., ``file:///path/to/docs``).

    Parameters
    ----------
    obj
        The object to open the docs for or its fully-qualified name
        (as a str).
    version : str
        The doc version - either a version number like '0.1', 'dev' for
        the development/latest docs, or a URL to point to a specific
        location that should be the *base* of the documentation. Defaults to
        latest if you are on aren't on a release, otherwise, the version you
        are on.
    openinbrowser : bool
        If `True`, the `webbrowser` package will be used to open the doc
        page in a new web browser window.
    timeout : number, optional
        The number of seconds to wait before timing-out the query to
        the astropy documentation.  If not given, the default python
        stdlib timeout will be used.

    Returns
    -------
    url : str
        The loaded URL

    Raises
    ------
    ValueError
        If the documentation can't be found

    

## find_api_page#assign:url {lead}
Custom request headers; see
https://github.com/astropy/astropy/issues/8990

## find_api_page#with:get_readable_fileobj( url, encoding="binary", remote_timeout=timeout, http_headers=headers )/assign:idx {lead}
need to first read/remove the first four lines, which have info before
the compressed section with the actual object inventory

## find_api_page#with:get_readable_fileobj( url, encoding="binary", remote_timeout=timeout, http_headers=headers )/assign:ivers, proj, vers, compr {lead}
intersphinx version line, project name, and project version

## signal_number_to_name {doc}

    Given an OS signal number, returns a signal name.  If the signal
    number is unknown, returns ``'UNKNOWN'``.
    

## signal_number_to_name#param:signum {post}
Since these numbers and names are platform specific, we use the
builtin signal module and build a reverse mapping.

## _has_hidden_attribute~1 {doc}

        Returns True if the given filepath has the hidden attribute on
        MS-Windows.  Based on a post here:
        https://stackoverflow.com/questions/284115/cross-platform-hidden-file-detection.
        

## is_path_hidden {doc}

    Determines if a given file or directory is hidden.

    Parameters
    ----------
    filepath : str
        The path to a file or directory

    Returns
    -------
    hidden : bool
        Returns `True` if the file is hidden
    

## walk_skip_hidden {doc}

    A wrapper for `os.walk` that skips hidden files and directories.

    This function does not have the parameter ``topdown`` from
    `os.walk`: the directories must always be recursed top-down when
    using this function.

    See Also
    --------
    os.walk : For a description of the parameters
    

## walk_skip_hidden#for:root, dirs, files in os.walk( top, topdown=True, onerror=onerror, followlinks=followlinks )/assign:dirs[:] {lead}
These lists must be updated in-place so os.walk will skip
hidden directories

## strip_accents {doc}

    Remove accents from a Unicode string.

    This helps with matching "ångström" to "angstrom", for example.
    

## did_you_mean {doc}

    When a string isn't found in a set of candidates, we can be nice
    to provide a list of alternatives in the exception.  This
    convenience function helps to format that part of the exception.

    Parameters
    ----------
    s : str

    candidates : sequence of str or dict of str keys

    n : int
        The maximum number of results to include.  See
        `difflib.get_close_matches`.

    cutoff : float
        In the range [0, 1]. Possibilities that don't score at least
        that similar to word are ignored.  See
        `difflib.get_close_matches`.

    fix : callable
        A callable to modify the results after matching.  It should
        take a single string and return a sequence of strings
        containing the fixed matches.

    Returns
    -------
    message : str
        Returns the string "Did you mean X, Y, or Z?", or the empty
        string if no alternatives were found.
    

## did_you_mean#assign:candidates_lower {lead}
Create a mapping from the lower case name to all capitalization
variants of that name.

## did_you_mean#if:s_lower.endswith("s") and s_lower[:-1] in candidates_lower {lead}
The heuristic here is to first try "singularizing" the word.  If
that doesn't match anything use difflib to find close matches in
original, lower and upper case.

## OrderedDescriptor {doc}

    Base class for descriptors whose order in the class body should be
    preserved.  Intended for use in concert with the
    `OrderedDescriptorContainer` metaclass.

    Subclasses of `OrderedDescriptor` must define a value for a class attribute
    called ``_class_attribute_``.  This is the name of a class attribute on the
    *container* class for these descriptors, which will be set to an
    `~collections.OrderedDict` at class creation time.  This
    `~collections.OrderedDict` will contain a mapping of all class attributes
    that were assigned instances of the `OrderedDescriptor` subclass, to the
    instances themselves.  See the documentation for
    `OrderedDescriptorContainer` for a concrete example.

    Optionally, subclasses of `OrderedDescriptor` may define a value for a
    class attribute called ``_name_attribute_``.  This should be the name of
    an attribute on instances of the subclass.  When specified, during
    creation of a class containing these descriptors, the name attribute on
    each instance will be set to the name of the class attribute it was
    assigned to on the class.

    .. note::

        Although this class is intended for use with *descriptors* (i.e.
        classes that define any of the ``__get__``, ``__set__``, or
        ``__delete__`` magic methods), this base class is not itself a
        descriptor, and technically this could be used for classes that are
        not descriptors too.  However, use with descriptors is the original
        intended purpose.
    

## OrderedDescriptor._nextid {lead}
This id increments for each OrderedDescriptor instance created, so they
are always ordered in the order they were created.  Class bodies are
guaranteed to be executed from top to bottom.  Not sure if this is
thread-safe though.

## OrderedDescriptor._class_attribute_ {doc}

        Subclasses should define this attribute to the name of an attribute on
        classes containing this subclass.  That attribute will contain the mapping
        of all instances of that `OrderedDescriptor` subclass defined in the class
        body.  If the same descriptor needs to be used with different classes,
        each with different names of this attribute, multiple subclasses will be
        needed.
        

## OrderedDescriptor.__order {lead}
The _nextid attribute is shared across all subclasses so that
different subclasses of OrderedDescriptors can be sorted correctly
between themselves

## OrderedDescriptor.__lt__ {doc}

        Defined for convenient sorting of `OrderedDescriptor` instances, which
        are defined to sort in their creation order.
        

## OrderedDescriptorContainer.__init__#for:mro_cls in cls.__mro__/for:name, obj in mro_cls.__dict__.items()/if:name in seen/continue {lead}
Checks if we've already seen an attribute of the given
name (if so it will override anything of the same name in
any base class)

## OrderedDescriptorContainer.__init__#for:mro_cls in cls.__mro__/for:name, obj in mro_cls.__dict__.items()/if:not isinstance(obj, OrderedDescriptor) or ( inherit_descriptors and not isinstance(obj, inherit_descriptors) )/continue {lead}
The second condition applies when checking any
subclasses, to see if we can inherit any descriptors of
the given type from subclasses (by default inheritance is
disabled unless the class has _inherit_descriptors_
defined)

## OrderedDescriptorContainer.__init__#for:mro_cls in cls.__mro__/for:name, obj in mro_cls.__dict__.items()/if:obj.__class__ not in descr_bases {lead}
Don't just use the descriptor's class directly; instead go
through its MRO and find the class on which _class_attribute_
is defined directly.  This way subclasses of some
OrderedDescriptor *may* override _class_attribute_ and have
its own _class_attribute_, but by default all subclasses of
some OrderedDescriptor are still grouped together
TODO: It might be worth clarifying this in the docs

## OrderedDescriptorContainer.__init__#for:mro_cls in cls.__mro__/for:name, obj in mro_cls.__dict__.items()/if:obj.__class__ not in descr_bases/else/assign:obj_cls_base {lead}
Make sure to put obj first for sorting purposes

## OrderedDescriptorContainer.__init__#for:mro_cls in cls.__mro__/if:not getattr(mro_cls, "_inherit_descriptors_", False)/break {lead}
If _inherit_descriptors_ is undefined then we don't inherit
any OrderedDescriptors from any of the base classes, and
there's no reason to continue through the MRO

## _set_locale {doc}

    Context manager to temporarily set the locale to ``name``.

    An example is setting locale to "C" so that the C strtod()
    function will use "." as the decimal point to enable consistent
    numerical string parsing.

    Note that one cannot nest multiple _set_locale() context manager
    statements as this causes a threading lock.

    This code taken from https://stackoverflow.com/questions/18593661/how-do-i-strftime-a-date-object-in-a-different-locale.

    Parameters
    ----------
    name : str
        Locale name, e.g. "C" or "fr_FR".
    

## _set_locale#with:LOCALE_LOCK/if:saved == name/yield {lead}
Don't do anything if locale is already the requested locale

## dtype_bytes_or_chars {doc}

    Parse the number out of a dtype.str value like '<U5' or '<f8'.

    See #5819 for discussion on the need for this function for getting
    the number of characters corresponding to a string dtype.

    Parameters
    ----------
    dtype : numpy dtype object
        Input dtype

    Returns
    -------
    bytes_or_chars : int or None
        Bits (for numeric types) or characters (for string types)
    

## _hungry_for {doc}

    Open browser loaded with ``option`` options near you.

    *Disclaimers: Payments not included. Astropy is not
    responsible for any liability from using this function.*

    .. note:: Accuracy depends on your browser settings.

    

## pizza {doc}
``/pizza``.

## coffee {doc}
``/coffee``.
