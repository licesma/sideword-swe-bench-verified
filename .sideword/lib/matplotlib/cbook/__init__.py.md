---
style: numpy
---

## <module> {doc}

A collection of utility functions and classes.  Originally, many
(but not all) were from the Python Cookbook -- hence the name cbook.

This module is safe to import from anywhere within matplotlib;
it imports matplotlib only at runtime.


## unicode_safe#if:isinstance(s, bytes)/try/assign:preferredencoding {lead}
On some systems, locale.getpreferredencoding returns None,
which can break unicode; and the sage project reports that
some systems have incorrect locale specifications, e.g.,
an encoding instead of a valid locale name.  Another
pathological case that has been reported is an empty string.
On some systems, getpreferredencoding sets the locale, which has
side effects.  Passing False eliminates those side effects.

## _StrongRef {doc}

    Wrapper similar to a weakref, but keeping a strong reference to the object.
    

## CallbackRegistry.__init__ {lead}
We maintain two mappings:
  callbacks: signal -> {cid -> callback}
  _func_cid_map: signal -> {callback -> cid}
(actually, callbacks are weakrefs to the actual callbacks).

## CallbackRegistry.__getstate__ {lead}
In general, callbacks may not be pickled; thus, we simply recreate an
empty dictionary at unpickling.  In order to ensure that `__setstate__`
(which just defers to `__init__`) is called, `__getstate__` must
return a truthy value (for pickle protocol>=3, i.e. Py3, the
*actual* behavior is that `__setstate__` will be called as long as
`__getstate__` does not return `None`, but this is undocumented -- see
http://bugs.python.org/issue12290).

## CallbackRegistry.connect {doc}
Register *func* to be called when signal *s* is generated.
        

## CallbackRegistry.disconnect {doc}
Disconnect the callback registered with callback id *cid*.
        

## CallbackRegistry.process {doc}

        Process signal *s*.

        All of the functions registered to receive callbacks on *s* will be
        called with ``*args`` and ``**kwargs``.
        

## CallbackRegistry.process#for:cid, ref in list(self.callbacks.get(s, {}).items())/if:func is not None/try/except:Exception {lead}
this does not capture KeyboardInterrupt, SystemExit,
and GeneratorExit

## silent_list {doc}

    override repr when returning a list of matplotlib artists to
    prevent long, meaningless output.  This is meant to be used for a
    homogeneous list of a given type
    

## silent_list.__getstate__#return {lead}
store a dictionary of this SilentList's state

## IgnoredKeywordWarning {doc}

    A class for issuing warnings about keyword arguments that will be ignored
    by matplotlib
    

## local_over_kwdict {doc}

    Enforces the priority of a local variable over potentially conflicting
    argument(s) from a kwargs dict. The following possible output values are
    considered in order of priority:

        local_var > kwargs[keys[0]] > ... > kwargs[keys[-1]]

    The first of these whose value is not None will be returned. If all are
    None then None will be returned. Each key in keys will be removed from the
    kwargs dict in place.

    Parameters
    ----------
        local_var : any object
            The local variable (highest priority)

        kwargs : dict
            Dictionary of keyword arguments; modified in place

        keys : str(s)
            Name(s) of keyword arguments to process, in descending order of
            priority

    Returns
    -------
        out : any object
            Either local_var or one of kwargs[key] for key in keys

    Raises
    ------
        IgnoredKeywordWarning
            For each key in keys that is removed from kwargs but not used as
            the output value

    

## strip_math {doc}

    Remove latex formatting from mathtext.

    Only handles fully math and fully non-math strings.
    

## strip_math#if:len(s) >= 2 and s[0] == s[-1] == "$"/for:tex, plain in [ (r"\times", "x"), (r"\mathdefault", ""), (r"\rm", ""), (r"\cal", ""), (r"\tt", ""), (r"\it", ""), ("\\", ""), ("{", ""), ("}", ""), ] {lead}
Specifically for Formatter support.

## iterable {doc}
return true if *obj* is iterable

## is_hashable {doc}
Returns true if *obj* can be hashed

## is_writable_file_like {doc}
Return whether *obj* looks like a file object with a *write* method.

## file_requires_unicode {doc}

    Return whether the given writable file-like object requires Unicode to be
    written to it.
    

## is_numlike {doc}
return true if *obj* looks like a number

## to_filehandle {doc}

    Convert a path to an open file handle or pass-through a file-like object.

    Consider using `open_file_cm` instead, as it allows one to properly close
    newly created file objects more easily.

    Parameters
    ----------
    fname : str or PathLike or file-like object
        If `str` or `os.PathLike`, the file is opened using the flags specified
        by *flag* and *encoding*.  If a file-like object, it is passed through.
    flag : str, default 'r'
        Passed as the *mode* argument to `open` when *fname* is `str` or
        `os.PathLike`; ignored if *fname* is file-like.
    return_opened : bool, default False
        If True, return both the file object and a boolean indicating whether
        this was a new file (that the caller needs to close).  If False, return
        only the new file.
    encoding : str or None, default None
        Passed as the *mode* argument to `open` when *fname* is `str` or
        `os.PathLike`; ignored if *fname* is file-like.

    Returns
    -------
    fh : file-like
    opened : bool
        *opened* is only returned if *return_opened* is True.
    

## to_filehandle#if:isinstance(fname, str)/if:fname.endswith('.gz')/assign:flag {lead}
get rid of 'U' in flag for gzipped files.

## to_filehandle#if:isinstance(fname, str)/if:fname.endswith('.gz')/elif:fname.endswith('.bz2')/import:bz2 {lead}
python may not be complied with bz2 support,
bury import until we need it

## to_filehandle#if:isinstance(fname, str)/if:fname.endswith('.gz')/elif:fname.endswith('.bz2')/assign:flag {lead}
get rid of 'U' in flag for bz2 files

## open_file_cm {doc}
Pass through file objects and context-manage `.PathLike`\s.

## is_scalar_or_string {doc}
Return whether the given object is a scalar or string like.

## get_sample_data {doc}

    Return a sample data file.  *fname* is a path relative to the
    `mpl-data/sample_data` directory.  If *asfileobj* is `True`
    return a file object, otherwise just a file path.

    Set the rc parameter examples.directory to the directory where we should
    look, if sample_data files are stored in a location different than
    default (which is 'mpl-data/sample_data` at the same level of 'matplotlib`
    Python module files).

    If the filename ends in .gz, the file is implicitly ungzipped.
    

## get_sample_data#if:dict.__getitem__(matplotlib.rcParams, 'examples.directory') {lead}
Don't trigger deprecation warning when just fetching.

## mkdirs {doc}

    make directory *newdir* recursively, and set *mode*.  Equivalent to ::

        > mkdir -p NEWDIR
        > chmod MODE NEWDIR
    

## mkdirs#call:os.makedirs {lead}
this functionality is now in core python as of 3.2
LPY DROP

## _find_dedent_regex {lead}
A regular expression used to determine the amount of space to
remove.  It looks for the first sequence of spaces immediately
following the first newline, or at the beginning of the string.

## _dedent_regex {lead}
A cache to hold the regexs that actually remove the indent.

## dedent {doc}

    Remove excess indentation from docstring *s*.

    Discards any leading blank lines, then removes up to n whitespace
    characters from each line, where n is the number of leading
    whitespace characters in the first line. It differs from
    textwrap.dedent in its deletion of leading blank lines and its use
    of the first non-blank line to determine the indentation.

    It is also faster in most cases.
    

## dedent#param:s {post}
This implementation has a somewhat obtuse use of regular
expressions.  However, this function accounted for almost 30% of
matplotlib startup time, so it is worthy of optimization at all
costs.

## dedent#if:not s {trail}
includes case of s is None

## dedent#assign:nshift {lead}
This is the number of spaces to remove from the left-hand side.

## dedent#assign:unindent {lead}
Get a regex that will remove *up to* nshift spaces from the
beginning of each line.  If it isn't in the cache, generate it.

## listFiles {doc}

    Recursively list files

    from Parmar and Martelli in the Python Cookbook
    

## listFiles#assign:pattern_list {lead}
Expand patterns from semicolon-separated string to list

## listFiles#for:dirname, dirs, files in os.walk(root)/for:name in files {lead}
Append to results all relevant files (and perhaps folders)

## listFiles#for:dirname, dirs, files in os.walk(root)/if:not recurse {lead}
Block recursion if recursion was disallowed

## maxdict {doc}

    A dictionary with a maximum size; this doesn't override all the
    relevant methods to constrain the size, just setitem, so use with
    caution
    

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

        Raise *o* to the top of the stack.  *o* must be present in the stack.

        *o* is returned.
        

## Stack.remove {doc}
Remove *o* from the stack.

## report_memory {trail}
argument may go away

## report_memory {doc}
Return the memory consumed by the process.

## safezip {doc}
make sure *args* are equal len before zipping

## safe_masked_invalid#if:not x.dtype.isnative/assign:x {lead}
Note that the argument to `byteswap` is 'inplace',
thus if we have already made a copy, do the byteswap in
place, else make a copy with the byte order swapped.
Be explicit that we are swapping the byte order of the dtype

## print_cycles {doc}

    *objects*
        A list of objects to find cycles in.  It is often useful to
        pass in gc.garbage to find the cycles that are preventing some
        objects from being garbage collected.

    *outstream*
        The stream for output.

    *show_progress*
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

## simple_linear_interpolation {doc}

    Resample an array with ``steps - 1`` points between original point pairs.

    Parameters
    ----------
    a : array, shape (n, ...)
    steps : int

    Returns
    -------
    array, shape ``((n - 1) * steps + 1, ...)``

    Along each column of *a*, ``(steps - 1)`` points are introduced between
    each original values; the values are linearly interpolated.
    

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
    extract a mask from categories 2, 3, and 4 if :meth:`np.isfinite`
    does not yield a Boolean array.

    All input arguments that are not passed unchanged are returned
    as ndarrays after removing the points or rows corresponding to
    masks in any of the arguments.

    A vastly simpler version of this function was originally
    written as a helper for Axes.scatter().

    

## delete_masked_points#assign:masks {trail}
list of masks that are True where good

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
    extract a mask from categories 2 and 4 if :meth:`np.isfinite`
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

## _combine_masks#for:i, x in enumerate(args)/if:is_scalar_or_string(x) or len(x) != nrecs/else/call:margs.append/arg:x {trail}
Possibly modified.

## boxplot_stats {doc}

    Returns list of dictionaries of statistics used to draw a series
    of box and whisker plots. The `Returns` section enumerates the
    required keys of the dictionary. Users can skip this function and
    pass a user-defined set of dictionaries to the new `axes.bxp` method
    instead of relying on MPL to do the calculations.

    Parameters
    ----------
    X : array-like
        Data that will be represented in the boxplots. Should have 2 or
        fewer dimensions.

    whis : float, string, or sequence (default = 1.5)
        As a float, determines the reach of the whiskers beyond the
        first and third quartiles. In other words, where IQR is the
        interquartile range (`Q3-Q1`), the upper whisker will extend to last
        datum less than `Q3 + whis*IQR`. Similarly, the lower whisker will
        extend to the first datum greater than `Q1 - whis*IQR`.
        Beyond the whiskers, data are considered outliers
        and are plotted as individual points. This can be set to an
        ascending sequence of percentiles (e.g., [5, 95]) to set the
        whiskers at specific percentiles of the data. Finally, `whis`
        can be the string ``'range'`` to force the whiskers to the
        minimum and maximum of the data. In the edge case that the 25th
        and 75th percentiles are equivalent, `whis` can be automatically
        set to ``'range'`` via the `autorange` option.

    bootstrap : int, optional
        Number of times the confidence intervals around the median
        should be bootstrapped (percentile method).

    labels : array-like, optional
        Labels for each dataset. Length must be compatible with
        dimensions of `X`.

    autorange : bool, optional (False)
        When `True` and the data are distributed such that the 25th and 75th
        percentiles are equal, ``whis`` is set to ``'range'`` such that the
        whisker ends are at the minimum and maximum of the data.

    Returns
    -------
    bxpstats : list of dict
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
        cilo       lower notch around the median
        cihi       upper notch around the median
        whislo     end of the lower whisker
        whishi     end of the upper whisker
        fliers     outliers
        ========   ===================================

    Notes
    -----
    Non-bootstrapping approach to confidence interval uses Gaussian-
    based asymptotic approximation:

    .. math::

        \\mathrm{med} \\pm 1.57 \\times \\frac{\\mathrm{iqr}}{\\sqrt{N}}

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

## boxplot_stats#for:ii, (x, label) in enumerate(zip(X, labels))/if:np.isscalar(whis) {lead}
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
The ls_mapper maps short codes for line style to their full name used by
backends; the reverse mapper is for mapping full names to short ones.

## contiguous_regions {doc}

    Return a list of (ind0, ind1) such that mask[ind0:ind1].all() is
    True and we cover all such regions
    

## contiguous_regions#assign:idx,~1 {lead}
Find the indices of region changes, and correct offset

## contiguous_regions#assign:idx~3 {lead}
List operations are faster for moderately sized arrays

## contiguous_regions#if:mask[0] {lead}
Add first and/or last index if needed

## is_math_text#assign:s {lead}
Did we find an even number of non-escaped dollar signs?
If so, treat is as math text.

## _to_unmasked_float_array {doc}

    Convert a sequence to a float array; if input was a masked array, masked
    values are converted to nans.
    

## _check_1d {doc}

    Converts a sequence of less than 1 dimension, to an array of 1
    dimension; leaves everything else untouched.
    

## _reshape_2D {doc}

    Use Fortran ordering to convert ndarrays and lists of iterables to lists of
    1D arrays.

    Lists of iterables are converted by applying `np.asarray` to each of their
    elements.  1D ndarrays are returned in a singleton list containing them.
    2D ndarrays are converted to the list of their *columns*.

    *name* is used to generate the error message for invalid inputs.
    

## _reshape_2D#assign:X {lead}
Iterate over columns for ndarrays, over rows otherwise.

## _reshape_2D#if:len(X) == 0/elif:X.ndim == 1 and np.ndim(X[0]) == 0/return {lead}
1D array of scalars: directly return it.

## _reshape_2D#if:len(X) == 0/elif:X.ndim in [1, 2]/return {lead}
2D array, or 1D array of iterables: flatten them first.

## violin_stats {doc}

    Returns a list of dictionaries of data which can be used to draw a series
    of violin plots. See the `Returns` section below to view the required keys
    of the dictionary. Users can skip this function and pass a user-defined set
    of dictionaries to the `axes.vplot` method instead of using MPL to do the
    calculations.

    Parameters
    ----------
    X : array-like
        Sample data that will be used to produce the gaussian kernel density
        estimates. Must have 2 or fewer dimensions.

    method : callable
        The method used to calculate the kernel density estimate for each
        column of data. When called via `method(v, coords)`, it should
        return a vector of the values of the KDE evaluated at the values
        specified in coords.

    points : scalar, default = 100
        Defines the number of points to evaluate each of the gaussian kernel
        density estimates at.

    Returns
    -------

    A list of dictionaries containing the results for each column of data.
    The dictionaries contain at least the following:

        - coords: A list of scalars containing the coordinates this particular
          kernel density estimate was evaluated at.
        - vals: A list of scalars containing the values of the kernel density
          estimate at each of the coordinates given in `coords`.
        - mean: The mean value for this column of data.
        - median: The median value for this column of data.
        - min: The minimum value for this column of data.
        - max: The maximum value for this column of data.
    

## violin_stats#assign:vpstats {lead}
List of dictionaries describing each of the violins.

## violin_stats#assign:X {lead}
Want X to be a list of data sequences

## violin_stats#for:x in X/assign:stats {lead}
Dictionary of results for this distribution

## violin_stats#for:x in X/assign:min_val {lead}
Calculate basic stats for the distribution

## violin_stats#for:x in X/assign:coords {lead}
Evaluate the kernel density estimate

## violin_stats#for:x in X/assign:stats['mean'] {lead}
Store additional statistics for this distribution

## violin_stats#for:x in X/call:vpstats.append {lead}
Append to output

## pts_to_prestep {doc}

    Convert continuous line to pre-steps.

    Given a set of ``N`` points, convert to ``2N - 1`` points, which when
    connected linearly give a step function which changes values at the
    beginning of the intervals.

    Parameters
    ----------
    x : array
        The x location of the steps. May be empty.

    y1, ..., yp : array
        y arrays to be turned into steps; all must be the same length as ``x``.

    Returns
    -------
    out : array
        The x and y values converted to steps in the same order as the input;
        can be unpacked as ``x_out, y1_out, ..., yp_out``.  If the input is
        length ``N``, each of these arrays will be length ``2N + 1``. For
        ``N=0``, the length will be 0.

    Examples
    --------
    >> x_s, y1_s, y2_s = pts_to_prestep(x, y1, y2)
    

## pts_to_prestep#assign:steps[0, 0::2] {lead}
In all `pts_to_*step` functions, only assign *once* using `x` and `args`,
as converting to an array may be expensive.

## pts_to_poststep {doc}

    Convert continuous line to post-steps.

    Given a set of ``N`` points convert to ``2N + 1`` points, which when
    connected linearly give a step function which changes values at the end of
    the intervals.

    Parameters
    ----------
    x : array
        The x location of the steps. May be empty.

    y1, ..., yp : array
        y arrays to be turned into steps; all must be the same length as ``x``.

    Returns
    -------
    out : array
        The x and y values converted to steps in the same order as the input;
        can be unpacked as ``x_out, y1_out, ..., yp_out``.  If the input is
        length ``N``, each of these arrays will be length ``2N + 1``. For
        ``N=0``, the length will be 0.

    Examples
    --------
    >> x_s, y1_s, y2_s = pts_to_poststep(x, y1, y2)
    

## pts_to_midstep {doc}

    Convert continuous line to mid-steps.

    Given a set of ``N`` points convert to ``2N`` points which when connected
    linearly give a step function which changes values at the middle of the
    intervals.

    Parameters
    ----------
    x : array
        The x location of the steps. May be empty.

    y1, ..., yp : array
        y arrays to be turned into steps; all must be the same length as
        ``x``.

    Returns
    -------
    out : array
        The x and y values converted to steps in the same order as the input;
        can be unpacked as ``x_out, y1_out, ..., yp_out``.  If the input is
        length ``N``, each of these arrays will be length ``2N``.

    Examples
    --------
    >> x_s, y1_s, y2_s = pts_to_midstep(x, y1, y2)
    

## pts_to_midstep#assign:steps[0, :1] {trail}
Also works for zero-sized input.

## index_of {doc}

    A helper function to get the index of an input to plot
    against if x values are not explicitly given.

    Tries to get `y.index` (works if this is a pd.Series), if that
    fails, return np.arange(y.shape[0]).

    This will be extended in the future to deal with more types of
    labeled data.

    Parameters
    ----------
    y : scalar or array-like
        The proposed y-value

    Returns
    -------
    x, y : ndarray
       The x and y values to plot.
    

## safe_first_element#if:isinstance(obj, collections.abc.Iterator)/try {lead}
needed to accept `array.flat` as input.
np.flatiter reports as an instance of collections.Iterator
but can still be indexed via [].
This has the side effect of re-setting the iterator, but
that is acceptable.

## sanitize_sequence {doc}
Converts dictview object to list

## normalize_kwargs {doc}
Helper function to normalize kwarg inputs

    The order they are resolved are:

     1. aliasing
     2. required
     3. forbidden
     4. allowed

    This order means that only the canonical names need appear in
    `allowed`, `forbidden`, `required`

    Parameters
    ----------

    alias_mapping, dict, optional
        A mapping between a canonical name to a list of
        aliases, in order of precedence from lowest to highest.

        If the canonical value is not in the list it is assumed to have
        the highest priority.

    required : iterable, optional
        A tuple of fields that must be in kwargs.

    forbidden : iterable, optional
        A list of keys which may not be in kwargs

    allowed : tuple, optional
        A tuple of allowed fields.  If this not None, then raise if
        `kw` contains any keys not in the union of `required`
        and `allowed`.  To allow only the required fields pass in
        ``()`` for `allowed`

    Raises
    ------
    TypeError
        To match what python raises if invalid args/kwargs are passed to
        a callable.

    

## normalize_kwargs#if:alias_mapping is None {lead}
deal with default value of alias_mapping

## normalize_kwargs#assign:kw {lead}
make a local so we can pop

## normalize_kwargs#assign:ret {lead}
output dictionary

## normalize_kwargs#for:canonical, alias_list in alias_mapping.items() {lead}
hit all alias mappings

## normalize_kwargs#for:canonical, alias_list in alias_mapping.items()/assign:tmp {lead}
the alias lists are ordered from lowest to highest priority
so we know to use the last value in this list

## normalize_kwargs#for:canonical, alias_list in alias_mapping.items()/if:canonical not in alias_list {lead}
if canonical is not in the alias_list assume highest priority

## normalize_kwargs#for:canonical, alias_list in alias_mapping.items()/if:tmp {lead}
if we found anything in this set of aliases put it in the return
dict

## normalize_kwargs#call:ret.update {lead}
at this point we know that all keys which are aliased are removed, update
the return dictionary from the cleaned local copy of the input

## Locked {doc}

    Context manager to handle locks.

    Based on code from conda.

    (c) 2012-2013 Continuum Analytics, Inc. / https://www.continuum.io/
    All Rights Reserved

    conda is distributed under the terms of the BSD 3-clause license.
    Consult LICENSE_CONDA or https://opensource.org/licenses/BSD-3-Clause.
    

## Locked.__enter__#if:not files/else {trail}
PID lock already here --- someone else will remove it.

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
    

## _define_aliases {doc}
Class decorator for defining property aliases.

    Use as ::

        @cbook._define_aliases({"property": ["alias", ...], ...})
        class C: ...

    For each property, if the corresponding ``get_property`` is defined in the
    class so far, an alias named ``get_alias`` will be defined; the same will
    be done for setters.  If neither the getter nor the setter exists, an
    exception will be raised.

    The alias map is stored as the ``_alias_map`` attribute on the class and
    can be used by `~.normalize_kwargs` (which assumes that higher priority
    aliases come last).
    

## _define_aliases#if:cls is None {trail}
Return the actual class decorator.

## _define_aliases.make_alias {trail}
Enforce a closure over *name*.

## _define_aliases#if:hasattr(cls, "_alias_map")/raise:NotImplementedError {lead}
Need to decide on conflict resolution policy.

## _array_perimeter#assign:forward {lead}
note we use Python's half-open ranges to avoid repeating
the corners

## _array_perimeter#assign:forward {trail}
[0 ... -1)

## _array_perimeter#assign:backward {trail}
[-1 ... 0)

## _setattr_cm {doc}
Temporarily set some attributes; restore original state at context exit.
    

## _warn_external {doc}

    `warnings.warn` wrapper that sets *stacklevel* to "outside Matplotlib".

    The original emitter of the warning can be obtained by patching this
    function back to `warnings.warn`, i.e. ``cbook._warn_external =
    warnings.warn`` (or ``functools.partial(warnings.warn, stacklevel=2)``,
    etc.).
    

## _warn_external#for:stacklevel in itertools.count(1)/if:frame is None/break {lead}
when called in embedded context may hit frame is None

## _warn_external#for:stacklevel in itertools.count(1)/if:frame is None/break {post}
Work around sphinx-gallery not setting __name__.

## _premultiplied_argb32_to_unmultiplied_rgba8888 {lead}
Agg's buffers are unmultiplied RGBA8888, which neither PyQt4 nor cairo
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

## _check_and_log_subprocess {doc}

    Run *command* using `subprocess.check_output`.  If it succeeds, return the
    output (stdout and stderr); if not, raise an exception whose text includes
    the failed command and captured output.  Both the command and the output
    are logged at DEBUG level on *logger*.
    

## _check_not_matrix {doc}

    If any value in *kwargs* is a `np.matrix`, raise a TypeError with the key
    name in its message.
    
