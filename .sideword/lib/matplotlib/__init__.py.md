---
style: numpy
---

## <module> {doc}

An object-oriented plotting library.

A procedural interface is provided by the companion pyplot module,
which may be imported directly, e.g.::

    import matplotlib.pyplot as plt

or using ipython::

    ipython

at your terminal, followed by::

    In [1]: %matplotlib
    In [2]: import matplotlib.pyplot as plt

at the ipython shell prompt.

For the most part, direct use of the explicit object-oriented library is
encouraged when programming; the implicit pyplot interface is primarily for
working interactively. The exceptions to this suggestion are the pyplot
functions `.pyplot.figure`, `.pyplot.subplot`, `.pyplot.subplots`, and
`.pyplot.savefig`, which can greatly simplify scripting.  See
:ref:`api_interfaces` for an explanation of the tradeoffs between the implicit
and explicit interfaces.

Modules include:

    :mod:`matplotlib.axes`
        The `~.axes.Axes` class.  Most pyplot functions are wrappers for
        `~.axes.Axes` methods.  The axes module is the highest level of OO
        access to the library.

    :mod:`matplotlib.figure`
        The `.Figure` class.

    :mod:`matplotlib.artist`
        The `.Artist` base class for all classes that draw things.

    :mod:`matplotlib.lines`
        The `.Line2D` class for drawing lines and markers.

    :mod:`matplotlib.patches`
        Classes for drawing polygons.

    :mod:`matplotlib.text`
        The `.Text` and `.Annotation` classes.

    :mod:`matplotlib.image`
        The `.AxesImage` and `.FigureImage` classes.

    :mod:`matplotlib.collections`
        Classes for efficient drawing of groups of lines or polygons.

    :mod:`matplotlib.colors`
        Color specifications and making colormaps.

    :mod:`matplotlib.cm`
        Colormaps, and the `.ScalarMappable` mixin class for providing color
        mapping functionality to other classes.

    :mod:`matplotlib.ticker`
        Calculation of tick mark locations and formatting of tick labels.

    :mod:`matplotlib.backends`
        A subpackage with modules for various GUI libraries and output formats.

The base matplotlib namespace includes:

    `~matplotlib.rcParams`
        Default configuration settings; their defaults may be overridden using
        a :file:`matplotlibrc` file.

    `~matplotlib.use`
        Setting the Matplotlib backend.  This should be called before any
        figure is created, because it is not possible to switch between
        different GUI backends after that.

The following environment variables can be used to customize the behavior::

    .. envvar:: MPLBACKEND

      This optional variable can be set to choose the Matplotlib backend. See
      :ref:`what-is-a-backend`.

    .. envvar:: MPLCONFIGDIR

      This is the directory used to store user customizations to
      Matplotlib, as well as some caches to improve performance. If
      :envvar:`MPLCONFIGDIR` is not defined, :file:`{HOME}/.config/matplotlib`
      and :file:`{HOME}/.cache/matplotlib` are used on Linux, and
      :file:`{HOME}/.matplotlib` on other platforms, if they are
      writable. Otherwise, the Python standard library's `tempfile.gettempdir`
      is used to find a base directory in which the :file:`matplotlib`
      subdirectory is created.

Matplotlib was initially written by John D. Hunter (1968-2012) and is now
developed and maintained by a host of others.

Occasionally the internal documentation (python docstrings) will refer
to MATLAB®, a registered trademark of The MathWorks, Inc.



## <module>#import:. {lead}
cbook must import matplotlib only within function
definitions, so it is safe to import from it here.

## _VersionInfo {lead}
modelled after sys.version_info

## _parse_to_version_info {doc}

    Parse a version string to a namedtuple analogous to sys.version_info.

    See:
    https://packaging.pypa.io/en/latest/version.html#packaging.version.parse
    https://docs.python.org/3/library/sys.html#sys.version_info
    

## _parse_to_version_info#if:v.pre is None and v.post is None and v.dev is None/else/return {lead}
fallback for v.post: guess-next-dev scheme from setuptools_scm

## _get_version {doc}
Return the version string used for __version__.

## _get_version#assign:root {lead}
Only shell out to a git subprocess if really needed, i.e. when we are in
a matplotlib git repo but not in a shallow clone, such as those used by
CI, as the latter would trigger a warning from setuptools_scm.

## _get_version#if:(root / ".matplotlib-repo").exists() and (root / ".git").exists() and not (root / ".git/shallow").exists()/else {trail}
Get the version from the _version.py setuptools_scm file.

## _check_versions#import:. {lead}
Quickfix to ensure Microsoft Visual C++ redistributable
DLLs are loaded before importing kiwisolver

## _ensure_handler#decorator:functools.lru_cache {lead}
The decorator ensures this always returns the same handler (and it is only
attached once).

## _ensure_handler {doc}

    The first time this function is called, attach a `StreamHandler` using the
    same format as `logging.basicConfig` to the Matplotlib root logger.

    Return this handler every time this function is called.
    

## set_loglevel {doc}

    Configure Matplotlib's logging levels.

    Matplotlib uses the standard library `logging` framework under the root
    logger 'matplotlib'.  This is a helper function to:

    - set Matplotlib's root logger level
    - set the root logger handler's level, creating the handler
      if it does not exist yet

    Typically, one should call ``set_loglevel("info")`` or
    ``set_loglevel("debug")`` to get additional debugging information.

    Users or applications that are installing their own logging handlers
    may want to directly manipulate ``logging.getLogger('matplotlib')`` rather
    than use this function.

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

## ExecutableNotFoundError {doc}

    Error raised when an executable that Matplotlib optionally
    depends on can't be found.
    

## _get_executable_info {doc}

    Get the version of some executable that Matplotlib optionally depends on.

    .. warning::
       The list of executables that this function supports is set according to
       Matplotlib's internal needs, and may change without notice.

    Parameters
    ----------
    name : str
        The executable to query.  The following values are currently supported:
        "dvipng", "gs", "inkscape", "magick", "pdftocairo", "pdftops".  This
        list is subject to change without notice.

    Returns
    -------
    tuple
        A namedtuple with fields ``executable`` (`str`) and ``version``
        (`packaging.Version`, or ``None`` if the version cannot be determined).

    Raises
    ------
    ExecutableNotFoundError
        If the executable is not found or older than the oldest version
        supported by Matplotlib.  For debugging purposes, it is also
        possible to "hide" an executable from Matplotlib by adding it to the
        :envvar:`_MPLHIDEEXECUTABLES` environment variable (a comma-separated
        list), which must be set prior to any calls to this function.
    ValueError
        If the executable is not one that we know how to query.
    

## _get_executable_info.impl#try {lead}
Execute the subprocess specified by args; capture stdout and stderr.
Search for a regex match in the output; if the match succeeds, the
first group of the match is the version.
Return an _ExecInfo if the executable exists, and has a version of
at least min_ver (if set); else, raise ExecutableNotFoundError.

## _get_executable_info#if:name == "dvipng"/elif:name == "gs"/assign:execs {lead}
"mgs" for miktex.

## _get_executable_info#if:name == "dvipng"/elif:name == "inkscape"/try/return {lead}
Try headless option first (needed for Inkscape version < 1.0):

## _get_executable_info#if:name == "dvipng"/elif:name == "inkscape"/try/except:ExecutableNotFoundError/pass {trail}
Suppress exception chaining.

## _get_executable_info#if:name == "dvipng"/elif:name == "inkscape"/return {lead}
If --without-gui is not accepted, we may be using Inkscape >= 1.0 so
try without it:

## _get_executable_info#if:name == "dvipng"/elif:name == "magick"/if:sys.platform == "win32"/import:winreg {lead}
Check the registry to avoid confusing ImageMagick's convert with
Windows's builtin convert.exe.

## _get_executable_info#if:name == "dvipng"/elif:name == "magick"/if:info.raw_version == "7.0.10-34"/raise:ExecutableNotFoundError {lead}
https://github.com/ImageMagick/ImageMagick/issues/2720

## _get_executable_info#if:name == "dvipng"/elif:name == "pdftops"/assign:info {post}
poppler version numbers.

## _get_xdg_config_dir {doc}

    Return the XDG configuration directory, according to the XDG base
    directory spec:

    https://specifications.freedesktop.org/basedir-spec/basedir-spec-latest.html
    

## _get_xdg_cache_dir {doc}

    Return the XDG cache directory, according to the XDG base directory spec:

    https://specifications.freedesktop.org/basedir-spec/basedir-spec-latest.html
    

## _get_config_or_cache_dir#if:configdir/elif:sys.platform.startswith(('linux', 'freebsd'))/assign:configdir {lead}
Only call _xdg_base_getter here so that MPLCONFIGDIR is tried first,
as _xdg_base_getter can throw.

## _get_config_or_cache_dir#assign:tmpdir {lead}
If the config or cache directory cannot be created or is not a writable
directory, create a temporary one.

## get_configdir {doc}

    Return the string path of the configuration directory.

    The directory is chosen as follows:

    1. If the MPLCONFIGDIR environment variable is supplied, choose that.
    2. On Linux, follow the XDG specification and look first in
       ``$XDG_CONFIG_HOME``, if defined, or ``$HOME/.config``.  On other
       platforms, choose ``$HOME/.matplotlib``.
    3. If the chosen directory exists and is writable, use that as the
       configuration directory.
    4. Else, create a temporary directory, and use it as the configuration
       directory.
    

## get_cachedir {doc}

    Return the string path of the cache directory.

    The procedure used to find the directory is the same as for
    _get_config_dir, except using ``$XDG_CACHE_HOME``/``$HOME/.cache`` instead.
    

## get_data_path {doc}
Return the path to Matplotlib data.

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
    

## matplotlib_fname.gen_candidates#yield~1 {lead}
rely on down-stream code to make absolute.  This protects us
from having to directly get the current working directory
which can fail if the user has ended up with a cwd that is
non-existent.

## _deprecated_map {lead}
rcParams deprecated and automatically mapped to another key.
Values are tuples of (version, new_name, f_old2new, f_new2old).

## _deprecated_ignore_map {lead}
rcParams deprecated; some can manually be mapped to another key.
Values are tuples of (version, new_name_or_None).

## _deprecated_remain_as_none {lead}
rcParams deprecated; can use None to suppress warnings; remain actually
listed in the rcParams.
Values are tuples of (version,)

## RcParams {doc}

    A dict-like key-value store for config parameters, including validation.

    Validating functions are defined and associated with rc parameters in
    :mod:`matplotlib.rcsetup`.

    The list of rcParams is:

    %s

    See Also
    --------
    :ref:`customizing-with-matplotlibrc-files`
    

## RcParams.__init__ {lead}
validate values on the way in

## RcParams._set {doc}

        Directly write data bypassing deprecation and validation logic.

        Notes
        -----
        As end user or downstream library you almost always should use
        ``rcParams[key] = val`` and not ``_set()``.

        There are only very few special cases that need direct data access.
        These cases previously used ``dict.__setitem__(rcParams, key, val)``,
        which is now deprecated and replaced by ``rcParams._set(key, val)``.

        Even though private, we guarantee API stability for ``rcParams._set``,
        i.e. it is subject to Matplotlib's API and deprecation policy.

        :meta public:
        

## RcParams._get {doc}

        Directly read data bypassing deprecation, backend and validation
        logic.

        Notes
        -----
        As end user or downstream library you almost always should use
        ``val = rcParams[key]`` and not ``_get()``.

        There are only very few special cases that need direct data access.
        These cases previously used ``dict.__getitem__(rcParams, key, val)``,
        which is now deprecated and replaced by ``rcParams._get(key)``.

        Even though private, we guarantee API stability for ``rcParams._get``,
        i.e. it is subject to Matplotlib's API and deprecation policy.

        :meta public:
        

## RcParams.__getitem__#if:key in _deprecated_map/elif:key == "backend" and self is globals().get("rcParams") {lead}
In theory, this should only ever be used after the global rcParams
has been set up, but better be safe e.g. in presence of breakpoints.

## RcParams._get_backend_or_none {doc}
Get the requested backend, if any, without triggering resolution.

## RcParams.__iter__ {doc}
Yield sorted list of keys.

## RcParams.find_all {doc}

        Return the subset of this RcParams dictionary whose keys match,
        using :func:`re.search`, the given ``pattern``.

        .. note::

            Changes to the returned dictionary are *not* propagated to
            the parent RcParams dictionary.

        

## RcParams.copy {doc}
Copy this RcParams instance.

## RcParams.copy#for:k in self {trail}
Skip deprecations and revalidation.

## rc_params {doc}
Construct a `RcParams` instance from the default Matplotlib rc file.

## _rc_params_in_file {doc}

    Construct a `RcParams` instance from file *fname*.

    Unlike `rc_params_from_file`, the configuration class only contains the
    parameters specified in the file (i.e. default values are not filled in).

    Parameters
    ----------
    fname : path-like
        The loaded file.
    transform : callable, default: the identity function
        A function called on each individual line of the file to transform it,
        before further parsing.
    fail_on_error : bool, default: False
        Whether invalid entries should result in an exception or a warning.
    

## _rc_params_in_file#with:_open_file_or_url(fname)/try/for:line_no, line in enumerate(fd, 1)/if:val.startswith('"') and val.endswith('"')/assign:val {trail}
strip double quotes

## _rc_params_in_file#for:key, (val, line, line_no) in rc_temp.items()/if:key in rcsetup._validators/if:fail_on_error/assign:config[key] {trail}
try to convert to proper type or raise

## _rc_params_in_file#for:key, (val, line, line_no) in rc_temp.items()/if:key in rcsetup._validators/if:fail_on_error/else/try/assign:config[key] {trail}
try to convert to proper type or skip

## _rc_params_in_file#for:key, (val, line, line_no) in rc_temp.items()/if:key in rcsetup._validators/else/assign:version {lead}
__version__ must be looked up as an attribute to trigger the
module-level __getattr__.

## rc_params_from_file {doc}

    Construct a `RcParams` from file *fname*.

    Parameters
    ----------
    fname : str or path-like
        A file with Matplotlib rc settings.
    fail_on_error : bool
        If True, raise an error when the parser fails to convert a parameter.
    use_default_template : bool
        If True, initialize with default parameters before updating with those
        in the given file. If False, the configuration class only contains the
        parameters specified in the file. (Useful for updating dicts.)
    

## rcParamsDefault {lead}
When constructing the global instances, we need to perform certain updates
by explicitly calling the superclass (dict.update, dict.items) to avoid
triggering resolution of _auto_backend_sentinel.

## rcParamsDefault#arg:transform {lead}
Strip leading comment.

## <module>#call:dict.setdefault {lead}
Normally, the default matplotlibrc file contains *no* entry for backend (the
corresponding line starts with ##, not #; we fill on _auto_backend_sentinel
in that case.  However, packagers can set a different default backend
(resulting in a normal `#backend: foo` line) in which case we should *not*
fill in _auto_backend_sentinel.

## rcParams {trail}
The global instance.

## <module>#with:_api.suppress_matplotlib_deprecation_warning()/assign:defaultParams {lead~1}
This also checks that all rcParams are indeed listed in the template.
Assigning to rcsetup.defaultParams is left only for backcompat.

## <module>#with:_api.suppress_matplotlib_deprecation_warning()/assign:defaultParams {lead~2}
We want to resolve deprecated rcParams, but not backend...

## rc {doc}

    Set the current `.rcParams`.  *group* is the grouping for the rc, e.g.,
    for ``lines.linewidth`` the group is ``lines``, for
    ``axes.facecolor``, the group is ``axes``, and so on.  Group may
    also be a list or tuple of group names, e.g., (*xtick*, *ytick*).
    *kwargs* is a dictionary attribute name/value pairs, e.g.,::

      rc('lines', linewidth=2, color='r')

    sets the current `.rcParams` and is equivalent to::

      rcParams['lines.linewidth'] = 2
      rcParams['lines.color'] = 'r'

    The following aliases are available to save typing for interactive users:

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

    Thus you could abbreviate the above call as::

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
    restore the default `.rcParams` after changes.

    Notes
    -----
    Similar functionality is available by using the normal dict interface, i.e.
    ``rcParams.update({"lines.linewidth": 2, ...})`` (but ``rcParams.update``
    does not support abbreviations or grouping).
    

## rcdefaults {doc}

    Restore the `.rcParams` from Matplotlib's internal default style.

    Style-blacklisted `.rcParams` (defined in
    ``matplotlib.style.core.STYLE_BLACKLIST``) are not updated.

    See Also
    --------
    matplotlib.rc_file_defaults
        Restore the `.rcParams` from the rc file originally loaded by
        Matplotlib.
    matplotlib.style.use
        Use a specific style file.  Call ``style.use('default')`` to restore
        the default style.
    

## rcdefaults#with:_api.suppress_matplotlib_deprecation_warning() {lead}
Deprecation warnings were already handled when creating rcParamsDefault,
no need to reemit them here.

## rc_file_defaults {doc}

    Restore the `.rcParams` from the original rc file loaded by Matplotlib.

    Style-blacklisted `.rcParams` (defined in
    ``matplotlib.style.core.STYLE_BLACKLIST``) are not updated.
    

## rc_file_defaults#with:_api.suppress_matplotlib_deprecation_warning() {lead}
Deprecation warnings were already handled when creating rcParamsOrig, no
need to reemit them here.

## rc_file {doc}

    Update `.rcParams` from file.

    Style-blacklisted `.rcParams` (defined in
    ``matplotlib.style.core.STYLE_BLACKLIST``) are not updated.

    Parameters
    ----------
    fname : str or path-like
        A file with Matplotlib rc settings.

    use_default_template : bool
        If True, initialize with default parameters before updating with those
        in the given file. If False, the current configuration persists
        and only the parameters specified in the file are updated.
    

## rc_file#with:_api.suppress_matplotlib_deprecation_warning() {lead}
Deprecation warnings were already handled in rc_params_from_file, no need
to reemit them here.

## rc_context {doc}

    Return a context manager for temporarily changing rcParams.

    The :rc:`backend` will not be reset by the context manager.

    rcParams changed both through the context manager invocation and
    in the body of the context will be reset on context exit.

    Parameters
    ----------
    rc : dict
        The rcParams to temporarily set.
    fname : str or path-like
        A file with Matplotlib rc settings. If both *fname* and *rc* are given,
        settings from *rc* take precedence.

    See Also
    --------
    :ref:`customizing-with-matplotlibrc-files`

    Examples
    --------
    Passing explicit values via a dict::

        with mpl.rc_context({'interactive': False}):
            fig, ax = plt.subplots()
            ax.plot(range(3), range(3))
            fig.savefig('example.png')
            plt.close(fig)

    Loading settings from a file::

         with mpl.rc_context(fname='print.rc'):
             plt.plot(x, y)  # uses 'print.rc'

    Setting in the context body::

        with mpl.rc_context():
            # will be reset
            mpl.rcParams['lines.linewidth'] = 5
            plt.plot(x, y)

    

## rc_context#try/finally/call:dict.update/arg:rcParams {trail}
Revert to the original rcs.

## use {doc}

    Select the backend used for rendering and GUI integration.

    If pyplot is already imported, `~matplotlib.pyplot.switch_backend` is used
    and if the new backend is different than the current backend, all Figures
    will be closed.

    Parameters
    ----------
    backend : str
        The backend to switch to.  This can either be one of the standard
        backend names, which are case-insensitive:

        - interactive backends:
          GTK3Agg, GTK3Cairo, GTK4Agg, GTK4Cairo, MacOSX, nbAgg, QtAgg,
          QtCairo, TkAgg, TkCairo, WebAgg, WX, WXAgg, WXCairo, Qt5Agg, Qt5Cairo

        - non-interactive backends:
          agg, cairo, pdf, pgf, ps, svg, template

        or a string of the form: ``module://my.module.name``.

        Switching to an interactive backend is not possible if an unrelated
        event loop has already been started (e.g., switching to GTK3Agg if a
        TkAgg window has already been opened).  Switching to a non-interactive
        backend is always possible.

    force : bool, default: True
        If True (the default), raise an `ImportError` if the backend cannot be
        set up (either because it fails to import, or because an incompatible
        GUI interactive framework is already running); if False, silently
        ignore the failure.

    See Also
    --------
    :ref:`backends`
    matplotlib.get_backend
    matplotlib.pyplot.switch_backend

    

## use#if:rcParams._get_backend_or_none() == name {lead}
don't (prematurely) resolve the "auto" backend setting

## use#if:rcParams._get_backend_or_none() == name/pass {lead}
Nothing to do if the requested backend is already set

## use#if:rcParams._get_backend_or_none() == name/else/assign:plt {lead}
if pyplot is not already imported, do not import it.  Doing
so may trigger a `plt.switch_backend` to the _default_ backend
before we get a chance to change to the one the user just requested

## use#if:rcParams._get_backend_or_none() == name/else/if:plt is not None {lead}
if pyplot is imported, then try to change backends

## use#if:rcParams._get_backend_or_none() == name/else/if:plt is not None/try/call:plt.switch_backend {lead}
we need this import check here to re-raise if the
user does not have the libraries to support their
chosen backend installed.

## use#if:rcParams._get_backend_or_none() == name/else/if:plt is not None/else {lead}
if we have not imported pyplot, then we can set the rcParam
value which will be respected when the user finally imports
pyplot

## use#assign:rcParams['backend_fallback'] {lead}
if the user has asked for a given backend, do not helpfully
fallback

## get_backend {doc}

    Return the name of the current backend.

    See Also
    --------
    matplotlib.use
    

## interactive {doc}

    Set whether to redraw after every plotting command (e.g. `.pyplot.xlabel`).
    

## is_interactive {doc}

    Return whether to redraw after every plotting command.

    .. note::

        This function is only intended for use in backends. End users should
        use `.pyplot.isinteractive` instead.
    

## _init_tests#assign:LOCAL_FREETYPE_VERSION {lead}
The version of FreeType to install locally for running the
tests.  This must match the value in `setupext.py`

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
    str
        The augmented docstring.
    

## _add_data_doc#if:_log.level <= logging.DEBUG {lead}
using string replacement instead of formatting has the advantages
1) simpler indent handling
2) prevent problems with formatting characters '{', '%' in the docstring

## _add_data_doc#if:_log.level <= logging.DEBUG/if:"data : indexable object, optional" not in docstring {lead}
test_data_parameter_replacement() tests against these log messages
make sure to keep message and test in sync

## _preprocess_data {doc}

    A decorator to add a 'data' kwarg to a function.

    When applied::

        @_preprocess_data()
        def func(ax, *args, **kwargs): ...

    the signature is modified to ``decorated(ax, *args, data=None, **kwargs)``
    with the following behavior:

    - if called with ``data=None``, forward the other arguments to ``func``;
    - otherwise, *data* must be a mapping; for any argument passed in as a
      string ``name``, replace the argument by ``data[name]`` (if this does not
      throw an exception), then forward the arguments to ``func``.

    In either case, any argument that is a `MappingView` is also converted to a
    list.

    Parameters
    ----------
    replace_names : list of str or None, default: None
        The list of parameter names for which lookup into *data* should be
        attempted. If None, replacement is attempted for all arguments.
    label_namer : str, default: None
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

## <module>#import:matplotlib.cm {lead}
workaround: we must defer colormaps import to after loading rcParams, because
colormap creation depends on rcParams
