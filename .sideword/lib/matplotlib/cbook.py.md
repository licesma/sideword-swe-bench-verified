---
style: numpy
---

## <module> {doc}

A collection of utility functions and classes.  Originally, many
(but not all) were from the Python Cookbook -- hence the name cbook.


## _get_running_interactive_framework {doc}

    Return the interactive framework whose event loop is currently running, if
    any, or "headless" if no event loop can be started, or None.

    Returns
    -------
    Optional[str]
        One of the following values: "qt", "gtk3", "gtk4", "wx", "tk",
        "macosx", "headless", ``None``.
    

## _get_running_interactive_framework#assign:QtWidgets {lead}
Use ``sys.modules.get(name)`` rather than ``name in sys.modules`` as
entries can also have been explicitly set to None.

## _StrongRef {doc}

    Wrapper similar to a weakref, but keeping a strong reference to the object.
    

## _weak_or_strong_ref {doc}

    Return a `WeakMethod` wrapping *func* if possible, else a `_StrongRef`.
    

## CallbackRegistry.__init__ {lead}
We maintain two mappings:
  callbacks: signal -> {cid -> weakref-to-callback}
  _func_cid_map: signal -> {weakref-to-callback -> cid}

## CallbackRegistry._signals {trail}
Copy it.

## CallbackRegistry._pickled_cids {lead}
A hidden variable that marks cids that need to be pickled.

## CallbackRegistry.__getstate__#return/key:callbacks {lead}
In general, callbacks may not be pickled, so we just drop them,
unless directed otherwise by self._pickled_cids.

## CallbackRegistry.__getstate__#return/key:_func_cid_map {lead}
It is simpler to reconstruct this from callbacks in __setstate__.

## CallbackRegistry.connect {doc}
Register *func* to be called when signal *signal* is generated.

## CallbackRegistry._connect_picklable {doc}

        Like `.connect`, but the callback is kept when pickling/unpickling.

        Currently internal-use only.
        

## CallbackRegistry._remove_proxy {lead}
Keep a reference to sys.is_finalizing, as sys may have been cleared out
at that point.

## CallbackRegistry._remove_proxy#if:_is_finalizing()/return {lead}
Weakrefs can't be properly torn down at that point anymore.

## CallbackRegistry._remove_proxy#for:signal, proxy_to_cid in list(self._func_cid_map.items())/else/return {lead}
Not found

## CallbackRegistry._remove_proxy#if:len(self.callbacks[signal]) == 0 {lead}
Clean up empty dicts

## CallbackRegistry.disconnect {doc}

        Disconnect the callback registered with callback id *cid*.

        No error is raised if such a callback does not exist.
        

## CallbackRegistry.disconnect#for:signal, cid_to_proxy in list(self.callbacks.items()) {lead}
Clean up callbacks

## CallbackRegistry.disconnect#for:signal, cid_to_proxy in list(self.callbacks.items())/else/return {lead}
Not found

## CallbackRegistry.disconnect#if:len(self.callbacks[signal]) == 0 {lead}
Clean up empty dicts

## CallbackRegistry.process {doc}

        Process signal *s*.

        All of the functions registered to receive callbacks on *s* will be
        called with ``*args`` and ``**kwargs``.
        

## CallbackRegistry.process#for:cid, ref in list(self.callbacks.get(s, {}).items())/if:func is not None/try/except:Exception {lead}
this does not capture KeyboardInterrupt, SystemExit,
and GeneratorExit

## CallbackRegistry.blocked {doc}

        Block callback signals from being processed.

        A context manager to temporarily block/disable callback signals
        from being processed by the registered listeners.

        Parameters
        ----------
        signal : str, optional
            The callback signal to block. The default is to block all signals.
        

## CallbackRegistry.blocked#try/if:signal is None/assign:self.callbacks {lead}
Empty out the callbacks

## CallbackRegistry.blocked#try/if:signal is None/else/assign:self.callbacks {lead}
Only remove the specific signal

## silent_list {doc}

    A list with a short ``repr()``.

    This is meant to be used for a homogeneous list of artists, so that they
    don't cause long, meaningless output.

    Instead of ::

        [<matplotlib.lines.Line2D object at 0x7f5749fed3c8>,
         <matplotlib.lines.Line2D object at 0x7f5749fed4e0>,
         <matplotlib.lines.Line2D object at 0x7f5758016550>]

    one will get ::

        <a list of 3 Line2D objects>

    If ``self.type`` is None, the type name is obtained from the first item in
    the list (if any).
    

## strip_math {doc}

    Remove latex formatting from mathtext.

    Only handles fully math and fully non-math strings.
    

## strip_math#if:len(s) >= 2 and s[0] == s[-1] == "$"/for:tex, plain in [ (r"\times", "x"), (r"\mathdefault", ""), (r"\rm", ""), (r"\cal", ""), (r"\tt", ""), (r"\it", ""), ("\\", ""), ("{", ""), ("}", ""), ] {lead}
Specifically for Formatter support.

## _strip_comment {doc}
Strip everything from the first unquoted #.

## _strip_comment#while:True/if:quote_pos < 0/else/assign:pos {trail}
behind closing quote

## is_writable_file_like {doc}
Return whether *obj* looks like a file object with a *write* method.

## file_requires_unicode {doc}

    Return whether the given writable file-like object requires Unicode to be
    written to it.
    

## to_filehandle {doc}

    Convert a path to an open file handle or pass-through a file-like object.

    Consider using `open_file_cm` instead, as it allows one to properly close
    newly created file objects more easily.

    Parameters
    ----------
    fname : str or path-like or file-like
        If `str` or `os.PathLike`, the file is opened using the flags specified
        by *flag* and *encoding*.  If a file-like object, it is passed through.
    flag : str, default: 'r'
        Passed as the *mode* argument to `open` when *fname* is `str` or
        `os.PathLike`; ignored if *fname* is file-like.
    return_opened : bool, default: False
        If True, return both the file object and a boolean indicating whether
        this was a new file (that the caller needs to close).  If False, return
        only the new file.
    encoding : str or None, default: None
        Passed as the *mode* argument to `open` when *fname* is `str` or
        `os.PathLike`; ignored if *fname* is file-like.

    Returns
    -------
    fh : file-like
    opened : bool
        *opened* is only returned if *return_opened* is True.
    

## to_filehandle#if:isinstance(fname, str)/if:fname.endswith('.gz')/elif:fname.endswith('.bz2')/import:bz2 {lead}
python may not be compiled with bz2 support,
bury import until we need it

## open_file_cm {doc}
Pass through file objects and context-manage path-likes.

## is_scalar_or_string {doc}
Return whether the given object is a scalar or string like.

## get_sample_data {doc}

    Return a sample data file.  *fname* is a path relative to the
    :file:`mpl-data/sample_data` directory.  If *asfileobj* is `True`
    return a file object, otherwise just a file path.

    Sample data files are stored in the 'mpl-data/sample_data' directory within
    the Matplotlib package.

    If the filename ends in .gz, the file is implicitly ungzipped.  If the
    filename ends with .npy or .npz, *asfileobj* is True, and *np_load* is
    True, the file is loaded with `numpy.load`.  *np_load* currently defaults
    to False but will default to True in a future release.
    

## _get_data_path {doc}

    Return the `pathlib.Path` to a resource file provided by Matplotlib.

    ``*args`` specify a path relative to the base data path.
    

## Stack {doc}

    Stack of elements with a movable cursor.

    Mimics home/back/forward in a web browser.
    

## Stack.__call__ {doc}
Return the current element, or None.

## Stack.forward {doc}
Move the position forward and return the current element.

## Stack.back {doc}
Move the position back and return the current element.

## Stack.push {doc}

        Push *o* to the stack at current position.  Discard all later elements.

        *o* is returned.
        

## Stack.home {doc}

        Push the first element onto the top of the stack.

        The first element is returned.
        

## Stack.empty {doc}
Return whether the stack is empty.

## Stack.clear {doc}
Empty the stack.

## Stack.bubble {doc}

        Raise all references of *o* to the top of the stack, and return it.

        Raises
        ------
        ValueError
            If *o* is not in the stack.
        

## Stack.remove {doc}

        Remove *o* from the stack.

        Raises
        ------
        ValueError
            If *o* is not in the stack.
        

## safe_masked_invalid#if:not x.dtype.isnative/assign:x {lead}
If we have already made a copy, do the byteswap in place, else make a
copy with the byte order swapped.

## safe_masked_invalid#if:not x.dtype.isnative/assign:x/arg:inplace {trail}
Swap to native order.

## print_cycles {doc}

    Print loops of cyclic references in the given *objects*.

    It is often useful to pass in ``gc.garbage`` to find the cycles that are
    preventing some objects from being garbage collected.

    Parameters
    ----------
    objects
        A list of objects to find cycles in.
    outstream
        The stream for output.
    show_progress : bool
        If True, print the number of objects reached as they are found.
    

## print_cycles.print_path#for:i, step in enumerate(path)/assign:next {lead}
next "wraps around"

## print_cycles.recurse#for:referent in referents/if:referent is start {lead}
If we've found our way back to the start, this is
a cycle, so print it out

## print_cycles.recurse#for:referent in referents/if:referent is start/elif:referent is objects or isinstance(referent, types.FrameType) {lead}
Don't go back through the original list of objects, or
through temporary references to the object, since those
are just an artifact of the cycle detector itself.

## print_cycles.recurse#for:referent in referents/if:referent is start/elif:id(referent) not in all {lead}
We haven't seen this object before, so recurse

## Grouper.clean {doc}
Clean dead weak references from the dictionary.

## Grouper.join {doc}

        Join given arguments into the same set.  Accepts one or more arguments.
        

## Grouper.joined {doc}
Return whether *a* and *b* are members of the same set.

## Grouper.__iter__ {doc}

        Iterate over each of the disjoint sets as a list.

        The iterator is invalid if interleaved with calls to join().
        

## Grouper.get_siblings {doc}
Return all of the items joined with *a*, including itself.

## GrouperView {doc}
Immutable view over a `.Grouper`.

## simple_linear_interpolation {doc}

    Resample an array with ``steps - 1`` points between original point pairs.

    Along each column of *a*, ``(steps - 1)`` points are introduced between
    each original values; the values are linearly interpolated.

    Parameters
    ----------
    a : array, shape (n, ...)
    steps : int

    Returns
    -------
    array
        shape ``((n - 1) * steps + 1, ...)``
    

## delete_masked_points {doc}

    Find all masked and/or non-finite points in a set of arguments,
    and return the arguments with only the unmasked points remaining.

    Arguments can be in any of 5 categories:

    1) 1-D masked arrays
    2) 1-D ndarrays
    3) ndarrays with more than one dimension
    4) other non-string iterables
    5) anything else

    The first argument must be in one of the first four categories;
    any argument with a length differing from that of the first
    argument (and hence anything in category 5) then will be
    passed through unchanged.

    Masks are obtained from all arguments of the correct length
    in categories 1, 2, and 4; a point is bad if masked in a masked
    array or if it is a nan or inf.  No attempt is made to
    extract a mask from categories 2, 3, and 4 if `numpy.isfinite`
    does not yield a Boolean array.

    All input arguments that are not passed unchanged are returned
    as ndarrays after removing the points or rows corresponding to
    masks in any of the arguments.

    A vastly simpler version of this function was originally
    written as a helper for Axes.scatter().

    

## delete_masked_points#assign:masks {trail}
List of masks that are True where good.

## delete_masked_points#for:i, x in enumerate(margs)~1/if:seqlist[i]/if:x.ndim > 1/continue {trail}
Don't try to get nan locations unless 1-D.

## delete_masked_points#for:i, x in enumerate(margs)~1/if:seqlist[i]/if:isinstance(x, np.ma.MaskedArray)/call:masks.append/arg:~np.ma.getmaskarray(x) {trail}
invert the mask

## delete_masked_points#for:i, x in enumerate(margs)~1/if:seqlist[i]/try/except:Exception {trail}
Fixme: put in tuple of possible exceptions?

## _combine_masks {doc}

    Find all masked and/or non-finite points in a set of arguments,
    and return the arguments as masked arrays with a common mask.

    Arguments can be in any of 5 categories:

    1) 1-D masked arrays
    2) 1-D ndarrays
    3) ndarrays with more than one dimension
    4) other non-string iterables
    5) anything else

    The first argument must be in one of the first four categories;
    any argument with a length differing from that of the first
    argument (and hence anything in category 5) then will be
    passed through unchanged.

    Masks are obtained from all arguments of the correct length
    in categories 1, 2, and 4; a point is bad if masked in a masked
    array or if it is a nan or inf.  No attempt is made to
    extract a mask from categories 2 and 4 if `numpy.isfinite`
    does not yield a Boolean array.  Category 3 is included to
    support RGB or RGBA ndarrays, which are assumed to have only
    valid values and which are passed through unchanged.

    All input arguments that are not passed unchanged are returned
    as masked arrays if any masked points are found, otherwise as
    ndarrays.

    

## _combine_masks#assign:margs {trail}
Output args; some may be modified.

## _combine_masks#assign:seqlist {trail}
Flags: True if output will be masked.

## _combine_masks#assign:masks {trail}
List of masks.

## _combine_masks#for:i, x in enumerate(args)/if:is_scalar_or_string(x) or len(x) != nrecs/call:margs.append/arg:x {trail}
Leave it unmodified.

## _combine_masks#for:i, x in enumerate(args)/if:is_scalar_or_string(x) or len(x) != nrecs/else/try/except:(np.VisibleDeprecationWarning, ValueError)/assign:x {lead}
NumPy 1.19 raises a warning about ragged arrays, but we want
to accept basically anything here.

## _combine_masks#for:i, x in enumerate(args)/if:is_scalar_or_string(x) or len(x) != nrecs/else/call:margs.append/arg:x {trail}
Possibly modified.

## boxplot_stats {doc}

    Return a list of dictionaries of statistics used to draw a series of box
    and whisker plots using `~.Axes.bxp`.

    Parameters
    ----------
    X : array-like
        Data that will be represented in the boxplots. Should have 2 or
        fewer dimensions.

    whis : float or (float, float), default: 1.5
        The position of the whiskers.

        If a float, the lower whisker is at the lowest datum above
        ``Q1 - whis*(Q3-Q1)``, and the upper whisker at the highest datum below
        ``Q3 + whis*(Q3-Q1)``, where Q1 and Q3 are the first and third
        quartiles.  The default value of ``whis = 1.5`` corresponds to Tukey's
        original definition of boxplots.

        If a pair of floats, they indicate the percentiles at which to draw the
        whiskers (e.g., (5, 95)).  In particular, setting this to (0, 100)
        results in whiskers covering the whole range of the data.

        In the edge case where ``Q1 == Q3``, *whis* is automatically set to
        (0, 100) (cover the whole range of the data) if *autorange* is True.

        Beyond the whiskers, data are considered outliers and are plotted as
        individual points.

    bootstrap : int, optional
        Number of times the confidence intervals around the median
        should be bootstrapped (percentile method).

    labels : array-like, optional
        Labels for each dataset. Length must be compatible with
        dimensions of *X*.

    autorange : bool, optional (False)
        When `True` and the data are distributed such that the 25th and 75th
        percentiles are equal, ``whis`` is set to (0, 100) such that the
        whisker ends are at the minimum and maximum of the data.

    Returns
    -------
    list of dict
        A list of dictionaries containing the results for each column
        of data. Keys of each dictionary are the following:

        ========   ===================================
        Key        Value Description
        ========   ===================================
        label      tick label for the boxplot
        mean       arithmetic mean value
        med        50th percentile
        q1         first quartile (25th percentile)
        q3         third quartile (75th percentile)
        iqr        interquartile range
        cilo       lower notch around the median
        cihi       upper notch around the median
        whislo     end of the lower whisker
        whishi     end of the upper whisker
        fliers     outliers
        ========   ===================================

    Notes
    -----
    Non-bootstrapping approach to confidence interval uses Gaussian-based
    asymptotic approximation:

    .. math::

        \mathrm{med} \pm 1.57 \times \frac{\mathrm{iqr}}{\sqrt{N}}

    General approach from:
    McGill, R., Tukey, J.W., and Larsen, W.A. (1978) "Variations of
    Boxplots", The American Statistician, 32:12-16.
    

## boxplot_stats._bootstrap_median#assign:M {lead}
determine 95% confidence intervals of the median

## boxplot_stats._compute_conf_interval#if:bootstrap is not None/assign:CI {lead}
Do a bootstrap estimate of notch locations.
get conf. intervals around median

## boxplot_stats#assign:bxpstats {lead}
output is a list of dicts

## boxplot_stats#assign:X {lead}
convert X to a list of lists

## boxplot_stats#for:ii, (x, label) in enumerate(zip(X, labels))/assign:stats {lead}
empty dict

## boxplot_stats#for:ii, (x, label) in enumerate(zip(X, labels))/assign:whis {lead}
restore whis to the input values in case it got changed in the loop

## boxplot_stats#for:ii, (x, label) in enumerate(zip(X, labels))/call:bxpstats.append {lead}
note tricksiness, append up here and then mutate below

## boxplot_stats#for:ii, (x, label) in enumerate(zip(X, labels))/if:len(x) == 0 {lead}
if empty, bail

## boxplot_stats#for:ii, (x, label) in enumerate(zip(X, labels))/assign:x {lead}
up-convert to an array, just to be safe

## boxplot_stats#for:ii, (x, label) in enumerate(zip(X, labels))/assign:stats['mean'] {lead}
arithmetic mean

## boxplot_stats#for:ii, (x, label) in enumerate(zip(X, labels))/assign:q1, med, q3 {lead}
medians and quartiles

## boxplot_stats#for:ii, (x, label) in enumerate(zip(X, labels))/assign:stats['iqr'] {lead}
interquartile range

## boxplot_stats#for:ii, (x, label) in enumerate(zip(X, labels))/assign:stats['cilo'], stats['cihi'] {lead}
conf. interval around median

## boxplot_stats#for:ii, (x, label) in enumerate(zip(X, labels))/if:np.iterable(whis) and not isinstance(whis, str) {lead}
lowest/highest non-outliers

## boxplot_stats#for:ii, (x, label) in enumerate(zip(X, labels))/assign:wiskhi {lead}
get high extreme

## boxplot_stats#for:ii, (x, label) in enumerate(zip(X, labels))/assign:wisklo {lead}
get low extreme

## boxplot_stats#for:ii, (x, label) in enumerate(zip(X, labels))/assign:stats['fliers'] {lead}
compute a single array of outliers

## boxplot_stats#for:ii, (x, label) in enumerate(zip(X, labels))/assign:stats['q1'], stats['med'], stats['q3'] {lead}
add in the remaining stats

## ls_mapper {lead}
: Maps short codes for line style to their full name used by backends.

## ls_mapper_r {lead}
: Maps full names for line styles used by backends to their short codes.

## contiguous_regions {doc}

    Return a list of (ind0, ind1) such that ``mask[ind0:ind1].all()`` is
    True and we cover all such regions.
    

## contiguous_regions#assign:idx,~1 {lead}
Find the indices of region changes, and correct offset

## contiguous_regions#assign:idx~3 {lead}
List operations are faster for moderately sized arrays

## contiguous_regions#if:mask[0] {lead}
Add first and/or last index if needed

## is_math_text {doc}

    Return whether the string *s* contains math expressions.

    This is done by checking whether *s* contains an even number of
    non-escaped dollar signs.
    

## _to_unmasked_float_array {doc}

    Convert a sequence to a float array; if input was a masked array, masked
    values are converted to nans.
    

## _check_1d {doc}
Convert scalars to 1D arrays; pass-through arrays as is.

## _check_1d#assign:x {lead}
Unpack in case of e.g. Pandas or xarray object

## _check_1d#if:not hasattr(x, 'shape') or not hasattr(x, 'ndim') or len(x.shape) < 1 {lead}
plot requires `shape` and `ndim`.  If passed an
object that doesn't provide them, then force to numpy array.
Note this will strip unit information.

## _reshape_2D {doc}

    Use Fortran ordering to convert ndarrays and lists of iterables to lists of
    1D arrays.

    Lists of iterables are converted by applying `numpy.asanyarray` to each of
    their elements.  1D ndarrays are returned in a singleton list containing
    them.  2D ndarrays are converted to the list of their *columns*.

    *name* is used to generate the error message for invalid inputs.
    

## _reshape_2D#assign:X {lead}
Unpack in case of e.g. Pandas or xarray object

## _reshape_2D#if:isinstance(X, np.ndarray) {lead}
Iterate over columns for ndarrays.

## _reshape_2D#if:isinstance(X, np.ndarray)/if:len(X) == 0/elif:X.ndim == 1 and np.ndim(X[0]) == 0/return {lead}
1D array of scalars: directly return it.

## _reshape_2D#if:isinstance(X, np.ndarray)/if:len(X) == 0/elif:X.ndim in [1, 2]/return {lead}
2D array, or 1D array of iterables: flatten them first.

## _reshape_2D#if:len(X) == 0 {lead}
Iterate over list of iterables.

## _reshape_2D#for:xi in X/if:not isinstance(xi, str) {lead}
check if this is iterable, except for strings which we
treat as singletons.

## _reshape_2D#if:is_1d/return {lead}
1D array of scalars: directly return it.

## _reshape_2D#if:is_1d/else/return {lead}
2D array, or 1D array of iterables: use flattened version.

## violin_stats {doc}

    Return a list of dictionaries of data which can be used to draw a series
    of violin plots.

    See the ``Returns`` section below to view the required keys of the
    dictionary.

    Users can skip this function and pass a user-defined set of dictionaries
    with the same keys to `~.axes.Axes.violinplot` instead of using Matplotlib
    to do the calculations. See the *Returns* section below for the keys
    that must be present in the dictionaries.

    Parameters
    ----------
    X : array-like
        Sample data that will be used to produce the gaussian kernel density
        estimates. Must have 2 or fewer dimensions.

    method : callable
        The method used to calculate the kernel density estimate for each
        column of data. When called via ``method(v, coords)``, it should
        return a vector of the values of the KDE evaluated at the values
        specified in coords.

    points : int, default: 100
        Defines the number of points to evaluate each of the gaussian kernel
        density estimates at.

    quantiles : array-like, default: None
        Defines (if not None) a list of floats in interval [0, 1] for each
        column of data, which represents the quantiles that will be rendered
        for that column of data. Must have 2 or fewer dimensions. 1D array will
        be treated as a singleton list containing them.

    Returns
    -------
    list of dict
        A list of dictionaries containing the results for each column of data.
        The dictionaries contain at least the following:

        - coords: A list of scalars containing the coordinates this particular
          kernel density estimate was evaluated at.
        - vals: A list of scalars containing the values of the kernel density
          estimate at each of the coordinates given in *coords*.
        - mean: The mean value for this column of data.
        - median: The median value for this column of data.
        - min: The minimum value for this column of data.
        - max: The maximum value for this column of data.
        - quantiles: The quantile values for this column of data.
    

## violin_stats#assign:vpstats {lead}
List of dictionaries describing each of the violins.

## violin_stats#assign:X {lead}
Want X to be a list of data sequences

## violin_stats#if:quantiles is not None and len(quantiles) != 0 {lead}
Want quantiles to be as the same shape as data sequences

## violin_stats#if:quantiles is not None and len(quantiles) != 0/else {lead}
Else, mock quantiles if it's none or empty

## violin_stats#if:len(X) != len(quantiles) {lead}
quantiles should have the same size as dataset

## violin_stats#for:(x, q) in zip(X, quantiles) {lead}
Zip x and quantiles

## violin_stats#for:(x, q) in zip(X, quantiles)/assign:stats {lead}
Dictionary of results for this distribution

## violin_stats#for:(x, q) in zip(X, quantiles)/assign:min_val {lead}
Calculate basic stats for the distribution

## violin_stats#for:(x, q) in zip(X, quantiles)/assign:coords {lead}
Evaluate the kernel density estimate

## violin_stats#for:(x, q) in zip(X, quantiles)/assign:stats['mean'] {lead}
Store additional statistics for this distribution

## violin_stats#for:(x, q) in zip(X, quantiles)/call:vpstats.append {lead}
Append to output

## pts_to_prestep#assign:steps[0, 0::2] {lead}
In all `pts_to_*step` functions, only assign once using *x* and *args*,
as converting to an array may be expensive.

## pts_to_midstep#assign:steps[0, :1] {trail}
Also works for zero-sized input.

## index_of {doc}

    A helper function to create reasonable x values for the given *y*.

    This is used for plotting (x, y) if x values are not explicitly given.

    First try ``y.index`` (assuming *y* is a `pandas.Series`), if that
    fails, use ``range(len(y))``.

    This will be extended in the future to deal with more types of
    labeled data.

    Parameters
    ----------
    y : float or array-like

    Returns
    -------
    x, y : ndarray
       The x and y values to plot.
    

## index_of#try~2/except:(np.VisibleDeprecationWarning, ValueError)/pass {lead}
NumPy 1.19 will warn on ragged input, and we can't actually use it.

## safe_first_element {doc}

    Return the first element in *obj*.

    This is a type-independent way of obtaining the first element,
    supporting both index access and the iterator protocol.
    

## _safe_first_finite {doc}

    Return the first non-None (and optionally finite) element in *obj*.

    This is a method for internal use.

    This is a type-independent way of obtaining the first non-None element,
    supporting both index access and the iterator protocol.
    The first non-None element will be obtained when skip_none is True.
    

## _safe_first_finite.safe_isfinite#try/except:TypeError/return {lead}
This is something that numpy can not make heads or tails
of, assume "finite"

## _safe_first_finite#if:skip_nonfinite is False/if:isinstance(obj, collections.abc.Iterator)/try {lead}
needed to accept `array.flat` as input.
np.flatiter reports as an instance of collections.Iterator
but can still be indexed via [].
This has the side effect of re-setting the iterator, but
that is acceptable.

## _safe_first_finite#if:skip_nonfinite is False/elif:isinstance(obj, np.flatiter)/return {lead}
TODO do the finite filtering on this

## sanitize_sequence {doc}

    Convert dictview objects to list. Other inputs are returned unchanged.
    

## normalize_kwargs {doc}

    Helper function to normalize kwarg inputs.

    Parameters
    ----------
    kw : dict or None
        A dict of keyword arguments.  None is explicitly supported and treated
        as an empty dict, to support functions with an optional parameter of
        the form ``props=None``.

    alias_mapping : dict or Artist subclass or Artist instance, optional
        A mapping between a canonical name to a list of aliases, in order of
        precedence from lowest to highest.

        If the canonical value is not in the list it is assumed to have the
        highest priority.

        If an Artist subclass or instance is passed, use its properties alias
        mapping.

    Raises
    ------
    TypeError
        To match what Python raises if invalid arguments/keyword arguments are
        passed to a callable.
    

## normalize_kwargs#if:alias_mapping is None {lead}
deal with default value of alias_mapping

## normalize_kwargs#assign:ret {trail}
output dictionary

## _lock_path {doc}

    Context manager for locking a path.

    Usage::

        with _lock_path(path):
            ...

    Another thread or process that attempts to lock the same path will wait
    until this context manager is exited.

    The lock is implemented by creating a temporary file in the parent
    directory, so that directory must exist and be writable.
    

## _topmost_artist {doc}

    Get the topmost artist of a list.

    In case of a tie, return the *last* of the tied artists, as it will be
    drawn on top of the others. `max` returns the first maximum in case of
    ties, so we need to iterate over the list in reverse order.
    

## _str_equal {doc}

    Return whether *obj* is a string equal to string *s*.

    This helper solely exists to handle the case where *obj* is a numpy array,
    because in such cases, a naive ``obj == s`` would yield an array, which
    cannot be used in a boolean context.
    

## _str_lower_equal {doc}

    Return whether *obj* is a string equal, when lowercased, to string *s*.

    This helper solely exists to handle the case where *obj* is a numpy array,
    because in such cases, a naive ``obj == s`` would yield an array, which
    cannot be used in a boolean context.
    

## _array_perimeter#assign:forward {lead}
note we use Python's half-open ranges to avoid repeating
the corners

## _array_perimeter#assign:forward {trail}
[0 ... -1)

## _array_perimeter#assign:backward {trail}
[-1 ... 0)

## _array_patch_perimeters {doc}

    Extract perimeters of patches from *arr*.

    Extracted patches are of size (*rstride* + 1) x (*cstride* + 1) and
    share perimeters with their neighbors. The ordering of the vertices matches
    that returned by ``_array_perimeter``.

    Parameters
    ----------
    x : ndarray, shape (N, M)
        Input array
    rstride : int
        Vertical (row) stride between corresponding elements of each patch
    cstride : int
        Horizontal (column) stride between corresponding elements of each patch

    Returns
    -------
    ndarray, shape (N/rstride * M/cstride, 2 * (rstride + cstride))
    

## _array_patch_perimeters#assign:top {lead}
We build up each perimeter from four half-open intervals. Here is an
illustrated explanation for rstride == cstride == 3

      T T T R
      L     R
      L     R
      L B B B

where T means that this element will be in the top array, R for right,
B for bottom and L for left. Each of the arrays below has a shape of:

   (number of perimeters that can be extracted vertically,
    number of perimeters that can be extracted horizontally,
    cstride for top and bottom and rstride for left and right)

Note that _unfold doesn't incur any memory copies, so the only costly
operation here is the np.concatenate.

## _setattr_cm {doc}

    Temporarily set some attributes; restore original state at context exit.
    

## _setattr_cm#for:attr in kwargs/if:attr in obj.__dict__ or orig is sentinel/assign:origs[attr] {lead}
if we are pulling from the instance dict or the object
does not have this attribute we can trust the above

## _setattr_cm#for:attr in kwargs/if:attr in obj.__dict__ or orig is sentinel/else/assign:cls_orig {lead}
if the attribute is not in the instance dict it must be
from the class level

## _setattr_cm#for:attr in kwargs/if:attr in obj.__dict__ or orig is sentinel/else/if:isinstance(cls_orig, property) {lead}
if we are dealing with a property (but not a general descriptor)
we want to set the original value back.

## _setattr_cm#for:attr in kwargs/if:attr in obj.__dict__ or orig is sentinel/else/if:isinstance(cls_orig, property)/else {lead}
otherwise this is _something_ we are going to shadow at
the instance dict level from higher up in the MRO.  We
are going to assume we can delattr(obj, attr) to clean
up after ourselves.  It is possible that this code will
fail if used with a non-property custom descriptor which
implements __set__ (and __delete__ does not act like a
stack).  However, this is an internal tool and we do not
currently have any custom descriptors.

## _premultiplied_argb32_to_unmultiplied_rgba8888 {lead}
Agg's buffers are unmultiplied RGBA8888, which neither PyQt<=5.1 nor cairo
support; however, both do support premultiplied ARGB32.

## _premultiplied_argb32_to_unmultiplied_rgba8888 {doc}

    Convert a premultiplied ARGB32 buffer to an unmultiplied RGBA8888 buffer.
    

## _premultiplied_argb32_to_unmultiplied_rgba8888#assign:rgba {lead}
.take() ensures C-contiguity of the result.

## _premultiplied_argb32_to_unmultiplied_rgba8888#assign:mask {lead}
Un-premultiply alpha.  The formula is the same as in cairo-png.c.

## _unmultiplied_rgba8888_to_premultiplied_argb32 {doc}

    Convert an unmultiplied RGBA8888 buffer to a premultiplied ARGB32 buffer.
    

## _unmultiplied_rgba8888_to_premultiplied_argb32#if:alpha8.min() != 0xff {lead}
Only bother premultiplying when the alpha channel is not fully opaque,
as the cost is not negligible.  The unsafe cast is needed to do the
multiplication in-place in an integer buffer.

## _get_nonzero_slices {doc}

    Return the bounds of the nonzero region of a 2D array as a pair of slices.

    ``buf[_get_nonzero_slices(buf)]`` is the smallest sub-rectangle in *buf*
    that encloses all non-zero entries in *buf*.  If *buf* is fully zero, then
    ``(slice(0, 0), slice(0, 0))`` is returned.
    

## _pformat_subprocess {doc}
Pretty-format a subprocess command for printing/logging purposes.

## _check_and_log_subprocess {doc}

    Run *command*, returning its stdout output if it succeeds.

    If it fails (exits with nonzero return code), raise an exception whose text
    includes the failed command and captured stdout and stderr output.

    Regardless of the return code, the command is logged at DEBUG level on
    *logger*.  In case of success, the output is likewise logged.
    

## _backend_module_name {doc}

    Convert a backend name (either a standard backend -- "Agg", "TkAgg", ... --
    or a custom backend -- "module://...") to the corresponding module name).
    

## _setup_new_guiapp {doc}

    Perform OS-dependent setup when Matplotlib creates a new GUI application.
    

## _setup_new_guiapp#try {lead}
Windows: If not explicit app user model id has been set yet (so we're not
already embedded), then set it to "matplotlib", so that taskbar icons are
correct.

## _format_approx {doc}

    Format the number with at most the number of decimals given as precision.
    Remove trailing zeros and possibly the decimal point.
    

## _g_sig_digits {doc}

    Return the number of significant digits to %g-format *value*, assuming that
    it is known with an error of *delta*.
    

## _g_sig_digits#if:delta == 0/assign:delta {lead}
delta = 0 may occur when trying to format values over a tiny range;
in that case, replace it by the distance to the closest float.

## _g_sig_digits#return {lead}
If e.g. value = 45.67 and delta = 0.02, then we want to round to 2 digits
after the decimal point (floor(log10(0.02)) = -2); 45.67 contributes 2
digits before the decimal point (floor(log10(45.67)) + 1 = 2): the total
is 4 significant digits.  A value of 0 contributes 1 "digit" before the
decimal point.
For inf or nan, the precision doesn't matter.

## _unikey_or_keysym_to_mplkey {doc}

    Convert a Unicode key or X keysym to a Matplotlib key name.

    The Unicode key is checked first; this avoids having to list most printable
    keysyms such as ``EuroSign``.
    

## _unikey_or_keysym_to_mplkey#if:unikey and unikey.isprintable() {lead}
For non-printable characters, gtk3 passes "\0" whereas tk passes an "".

## _unikey_or_keysym_to_mplkey#if:key.startswith("kp_") {trail}
keypad_x (including kp_enter).

## _unikey_or_keysym_to_mplkey#if:key.startswith("page_") {trail}
page_{up,down}

## _unikey_or_keysym_to_mplkey#if:key.endswith(("_l", "_r")) {trail}
alt_l, ctrl_l, shift_l.

## _unikey_or_keysym_to_mplkey#if:sys.platform == "darwin" and key == "meta"/assign:key {lead}
meta should be reported as command on mac

## _unikey_or_keysym_to_mplkey#assign:key~2/key:prior {trail}
Used by tk.

## _unikey_or_keysym_to_mplkey#assign:key~2/key:next {trail}
Used by tk.

## _make_class_factory {doc}

    Return a function that creates picklable classes inheriting from a mixin.

    After ::

        factory = _make_class_factory(FooMixin, fmt, attr_name)
        FooAxes = factory(Axes)

    ``Foo`` is a class that inherits from ``FooMixin`` and ``Axes`` and **is
    picklable** (picklability is what differentiates this from a plain call to
    `type`).  Its ``__name__`` is set to ``fmt.format(Axes.__name__)`` and the
    base class is stored in the ``attr_name`` attribute, if not None.

    Moreover, the return value of ``factory`` is memoized: calls with the same
    ``Axes`` class always return the same subclass.
    

## _make_class_factory.class_factory#if:issubclass(axes_class, mixin_class) {lead}
if we have already wrapped this class, declare victory!

## _make_class_factory.class_factory#assign:base_class {lead}
The parameter is named "axes_class" for backcompat but is really just
a base class; no axes semantics are used.

## _make_class_factory.class_factory.subcls.__module__ {lead}
Better approximation than __module__ = "matplotlib.cbook".

## _picklable_class_constructor {doc}
Internal helper for _make_class_factory.

## _unpack_to_numpy {doc}
Internal helper to extract data from e.g. pandas and xarray objects.

## _unpack_to_numpy#if:isinstance(x, np.ndarray)/return {lead}
If numpy, return directly

## _unpack_to_numpy#if:hasattr(x, 'to_numpy')/return {lead}
Assume that any to_numpy() method actually returns a numpy array

## _unpack_to_numpy#if:hasattr(x, 'values')/if:isinstance(xtmp, np.ndarray) {lead}
For example a dict has a 'values' attribute, but it is not a property
so in this case we do not want to return a function
