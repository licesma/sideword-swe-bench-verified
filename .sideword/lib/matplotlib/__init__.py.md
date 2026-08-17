---
style: numpy
---

## <module> {doc}

This is an object-oriented plotting library.

A procedural interface is provided by the companion pyplot module,
which may be imported directly, e.g.::

    import matplotlib.pyplot as plt

or using ipython::

    ipython

at your terminal, followed by::

    In [1]: %matplotlib
    In [2]: import matplotlib.pyplot as plt

at the ipython shell prompt.

For the most part, direct use of the object-oriented library is
encouraged when programming; pyplot is primarily for working
interactively.  The
exceptions are the pyplot commands :func:`~matplotlib.pyplot.figure`,
:func:`~matplotlib.pyplot.subplot`,
:func:`~matplotlib.pyplot.subplots`, and
:func:`~pyplot.savefig`, which can greatly simplify scripting.

Modules include:

    :mod:`matplotlib.axes`
        defines the :class:`~matplotlib.axes.Axes` class.  Most pyplot
        commands are wrappers for :class:`~matplotlib.axes.Axes`
        methods.  The axes module is the highest level of OO access to
        the library.

    :mod:`matplotlib.figure`
        defines the :class:`~matplotlib.figure.Figure` class.

    :mod:`matplotlib.artist`
        defines the :class:`~matplotlib.artist.Artist` base class for
        all classes that draw things.

    :mod:`matplotlib.lines`
        defines the :class:`~matplotlib.lines.Line2D` class for
        drawing lines and markers

    :mod:`matplotlib.patches`
        defines classes for drawing polygons

    :mod:`matplotlib.text`
        defines the :class:`~matplotlib.text.Text`,
        :class:`~matplotlib.text.TextWithDash`, and
        :class:`~matplotlib.text.Annotate` classes

    :mod:`matplotlib.image`
        defines the :class:`~matplotlib.image.AxesImage` and
        :class:`~matplotlib.image.FigureImage` classes

    :mod:`matplotlib.collections`
        classes for efficient drawing of groups of lines or polygons

    :mod:`matplotlib.colors`
        classes for interpreting color specifications and for making
        colormaps

    :mod:`matplotlib.cm`
        colormaps and the :class:`~matplotlib.image.ScalarMappable`
        mixin class for providing color mapping functionality to other
        classes

    :mod:`matplotlib.ticker`
        classes for calculating tick mark locations and for formatting
        tick labels

    :mod:`matplotlib.backends`
        a subpackage with modules for various gui libraries and output
        formats

The base matplotlib namespace includes:

    :data:`~matplotlib.rcParams`
        a global dictionary of default configuration settings.  It is
        initialized by code which may be overridden by a matplotlibrc
        file.

    :func:`~matplotlib.rc`
        a function for setting groups of rcParams values

    :func:`~matplotlib.use`
        a function for setting the matplotlib backend.  If used, this
        function must be called immediately after importing matplotlib
        for the first time.  In particular, it must be called
        **before** importing pyplot (if pyplot is imported).

matplotlib was initially written by John D. Hunter (1968-2012) and is now
developed and maintained by a host of others.

Occasionally the internal documentation (python docstrings) will refer
to MATLAB&reg;, a registered trademark of The MathWorks, Inc.



## <module> {lead}
NOTE: This file must remain Python 2 compatible for the foreseeable future,
to ensure that we error out properly for existing editable installs.

## <module>#import:. {lead}
cbook must import matplotlib only within function
definitions, so it is safe to import from it here.

## <module>#import:matplotlib.cbook~2/item:mplDeprecation {trail}
deprecated

## <module>#import:._version {lead}
Get the version from the _version.py versioneer file. For a git checkout,
this is computed based on the number of commits since the last tag.

## compare_versions {doc}
Return whether version *a* is greater than or equal to version *b*.

## _check_versions#import:. {lead}
Quickfix to ensure Microsoft Visual C++ redistributable
DLLs are loaded before importing kiwisolver

## <module>#if:not hasattr(sys, 'argv') {trail}
for modpython

## _ensure_handler#decorator:functools.lru_cache {lead}
The decorator ensures this always returns the same handler (and it is only
attached once).

## _ensure_handler {doc}

    The first time this function is called, attach a `StreamHandler` using the
    same format as `logging.basicConfig` to the Matplotlib root logger.

    Return this handler every time this function is called.
    

## set_loglevel {doc}

    Sets the Matplotlib's root logger and root logger handler level, creating
    the handler if it does not exist yet.

    Typically, one should call ``set_loglevel("info")`` or
    ``set_loglevel("debug")`` to get additional debugging information.

    Parameters
    ----------
    level : {"notset", "debug", "info", "warning", "error", "critical"}
        The log level of the handler.

    Notes
    -----
    The first time this function is called, an additional handler is attached
    to Matplotlib's root handler; this handler is reused every time and this
    function simply manipulates the logger and handler's level.
    

## _logged_cached {doc}

    Decorator that logs a function's return value, and memoizes that value.

    After ::

        @_logged_cached(fmt)
        def func(): ...

    the first call to *func* will log its return value at the DEBUG level using
    %-format string *fmt*, and memoize it; later calls to *func* will directly
    return that value.
    

## _logged_cached#if:func is None {trail}
Return the actual decorator.

## _get_executable_info {doc}

    Get the version of some executable that Matplotlib optionally depends on.

    .. warning:
       The list of executables that this function supports is set according to
       Matplotlib's internal needs, and may change without notice.

    Parameters
    ----------
    name : str
        The executable to query.  The following values are currently supported:
        "dvipng", "gs", "inkscape", "magick", "pdftops".  This list is subject
        to change without notice.

    Returns
    -------
    If the executable is found, a namedtuple with fields ``executable`` (`str`)
    and ``version`` (`distutils.version.LooseVersion`, or ``None`` if the
    version cannot be determined).

    Raises
    ------
    FileNotFoundError
        If the executable is not found or older than the oldest version
        supported by Matplotlib.
    ValueError
        If the executable is not one that we know how to query.
    

## _get_executable_info.impl#try {lead}
Execute the subprocess specified by args; capture stdout and stderr.
Search for a regex match in the output; if the match succeeds, the
first group of the match is the version.
Return an _ExecInfo if the executable exists, and has a version of
at least min_ver (if set); else, raise FileNotFoundError.

## _get_executable_info#if:name == "dvipng"/elif:name == "gs"/assign:execs {lead}
"mgs" for miktex.

## _get_executable_info#if:name == "dvipng"/elif:name == "magick"/if:sys.platform == "win32"/import:winreg {lead}
Check the registry to avoid confusing ImageMagick's convert with
Windows's builtin convert.exe.

## _get_executable_info#if:name == "dvipng"/elif:name == "pdftops"/assign:info/arg:ignore_exit_code {post}
poppler version numbers.

## checkdep_ghostscript#if:checkdep_ghostscript.executable is None/if:sys.platform == 'win32'/assign:gs_execs {lead}
mgs is the name in miktex

## get_home {doc}

    Return the user's home directory.

    If the user's home directory cannot be found, return None.
    

## _create_tmp_config_or_cache_dir {doc}

    If the config or cache directory cannot be created, create a temporary one.
    

## _get_xdg_config_dir {doc}

    Return the XDG configuration directory, according to the `XDG
    base directory spec
    <http://standards.freedesktop.org/basedir-spec/basedir-spec-latest.html>`_.
    

## _get_xdg_cache_dir {doc}

    Return the XDG cache directory, according to the `XDG
    base directory spec
    <http://standards.freedesktop.org/basedir-spec/basedir-spec-latest.html>`_.
    

## get_configdir {doc}

    Return the string representing the configuration directory.

    The directory is chosen as follows:

    1. If the MPLCONFIGDIR environment variable is supplied, choose that.
    2a. On Linux, follow the XDG specification and look first in
        `$XDG_CONFIG_HOME`, if defined, or `$HOME/.config`.
    2b. On other platforms, choose `$HOME/.matplotlib`.
    3. If the chosen directory exists and is writable, use that as the
       configuration directory.
    4. If possible, create a temporary directory, and use it as the
       configuration directory.
    5. A writable directory could not be found or created; return None.
    

## get_cachedir {doc}

    Return the location of the cache directory.

    The procedure used to find the directory is the same as for
    _get_config_dir, except using `$XDG_CACHE_HOME`/`~/.cache` instead.
    

## _get_data_path {doc}
get the path to matplotlib data

## _get_data_path.get_candidate_paths#import:matplotlib.afm {lead}
setuptools' namespace_packages may hijack this init file
so need to try something known to be in Matplotlib, not basemap.

## _get_data_path.get_candidate_paths#if:getattr(sys, 'frozen', None) {lead}
py2exe zips pure python, so still need special check.

## _get_data_path.get_candidate_paths#if:getattr(sys, 'frozen', None)/yield~2 {lead}
Try again assuming we need to step up one more directory.

## _get_data_path.get_candidate_paths#if:getattr(sys, 'frozen', None)/yield~3 {lead}
Try again assuming sys.path[0] is a dir not a exe.

## matplotlib_fname {doc}

    Get the location of the config file.

    The file location is determined in the following order

    - ``$PWD/matplotlibrc``
    - ``$MATPLOTLIBRC`` if it is not a directory
    - ``$MATPLOTLIBRC/matplotlibrc``
    - ``$MPLCONFIGDIR/matplotlibrc``
    - On Linux,
        - ``$XDG_CONFIG_HOME/matplotlib/matplotlibrc`` (if ``$XDG_CONFIG_HOME``
          is defined)
        - or ``$HOME/.config/matplotlib/matplotlibrc`` (if ``$XDG_CONFIG_HOME``
          is not defined)
    - On other platforms,
        - ``$HOME/.matplotlib/matplotlibrc`` if ``$HOME`` is defined
    - Lastly, it looks in ``$MATPLOTLIBDATA/matplotlibrc``, which should always
      exist.
    

## _deprecated_map {lead}
rcParams deprecated and automatically mapped to another key.
Values are tuples of (version, new_name, f_old2new, f_new2old).

## _deprecated_ignore_map {lead}
rcParams deprecated; some can manually be mapped to another key.
Values are tuples of (version, new_name_or_None).

## _deprecated_remain_as_none {lead}
rcParams deprecated; can use None to suppress warnings; remain actually
listed in the rcParams (not included in _all_deprecated).
Values are tuples of (version,)

## RcParams {doc}

    A dictionary object including validation

    validating functions are defined and associated with rc parameters in
    :mod:`matplotlib.rcsetup`
    

## RcParams.__init__ {lead}
validate values on the way in

## RcParams.__iter__ {doc}
Yield sorted list of keys.

## RcParams.find_all {doc}

        Return the subset of this RcParams dictionary whose keys match,
        using :func:`re.search`, the given ``pattern``.

        .. note::

            Changes to the returned dictionary are *not* propagated to
            the parent RcParams dictionary.

        

## rc_params {doc}
Return a :class:`matplotlib.RcParams` instance from the
    default matplotlib rc file.
    

## is_url {doc}
Return True if string is an http, ftp, or file URL path.

## _rc_params_in_file {doc}
Return :class:`matplotlib.RcParams` from the contents of the given file.

    Unlike `rc_params_from_file`, the configuration class only contains the
    parameters specified in the file (i.e. default values are not filled in).
    

## _rc_params_in_file#for:key, (val, line, cnt) in rc_temp.items()/if:key in defaultParams/if:fail_on_error/assign:config[key] {trail}
try to convert to proper type or raise

## _rc_params_in_file#for:key, (val, line, cnt) in rc_temp.items()/if:key in defaultParams/if:fail_on_error/else/try/assign:config[key] {trail}
try to convert to proper type or skip

## rc_params_from_file {doc}
Return :class:`matplotlib.RcParams` from the contents of the given file.

    Parameters
    ----------
    fname : str
        Name of file parsed for matplotlib settings.
    fail_on_error : bool
        If True, raise an error when the parser fails to convert a parameter.
    use_default_template : bool
        If True, initialize with default parameters before updating with those
        in the given file. If False, the configuration class only contains the
        parameters specified in the file. (Useful for updating dicts.)
    

## rcParams {lead}
this is the instance used by the matplotlib classes

## <module>#if:dict.__getitem__(rcParams, 'examples.directory') {lead}
Don't trigger deprecation warning when just fetching.

## <module>#if:dict.__getitem__(rcParams, 'examples.directory')/if:not os.path.isabs(rcParams['examples.directory']) {lead}
paths that are intended to be relative to matplotlib_fname()
are allowed for the examples.directory parameter.
However, we will need to fully qualify the path because
Sphinx requires absolute paths.

## _basedir {lead}
Sometimes matplotlib_fname() can return relative paths,
Also, using realpath() guarantees that Sphinx will use
the same path that matplotlib sees (in case of weird symlinks).

## rc {doc}

    Set the current rc params.  *group* is the grouping for the rc, e.g.,
    for ``lines.linewidth`` the group is ``lines``, for
    ``axes.facecolor``, the group is ``axes``, and so on.  Group may
    also be a list or tuple of group names, e.g., (*xtick*, *ytick*).
    *kwargs* is a dictionary attribute name/value pairs, e.g.,::

      rc('lines', linewidth=2, color='r')

    sets the current rc params and is equivalent to::

      rcParams['lines.linewidth'] = 2
      rcParams['lines.color'] = 'r'

    The following aliases are available to save typing for interactive
    users:

    =====   =================
    Alias   Property
    =====   =================
    'lw'    'linewidth'
    'ls'    'linestyle'
    'c'     'color'
    'fc'    'facecolor'
    'ec'    'edgecolor'
    'mew'   'markeredgewidth'
    'aa'    'antialiased'
    =====   =================

    Thus you could abbreviate the above rc command as::

          rc('lines', lw=2, c='r')


    Note you can use python's kwargs dictionary facility to store
    dictionaries of default parameters.  e.g., you can customize the
    font rc as follows::

      font = {'family' : 'monospace',
              'weight' : 'bold',
              'size'   : 'larger'}

      rc('font', **font)  # pass in the font dict as kwargs

    This enables you to easily switch between several configurations.  Use
    ``matplotlib.style.use('default')`` or :func:`~matplotlib.rcdefaults` to
    restore the default rc params after changes.
    

## rcdefaults {doc}

    Restore the rc params from Matplotlib's internal default style.

    Style-blacklisted rc params (defined in
    `matplotlib.style.core.STYLE_BLACKLIST`) are not updated.

    See Also
    --------
    rc_file_defaults
        Restore the rc params from the rc file originally loaded by Matplotlib.
    matplotlib.style.use :
        Use a specific style file.  Call ``style.use('default')`` to restore
        the default style.
    

## rcdefaults#with:cbook._suppress_matplotlib_deprecation_warning() {lead}
Deprecation warnings were already handled when creating rcParamsDefault,
no need to reemit them here.

## rc_file_defaults {doc}

    Restore the rc params from the original rc file loaded by Matplotlib.

    Style-blacklisted rc params (defined in
    `matplotlib.style.core.STYLE_BLACKLIST`) are not updated.
    

## rc_file_defaults#with:cbook._suppress_matplotlib_deprecation_warning() {lead}
Deprecation warnings were already handled when creating rcParamsOrig, no
need to reemit them here.

## rc_file {doc}

    Update rc params from file.

    Style-blacklisted rc params (defined in
    `matplotlib.style.core.STYLE_BLACKLIST`) are not updated.

    Parameters
    ----------
    fname : str
        Name of file parsed for matplotlib settings.

    use_default_template : bool
        If True, initialize with default parameters before updating with those
        in the given file. If False, the current configuration persists
        and only the parameters specified in the file are updated.

    

## rc_file#with:cbook._suppress_matplotlib_deprecation_warning() {lead}
Deprecation warnings were already handled in rc_params_from_file, no need
to reemit them here.

## rc_context {doc}

    Return a context manager for managing rc settings.

    This allows one to do::

        with mpl.rc_context(fname='screen.rc'):
            plt.plot(x, a)
            with mpl.rc_context(fname='print.rc'):
                plt.plot(x, b)
            plt.plot(x, c)

    The 'a' vs 'x' and 'c' vs 'x' plots would have settings from
    'screen.rc', while the 'b' vs 'x' plot would have settings from
    'print.rc'.

    A dictionary can also be passed to the context manager::

        with mpl.rc_context(rc={'text.usetex': True}, fname='screen.rc'):
            plt.plot(x, a)

    The 'rc' dictionary takes precedence over the settings loaded from
    'fname'.  Passing a dictionary only is also valid. For example a
    common usage is::

        with mpl.rc_context(rc={'interactive': False}):
            fig, ax = plt.subplots()
            ax.plot(range(3), range(3))
            fig.savefig('A.png', format='png')
            plt.close(fig)
    

## rc_context.__init__ {lead}
While it may seem natural to implement rc_context using
contextlib.contextmanager, that would entail always calling the finally:
clause of the contextmanager (which restores the original rcs) including
during garbage collection; as a result, something like `plt.xkcd();
gc.collect()` would result in the style being lost (as `xkcd()` is
implemented on top of rc_context, and nothing is holding onto context
manager except possibly circular references.

## rc_context.__fallback#assign:updated_backend {lead}
If anything goes wrong, revert to the original rcs.

## rc_context.__fallback#if:self._orig['backend'] is rcsetup._auto_backend_sentinel {lead}
except for the backend.  If the context block triggered resolving
the auto backend resolution keep that value around

## use {doc}

    Select the backend used for rendering and GUI integration.

    Parameters
    ----------
    backend : str
        The backend to switch to.  This can either be one of the standard
        backend names, which are case-insensitive:

        - interactive backends:
          GTK3Agg, GTK3Cairo, MacOSX, nbAgg,
          Qt4Agg, Qt4Cairo, Qt5Agg, Qt5Cairo,
          TkAgg, TkCairo, WebAgg, WX, WXAgg, WXCairo

        - non-interactive backends:
          agg, cairo, pdf, pgf, ps, svg, template

        or a string of the form: ``module://my.module.name``.

    warn : bool, optional, default: False
        If True and not *force*, warn that the call will have no effect if
        this is called after pyplot has been imported and a backend is set up.


    force : bool, optional, default: True
        If True, attempt to switch the backend.   An ImportError is raised if
        an interactive backend is selected, but another interactive
        backend has already started.

    See Also
    --------
    :ref:`backends`
    matplotlib.get_backend
    

## use#if:dict.__getitem__(rcParams, 'backend') == name/pass {lead}
Nothing to do if the requested backend is already set

## use#if:dict.__getitem__(rcParams, 'backend') == name/pass {post}
pyplot has already been imported (which triggered backend selection)
and the requested backend is different from the current one.

## use#if:dict.__getitem__(rcParams, 'backend') == name/elif:'matplotlib.pyplot' in sys.modules/if:(not force) and warn {lead}
If we are going to force the switch, never warn, else, if warn
is True, then direct users to `plt.switch_backend`

## use#if:dict.__getitem__(rcParams, 'backend') == name/elif:'matplotlib.pyplot' in sys.modules/if:force {lead}
if we are going to force switching the backend, pull in
`switch_backend` from pyplot.  This will only happen if
pyplot is already imported.

## use#if:dict.__getitem__(rcParams, 'backend') == name/else/assign:rcParams['backend'] {lead}
Finally if pyplot is not imported update both rcParams and
rcDefaults so restoring the defaults later with rcdefaults
won't change the backend.  This is a bit of overkill as 'backend'
is already in style.core.STYLE_BLACKLIST, but better to be safe.

## get_backend {doc}

    Return the name of the current backend.

    See Also
    --------
    matplotlib.use
    

## interactive {doc}

    Set interactive mode to boolean b.

    If b is True, then draw after every plotting command, e.g., after xlabel
    

## is_interactive {doc}
Return true if plot mode is interactive

## tk_window_focus {doc}
Return true if focus maintenance under TkAgg on win32 is on.
     This currently works only for python.exe and IPython.exe.
     Both IDLE and Pythonwin.exe fail badly when tk_window_focus is on.

## _init_tests#import:platform {lead}
CPython's faulthandler since v3.6 handles exceptions on Windows
https://bugs.python.org/issue23848 but until v3.6.4 it was printing
non-fatal exceptions https://bugs.python.org/issue30557

## _init_tests#assign:LOCAL_FREETYPE_VERSION {lead}
The version of FreeType to install locally for running the
tests.  This must match the value in `setupext.py`

## test {doc}
Run the matplotlib test suite.

## <module>#assign:test.__test__ {trail}
pytest: this function is not a test

## _replacer {doc}

    Either returns ``data[value]`` or passes ``data`` back, converts either to
    a sequence.
    

## _replacer#try/if:isinstance(value, str) {lead}
if key isn't a string don't bother

## _replacer#try/if:isinstance(value, str)/assign:value {lead}
try to use __getitem__

## _replacer#try/except:Exception/pass {lead}
key does not exist, silently fall back to key

## _add_data_doc {doc}
Add documentation for a *data* field to the given docstring.

    Parameters
    ----------
    docstring : str
        The input docstring.
    replace_names : list of str or None
        The list of parameter names which arguments should be replaced by
        ``data[name]`` (if ``data[name]`` does not throw an exception).  If
        None, replacement is attempted for all arguments.

    Returns
    -------
        The augmented docstring.
    

## _preprocess_data {doc}

    A decorator to add a 'data' kwarg to a function.

    ::
        @_preprocess_data()
        def func(ax, *args, **kwargs): ...

    is a function with signature ``decorated(ax, *args, data=None, **kwargs)``
    with the following behavior:

    - if called with ``data=None``, forward the other arguments to ``func``;
    - otherwise, *data* must be a mapping; for any argument passed in as a
      string ``name``, replace the argument by ``data[name]`` (if this does not
      throw an exception), then forward the arguments to ``func``.

    In either case, any argument that is a `MappingView` is also converted to a
    list.

    Parameters
    ----------
    replace_names : list of str or None, optional, default: None
        The list of parameter names for which lookup into *data* should be
        attempted. If None, replacement is attempted for all arguments.
    label_namer : string, optional, default: None
        If set e.g. to "namer" (which must be a kwarg in the function's
        signature -- not as ``**kwargs``), if the *namer* argument passed in is
        a (string) key of *data* and no *label* kwarg is passed, then use the
        (string) value of the *namer* as *label*. ::

            @_preprocess_data(label_namer="foo")
            def func(foo, label=None): ...

            func("key", data={"key": value})
            # is equivalent to
            func.__wrapped__(value, label="key")
    

## _preprocess_data#if:func is None {trail}
Return the actual decorator.

## _preprocess_data#assign:arg_names~2 {trail}
remove the first "ax" / self arg

## _preprocess_data.inner#if:needs_label/assign:label {lead}
label_namer will be in all_kwargs as we asserted above that
`label_namer is None or label_namer in arg_names`.
