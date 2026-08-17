---
style: numpy
---

## <module>#import:abc {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

A "grab bag" of relatively small general-purpose utilities that don't have
a clear module/package to live in.


## isiterable {doc}
Returns `True` if the given object is iterable.

## indent {doc}
Indent a block of text.  The indentation is applied to each line.

## _DummyFile {doc}
A noop writeable object.

## silence {doc}
A context manager that silences sys.stdout and sys.stderr.

## format_exception {doc}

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
        '<unkown>' for the 4 formatting arguments.
    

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

    

## find_api_page#try/assign:idx {lead}
need to first read/remove the first four lines, which have info before
the compressed section with the actual object inventory

## find_api_page#try/assign:ivers, proj, vers, compr {lead}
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
        http://stackoverflow.com/questions/284115/cross-platform-hidden-file-detection
        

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

    See also
    --------
    os.walk : For a description of the parameters
    

## walk_skip_hidden#for:root, dirs, files in os.walk( top, topdown=True, onerror=onerror, followlinks=followlinks)/assign:dirs[:] {lead}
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

## did_you_mean#if:s_lower.endswith('s') and s_lower[:-1] in candidates_lower {lead}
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

## OrderedDescriptorContainer.__init__#for:mro_cls in cls.__mro__/for:name, obj in mro_cls.__dict__.items()/if:not isinstance(obj, OrderedDescriptor) or (inherit_descriptors and not isinstance(obj, inherit_descriptors))/continue {lead}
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

## OrderedDescriptorContainer.__init__#for:mro_cls in cls.__mro__/if:not getattr(mro_cls, '_inherit_descriptors_', False)/break {lead}
If _inherit_descriptors_ is undefined then we don't inherit
any OrderedDescriptors from any of the base classes, and
there's no reason to continue through the MRO

## set_locale {doc}

    Context manager to temporarily set the locale to ``name``.

    An example is setting locale to "C" so that the C strtod()
    function will use "." as the decimal point to enable consistent
    numerical string parsing.

    Note that one cannot nest multiple set_locale() context manager
    statements as this causes a threading lock.

    This code taken from https://stackoverflow.com/questions/18593661/how-do-i-strftime-a-date-object-in-a-different-locale.

    Parameters
    ==========
    name : str
        Locale name, e.g. "C" or "fr_FR".
    

## set_locale#with:LOCALE_LOCK/if:saved == name/yield {lead}
Don't do anything if locale is already the requested locale

## ShapedLikeNDArray {doc}
Mixin class to provide shape-changing methods.

    The class proper is assumed to have some underlying data, which are arrays
    or array-like structures. It must define a ``shape`` property, which gives
    the shape of those data, as well as an ``_apply`` method that creates a new
    instance in which a `~numpy.ndarray` method has been applied to those.

    Furthermore, for consistency with `~numpy.ndarray`, it is recommended to
    define a setter for the ``shape`` property, which, like the
    `~numpy.ndarray.shape` property allows in-place reshaping the internal data
    (and, unlike the ``reshape`` method raises an exception if this is not
    possible).

    This class also defines default implementations for ``ndim`` and ``size``
    properties, calculating those from the ``shape``.  These can be overridden
    by subclasses if there are faster ways to obtain those numbers.

    

## ShapedLikeNDArray.shape#decorator:property {lead}
Note to developers: if new methods are added here, be sure to check that
they work properly with the classes that use this, such as Time and
BaseRepresentation, i.e., look at their ``_apply`` methods and add
relevant tests.  This is particularly important for methods that imply
copies rather than views of data (see the special-case treatment of
'flatten' in Time).

## ShapedLikeNDArray.shape {doc}
The shape of the instance and underlying arrays.

## ShapedLikeNDArray._apply {doc}
Create a new instance, with ``method`` applied to underlying data.

        The method is any of the shape-changing methods for `~numpy.ndarray`
        (``reshape``, ``swapaxes``, etc.), as well as those picking particular
        elements (``__getitem__``, ``take``, etc.). It will be applied to the
        underlying arrays (e.g., ``jd1`` and ``jd2`` in `~astropy.time.Time`),
        with the results used to create a new instance.

        Parameters
        ----------
        method : str
            Method to be applied to the instance's internal data arrays.
        args : tuple
            Any positional arguments for ``method``.
        kwargs : dict
            Any keyword arguments for ``method``.

        

## ShapedLikeNDArray.ndim {doc}
The number of dimensions of the instance and underlying arrays.

## ShapedLikeNDArray.size {doc}
The size of the object, as calculated from its shape.

## ShapedLikeNDArray.__bool__ {doc}
Any instance should evaluate to True, except when it is empty.

## ShapedLikeNDArray.__iter__.self_iter {lead}
We cannot just write a generator here, since then the above error
would only be raised once we try to use the iterator, rather than
upon its definition using iter(self).

## ShapedLikeNDArray.copy {doc}
Return an instance containing copies of the internal data.

        Parameters are as for :meth:`~numpy.ndarray.copy`.
        

## ShapedLikeNDArray.reshape {doc}
Returns an instance containing the same data with a new shape.

        Parameters are as for :meth:`~numpy.ndarray.reshape`.  Note that it is
        not always possible to change the shape of an array without copying the
        data (see :func:`~numpy.reshape` documentation). If you want an error
        to be raise if the data is copied, you should assign the new shape to
        the shape attribute (note: this may not be implemented for all classes
        using ``ShapedLikeNDArray``).
        

## ShapedLikeNDArray.ravel {doc}
Return an instance with the array collapsed into one dimension.

        Parameters are as for :meth:`~numpy.ndarray.ravel`. Note that it is
        not always possible to unravel an array without copying the data.
        If you want an error to be raise if the data is copied, you should
        should assign shape ``(-1,)`` to the shape attribute.
        

## ShapedLikeNDArray.flatten {doc}
Return a copy with the array collapsed into one dimension.

        Parameters are as for :meth:`~numpy.ndarray.flatten`.
        

## ShapedLikeNDArray.transpose {doc}
Return an instance with the data transposed.

        Parameters are as for :meth:`~numpy.ndarray.transpose`.  All internal
        data are views of the data of the original.
        

## ShapedLikeNDArray.T {doc}
Return an instance with the data transposed.

        Parameters are as for :attr:`~numpy.ndarray.T`.  All internal
        data are views of the data of the original.
        

## ShapedLikeNDArray.swapaxes {doc}
Return an instance with the given axes interchanged.

        Parameters are as for :meth:`~numpy.ndarray.swapaxes`:
        ``axis1, axis2``.  All internal data are views of the data of the
        original.
        

## ShapedLikeNDArray.diagonal {doc}
Return an instance with the specified diagonals.

        Parameters are as for :meth:`~numpy.ndarray.diagonal`.  All internal
        data are views of the data of the original.
        

## ShapedLikeNDArray.squeeze {doc}
Return an instance with single-dimensional shape entries removed

        Parameters are as for :meth:`~numpy.ndarray.squeeze`.  All internal
        data are views of the data of the original.
        

## ShapedLikeNDArray.take {doc}
Return a new instance formed from the elements at the given indices.

        Parameters are as for :meth:`~numpy.ndarray.take`, except that,
        obviously, no output array can be given.
        

## check_broadcast {doc}

    Determines whether two or more Numpy arrays can be broadcast with each
    other based on their shape tuple alone.

    Parameters
    ----------
    *shapes : tuple
        All shapes to include in the comparison.  If only one shape is given it
        is passed through unmodified.  If no shapes are given returns an empty
        `tuple`.

    Returns
    -------
    broadcast : `tuple`
        If all shapes are mutually broadcastable, returns a tuple of the full
        broadcast shape.
    

## check_broadcast#for:dims in zip_longest(*reversed_shapes, fillvalue=1)/for:idx, dim in enumerate(dims)/if:max_dim == 1/assign:max_dim {lead}
The first dimension of size greater than 1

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
    
