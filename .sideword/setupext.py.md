---
style: numpy
---

## _get_xdg_cache_dir {doc}

    Return the `XDG cache directory`__.

    __ https://specifications.freedesktop.org/basedir-spec/latest/
    

## _get_xdg_cache_dir#if:not cache_dir/if:cache_dir.startswith('~/') {trail}
Expansion failed.

## _get_hash {doc}
Compute the sha256 hash of *data*.

## get_from_cache_or_download {doc}

    Get bytes from the given url or local cache.

    Parameters
    ----------
    url : str
        The url to download.
    sha : str
        The sha256 of the file.

    Returns
    -------
    BytesIO
        The file loaded into memory.
    

## get_from_cache_or_download#if:cache_dir is not None~1 {trail}
Try to read from cache.

## get_from_cache_or_download#with:urllib.request.urlopen( urllib.request.Request(url, headers={"User-Agent": ""}), context=_get_ssl_context()) {lead}
jQueryUI's website blocks direct downloads from urllib.request's
default User-Agent, but not (for example) wget; so I don't feel too
bad passing in an empty User-Agent.

## get_from_cache_or_download#if:cache_dir is not None~2 {trail}
Try to cache the downloaded file.

## get_and_extract_tarball {doc}

    Obtain a tarball (from cache or download) and extract it.

    Parameters
    ----------
    urls : list[str]
        URLs from which download is attempted (in order of attempt), if the
        tarball is not in the cache yet.
    sha : str
        SHA256 hash of the tarball; used both as a cache key (by
        `get_from_cache_or_download`) and to validate a downloaded tarball.
    dirname : path-like
        Directory where the tarball is extracted.
    

## get_and_extract_tarball#if:not toplevel.exists() {trail}
Download it or load it from cache.

## _freetype_hashes {lead}
SHA256 hashes of the FreeType tarballs

## TESTING_VERSION_OF_FREETYPE {lead}
This is the version of FreeType to use when building a local version.  It
must match the value in lib/matplotlib.__init__.py, and the cache path in
`.circleci/config.yml`.

## LOCAL_FREETYPE_VERSION {lead}
older versions of freetype are not supported for win/arm64
Matplotlib tests will not pass

## LOCAL_QHULL_VERSION {lead}
Also update the cache path in `.circleci/config.yml`.

## mplsetup_cfg {lead}
Matplotlib build options, which can be altered using mplsetup.cfg

## print_raw#pass {trail}
Suppress our own output.

## get_pkg_config#decorator:functools.lru_cache {trail}
We only need to compute this once.

## get_pkg_config {doc}

    Get path to pkg-config and set up the PKG_CONFIG environment variable.
    

## pkg_config_setup_extension {doc}
Add parameters to the given *ext* for the given *package*.

## pkg_config_setup_extension#assign:pkg_config {lead}
First, try to get the flags from pkg-config.

## pkg_config_setup_extension#if:cmd is not None/try/assign:cflags {lead}
Use sys.getfilesystemencoding() to allow round-tripping
when passed back to later subprocess calls; do not use
locale.getpreferredencoding() which universal_newlines=True
would do.

## pkg_config_setup_extension#if:sys.platform == 'win32' {lead~1}
If that fails, fall back on the defaults.

## pkg_config_setup_extension#if:sys.platform == 'win32' {lead~2}
conda Windows header and library paths.
https://github.com/conda/conda/issues/2312 re: getting the env dir.

## pkg_config_setup_extension#if:sys.platform == 'win32'/assign:conda_env_path {lead}
conda >= 4.1

## pkg_config_setup_extension#if:sys.platform == 'win32'/assign:conda_env_path {trail}
conda < 4.1

## pkg_config_setup_extension#call:ext.libraries.extend {lead}
Default linked libs.

## Skipped {doc}

    Exception thrown by `SetupPackage.check` to indicate that a package should
    be skipped.
    

## SetupPackage.check {doc}

        If the package should be installed, return an informative string, or
        None if no information should be displayed at all.

        If the package should be skipped, raise a `Skipped` exception.

        If a missing build dependency is fatal, call `sys.exit`.
        

## SetupPackage.get_package_data {doc}

        Get a package data dictionary to add to the configuration.
        These are merged into to the *package_data* list passed to
        `setuptools.setup`.
        

## SetupPackage.get_extensions {doc}

        Return or yield a list of C extensions (`distutils.core.Extension`
        objects) to add to the configuration.  These are added to the
        *extensions* list passed to `setuptools.setup`.
        

## SetupPackage.do_custom_build {doc}

        If a package needs to do extra custom things, such as building a
        third-party library, before building an extension, it should
        override this method.
        

## OptionalPackage.check {doc}

        Check whether ``mplsetup.cfg`` requests this package to be installed.

        May be overridden by subclasses for additional checks.
        

## OptionalPackage.check#if:config.getboolean("packages", self.name, fallback=self.default_config)/else {trail}
Configuration opt-out by user

## _pkg_data_helper {doc}
Glob "lib/$pkg/$subdir/**/*", returning paths relative to "lib/$pkg".

## Matplotlib.get_package_data#return/key:matplotlib/item:'*.dll' {trail}
Only actually matters on Windows.

## Matplotlib.get_extensions#assign:ext~1 {lead}
agg

## Matplotlib.get_extensions#assign:ext~2 {lead}
c_internal_utils

## Matplotlib.get_extensions#assign:ext~3 {lead}
ft2font

## Matplotlib.get_extensions#assign:ext~4 {lead}
image

## Matplotlib.get_extensions#assign:ext~5 {lead}
path

## Matplotlib.get_extensions#assign:ext~6 {lead}
qhull

## Matplotlib.get_extensions#assign:ext~7 {lead}
tkagg

## Matplotlib.get_extensions#assign:ext~7/arg:libraries {lead}
psapi library needed for finding Tcl/Tk at run time.

## Matplotlib.get_extensions#assign:ext~8 {lead}
tri

## Matplotlib.get_extensions#assign:ext~9 {lead}
ttconv

## add_numpy_flags#call:ext.define_macros.extend/arg:[ ('PY_ARRAY_UNIQUE_SYMBOL', 'MPL_' + ext.name.replace('.', '_') + '_ARRAY_API'), ('NPY_NO_DEPRECATED_API', 'NPY_1_7_API_VERSION'), ('__STDC_FORMAT_MACROS', 1), ]/item:('PY_ARRAY_UNIQUE_SYMBOL', 'MPL_' + ext.name.replace('.', '_') + '_ARRAY_API') {lead}
Ensure that PY_ARRAY_UNIQUE_SYMBOL is uniquely defined for each
extension.

## add_numpy_flags#call:ext.define_macros.extend/arg:[ ('PY_ARRAY_UNIQUE_SYMBOL', 'MPL_' + ext.name.replace('.', '_') + '_ARRAY_API'), ('NPY_NO_DEPRECATED_API', 'NPY_1_7_API_VERSION'), ('__STDC_FORMAT_MACROS', 1), ]/item:('__STDC_FORMAT_MACROS', 1) {lead}
Allow NumPy's printf format specifiers in C++.

## add_libagg_flags#call:ext.include_dirs.insert {lead}
We need a patched Agg not available elsewhere, so always use the vendored
version.

## add_libagg_flags_and_sources#call:ext.include_dirs.insert {lead}
We need a patched Agg not available elsewhere, so always use the vendored
version.

## get_ccompiler {doc}

    Return a new CCompiler instance.

    CCompiler used to be constructible via `distutils.ccompiler.new_compiler`,
    but this API was removed as part of the distutils deprecation.  Instead,
    we trick setuptools into instantiating it by creating a dummy Distribution
    with a list of extension modules that claims to be truthy, but is actually
    empty, and then running the Distribution's build_ext command.  (If using
    a plain empty ext_modules, build_ext would early-return without doing
    anything.)
    

## FreeType.add_flags#call:ext.sources.insert {lead}
checkdep_freetype2.c immediately aborts the compilation either with
"foo.h: No such file or directory" if the header is not found, or an
appropriate error message if the header indicates a too-old version.

## FreeType.add_flags#if:options.get('system_freetype')/call:pkg_config_setup_extension/arg:ext {lead}
FreeType 2.3 has libtool version 9.11.3 as can be checked
from the tarball.  For FreeType>=2.4, there is a conversion
table in docs/VERSIONS.txt in the FreeType source tree.

## FreeType.add_flags#if:options.get('system_freetype')/else/call:ext.include_dirs.insert {lead}
Statically link to the locally-built freetype.
This is certainly broken on Windows.

## FreeType.do_custom_build#if:options.get('system_freetype') {lead}
We're using a system freetype

## FreeType.do_custom_build#if:(src_path / 'objs' / '.libs' / libfreetype).is_file()/return {trail}
Bail out because we have already built FreeType.

## FreeType.do_custom_build#if:sys.platform != 'win32' {trail}
compilation on non-windows

## FreeType.do_custom_build#if:sys.platform != 'win32'/if:host is not None {trail}
May be unset on PyPy.

## FreeType.do_custom_build#if:sys.platform != 'win32'/else {trail}
compilation on windows

## FreeType.do_custom_build#if:sys.platform != 'win32'/else/call:(sln_path.parent / "Directory.Build.props").write_text {lead}
https://developercommunity.visualstudio.com/comments/190992/view.html

## FreeType.do_custom_build#if:sys.platform != 'win32'/else/call:(sln_path.parent / "Directory.Build.props").write_text/arg:"<?xml version='1.0' encoding='utf-8'?>" "<Project>" "<PropertyGroup>" "<WindowsTargetPlatformVersion>$(" "[Microsoft.Build.Utilities.ToolLocationHelper]" "::GetLatestSDKTargetPlatformVersion('Windows', '10.0')" ")</WindowsTargetPlatformVersion>" "</PropertyGroup>" "</Project>" {lead}
WindowsTargetPlatformVersion must be given on a single line.

## FreeType.do_custom_build#if:sys.platform != 'win32'/else/with:open(base_path / vc / "freetype.vcxproj", 'r+b') {lead}
It is not a trivial task to determine PlatformToolset to plug it
into msbuild command, and Directory.Build.props will not override
the value in the project file.
The DefaultPlatformToolset is from Microsoft.Cpp.Default.props

## FreeType.do_custom_build#if:sys.platform != 'win32'/else/with:TemporaryDirectory() {lead}
On setuptools versions that use "local" distutils,
``cc.spawn(["msbuild", ...])`` no longer manages to locate the
right executable, even though they are correctly on the PATH,
because only the env kwarg to Popen() is updated, and not
os.environ["PATH"]. Instead, use shutil.which to walk the PATH
and get absolute executable paths.

## FreeType.do_custom_build#if:sys.platform != 'win32'/else/assign:msbuild_config {lead}
Freetype 2.10.0+ support static builds.

## FreeType.do_custom_build#if:sys.platform != 'win32'/else/call:(src_path / "objs" / ".libs").mkdir {lead}
Move to the corresponding Unix build path.

## FreeType.do_custom_build#if:sys.platform != 'win32'/else/assign:lib_paths {lead}
Be robust against change of FreeType version.

## FreeType.do_custom_build#if:sys.platform != 'win32'/else/assign:lib_path, {lead}
Select FreeType library for required platform
