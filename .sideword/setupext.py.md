---
style: numpy
---

## _get_xdg_cache_dir {doc}

    Return the XDG cache directory.

    See https://standards.freedesktop.org/basedir-spec/basedir-spec-latest.html
    

## _get_xdg_cache_dir#if:not cache_dir/if:cache_dir.startswith('~/') {trail}
Expansion failed.

## get_fd_hash {doc}

    Compute the sha256 hash of the bytes in a file-like
    

## download_or_cache {doc}

    Get bytes from the given url or local cache.

    Parameters
    ----------
    url : str
        The url to download

    sha : str
        The sha256 of the file

    Returns
    -------
    BytesIO
        The file loaded into memory.
    

## download_or_cache#with:urllib.request.urlopen( Request(url, headers={"User-Agent": ""})) {lead}
jQueryUI's website blocks direct downloads from urllib.request's
default User-Agent, but not (for example) wget; so I don't feel too
bad passing in an empty User-Agent.

## _freetype_hashes {lead}
SHA256 hashes of the FreeType tarballs

## LOCAL_FREETYPE_VERSION {lead}
This is the version of FreeType to use when building a local
version.  It must match the value in
lib/matplotlib.__init__.py and also needs to be changed below in the
embedded windows build script (grep for "REMINDER" in this file)

## options {lead}
matplotlib build options, which can be altered using setup.cfg

## is_min_version {doc}

    Returns whether *found* is a version at least as high as *minversion*.
    

## <module>#if:options['display_status'] {lead}
Define the display functions only if display_status is True.

## PkgConfig {doc}
This is a class for communicating with pkg-config.

## PkgConfig.__init__ {doc}
Determines whether pkg-config exists on this machine.

## PkgConfig.setup_extension {doc}
Add parameters to the given *ext* for the given *package*.

## PkgConfig.setup_extension#assign:cmd {lead}
First, try to get the flags from pkg-config.

## PkgConfig.setup_extension#if:cmd is not None/try/assign:cflags {lead}
Use sys.getfilesystemencoding() to allow round-tripping
when passed back to later subprocess calls; do not use
locale.getpreferredencoding() which universal_newlines=True
would do.

## PkgConfig.setup_extension#if:sys.platform == 'win32' {lead~1}
If that fails, fall back on the defaults.

## PkgConfig.setup_extension#if:sys.platform == 'win32' {lead~2}
conda Windows header and library paths.
https://github.com/conda/conda/issues/2312 re: getting the env dir.

## PkgConfig.setup_extension#if:sys.platform == 'win32'/assign:conda_env_path {lead}
conda >= 4.1

## PkgConfig.setup_extension#if:sys.platform == 'win32'/assign:conda_env_path {trail}
conda < 4.1

## PkgConfig.setup_extension#call:ext.libraries.extend {lead}
Default linked libs.

## pkg_config {lead}
The PkgConfig class should be used through this singleton

## CheckFailed {doc}

    Exception thrown when a `SetupPackage.check` method fails.
    

## SetupPackage.check {doc}

        Checks whether the build dependencies are met.  Should raise a
        `CheckFailed` exception if the dependency could not be met, otherwise
        return a string indicating a version number or some other message
        indicating what was found.
        

## SetupPackage.get_packages {doc}

        Get a list of package names to add to the configuration.
        These are added to the `packages` list passed to
        `distutils.setup`.
        

## SetupPackage.get_namespace_packages {doc}

        Get a list of namespace package names to add to the configuration.
        These are added to the `namespace_packages` list passed to
        `distutils.setup`.
        

## SetupPackage.get_py_modules {doc}

        Get a list of top-level modules to add to the configuration.
        These are added to the `py_modules` list passed to
        `distutils.setup`.
        

## SetupPackage.get_package_data {doc}

        Get a package data dictionary to add to the configuration.
        These are merged into to the `package_data` list passed to
        `distutils.setup`.
        

## SetupPackage.get_extension {doc}

        Get a list of C extensions (`distutils.core.Extension`
        objects) to add to the configuration.  These are added to the
        `extensions` list passed to `distutils.setup`.
        

## SetupPackage.get_install_requires {doc}

        Get a list of Python packages that we require.
        pip/easy_install will attempt to download and install this
        package if it is not installed.
        

## SetupPackage.get_setup_requires {doc}

        Get a list of Python packages that we require at build time.
        pip/easy_install will attempt to download and install this
        package if it is not installed.
        

## SetupPackage.do_custom_build {doc}

        If a package needs to do extra custom things, such as building a
        third-party library, before building an extension, it should
        override this method.
        

## SetupPackage.install_help_msg {doc}

        Do not override this method !

        Generate the help message to show if the package is not installed.
        To use this in subclasses, simply add the dictionary `pkg_names` as
        a class variable:

        pkg_names = {
            "apt-get": <Name of the apt-get package>,
            "yum": <Name of the yum package>,
            "dnf": <Name of the dnf package>,
            "brew": <Name of the brew package>,
            "port": <Name of the port package>,
            "windows_url": <The url which has installation instructions>
            }

        All the dictionary keys are optional. If a key is not present or has
        the value `None` no message is provided for that platform.
        

## OptionalPackage.get_config {doc}

        Look at `setup.cfg` and return one of ["auto", True, False] indicating
        if the package is at default state ("auto"), forced by the user (case
        insensitively defined as 1, true, yes, on for True) or opted-out (case
        insensitively defined as 0, false, no, off for False).
        

## OptionalPackage.check {doc}

        Do not override this method!

        For custom dependency checks override self.check_requirements().
        Two things are checked: Configuration file and requirements.
        

## OptionalPackage.check#assign:conf {lead}
Check configuration file

## OptionalPackage.check#if:conf in [True, 'auto'] {lead}
Default "auto" state or install forced by user

## OptionalPackage.check#if:conf in [True, 'auto']/if:conf is True {lead}
Set non-optional if user sets `True` in config

## OptionalPackage.check#if:conf in [True, 'auto']/else {lead}
Configuration opt-out by user

## OptionalPackage.check#if:conf in [True, 'auto']/else/if:self.force is True {lead}
Some backend extensions (e.g. Agg) need to be built for certain
other GUI backends (e.g. TkAgg) even when manually disabled

## OptionalPackage.check#assign:additional_info {lead}
Check requirements and add extra information (if any) to message.
If requirements are not met a CheckFailed should be raised in there.

## OptionalPackage.check#return {lead}
No CheckFailed raised until now, return install message.

## OptionalPackage.check_requirements {doc}

        Override this method to do custom dependency checks.

         - Raise CheckFailed() if requirements are not met.
         - Return message with additional information, or an empty string
           (or None) for no additional information.
        

## _pkg_data_helper {doc}
Glob "lib/$pkg/$subdir/**/*", returning paths relative to "lib/$pkg".

## SampleData {doc}

    This handles the sample data that ships with matplotlib.  It is
    technically optional, though most often will be desired.
    

## Numpy.add_flags#call:ext.define_macros.extend/arg:[ ('PY_ARRAY_UNIQUE_SYMBOL', 'MPL_' + ext.name.replace('.', '_') + '_ARRAY_API'), ('NPY_NO_DEPRECATED_API', 'NPY_1_7_API_VERSION'), ('__STDC_FORMAT_MACROS', 1), ]/item:('PY_ARRAY_UNIQUE_SYMBOL', 'MPL_' + ext.name.replace('.', '_') + '_ARRAY_API') {lead}
Ensure that PY_ARRAY_UNIQUE_SYMBOL is uniquely defined for each
extension.

## Numpy.add_flags#call:ext.define_macros.extend/arg:[ ('PY_ARRAY_UNIQUE_SYMBOL', 'MPL_' + ext.name.replace('.', '_') + '_ARRAY_API'), ('NPY_NO_DEPRECATED_API', 'NPY_1_7_API_VERSION'), ('__STDC_FORMAT_MACROS', 1), ]/item:('__STDC_FORMAT_MACROS', 1) {lead}
Allow NumPy's printf format specifiers in C++.

## LibAgg.add_flags#call:ext.include_dirs.insert {lead}
We need a patched Agg not available elsewhere, so always use the
vendored version.

## FreeType {lead}
For FreeType2 and libpng, we add a separate checkdep_foo.c source to at the
top of the extension sources.  This file is compiled first and immediately
aborts the compilation either with "foo.h: No such file or directory" if the
header is not found, or an appropriate error message if the header indicates
a too-old version.

## FreeType.add_flags#if:options.get('local_freetype')/call:ext.include_dirs.insert {lead}
Statically link to the locally-built freetype.
This is certainly broken on Windows.

## FreeType.add_flags#if:options.get('local_freetype')/else/call:pkg_config.setup_extension/arg:ext {lead}
FreeType 2.3 has libtool version 9.11.3 as can be checked
from the tarball.  For FreeType>=2.4, there is a conversion
table in docs/VERSIONS.txt in the FreeType source tree.

## FreeType.do_custom_build#if:not options.get('local_freetype') {lead}
We're using a system freetype

## FreeType.do_custom_build#if:sys.platform == 'win32' {lead}
We've already built freetype

## FreeType.do_custom_build#if:os.path.isfile(os.path.join( src_path, 'objs', '.libs', libfreetype)) {lead}
bailing because it is already built

## FreeType.do_custom_build#if:not os.path.exists(src_path) {lead}
do we need to download / load the source from cache?

## FreeType.do_custom_build#if:not os.path.exists(src_path)/call:tar_contents.seek {lead}
just to be sure

## FreeType.do_custom_build#if:sys.platform != 'win32'/assign:env {lead}
compilation on all other platforms than windows

## FreeType.do_custom_build#if:sys.platform != 'win32'/else/call:shutil.rmtree {lead}
compilation on windows

## FreeType.do_custom_build#if:sys.platform != 'win32'/else/assign:vc {lead}
Note: freetype has no build profile for 2014, so we don't bother...

## FreeType.do_custom_build#if:sys.platform != 'win32'/else/call:pathlib.Path(src_path, "objs/.libs").mkdir {lead}
Move to the corresponding Unix build path.

## FreeType.do_custom_build#if:sys.platform != 'win32'/else/assign:lib_path, {lead}
Be robust against change of FreeType version.

## Qhull.add_flags#call:ext.include_dirs.insert {lead}
Qhull doesn't distribute pkg-config info, so we have no way of
knowing whether a system install is recent enough.  Thus, always use
the vendored version.

## BackendTkAgg.add_flags#if:sys.platform == 'win32'/call:ext.libraries.extend {lead}
psapi library needed for finding Tcl/Tk at run time.
user32 library needed for window manipulation functions.

## Dlls {doc}

    On Windows, this packages any DLL files that can be found in the
    lib/matplotlib/* directories.
    

## Dlls.get_config {doc}

        Look at `setup.cfg` and return one of ["auto", True, False] indicating
        if the package is at default state ("auto"), forced by the user (True)
        or opted-out (False).
        

## Dlls.get_config#try/except:Exception/return {trail}
<-- default
