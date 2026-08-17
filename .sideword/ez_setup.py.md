---
style: plain
---

## <module> {doc}

Setuptools bootstrapping installer.

Maintained at https://github.com/pypa/setuptools/tree/bootstrap.

Run this script to install or upgrade setuptools.

This method is DEPRECATED. Check https://github.com/pypa/setuptools/issues/581 for more details.


## DEFAULT_VERSION {lead}
33.1.1 is the last version that supports setuptools self upgrade/installation.

## _python_cmd {doc}

    Execute a command.

    Return True if the command succeeded.
    

## _install {doc}
Install Setuptools.

## _install#with:archive_context(archive_filename)/call:log.warn {lead}
installing

## _install#with:archive_context(archive_filename)/if:not _python_cmd('setup.py', 'install', *install_args)/return {lead}
exitcode will be 2

## _build_egg {doc}
Build Setuptools egg.

## _build_egg#with:archive_context(archive_filename)/call:log.warn {lead}
building an egg

## _build_egg#call:log.warn {lead}
returning the result

## ContextualZipFile {doc}
Supplement ZipFile class to support context manager for Python 2.6.

## ContextualZipFile.__new__ {doc}
Construct a ZipFile or ContextualZipFile as appropriate.

## archive_context {doc}

    Unzip filename to a temporary directory, set to the cwd.

    The unzipped target is cleaned up after.
    

## archive_context#try/assign:subdir {lead}
going in the directory

## _do_download {doc}
Download Setuptools.

## _do_download#if:'pkg_resources' in sys.modules {lead}
Remove previously-imported pkg_resources if present (see
https://bitbucket.org/pypa/setuptools/pull-request/7/ for details).

## use_setuptools {doc}

    Ensure that a setuptools version is installed.

    Return None. Raise SystemExit if the requested version
    or later cannot be installed.
    

## use_setuptools#assign:rep_modules {lead}
prior to importing, capture the module state for
representative modules.

## use_setuptools#try/return {lead}
a suitable version is already installed

## use_setuptools#try/except:ImportError/pass {lead}
pkg_resources not available; setuptools is not installed; download

## use_setuptools#try/except:pkg_resources.DistributionNotFound/pass {lead}
no version of setuptools was found; allow download

## use_setuptools#try/except:pkg_resources.VersionConflict/del:pkg_resources {lead}
otherwise, unload pkg_resources to allow the downloaded version to
 take precedence.

## _conflict_bail {doc}

    Setuptools was imported prior to invocation, so it is
    unsafe to unload it. Bail out.
    

## _clean_check {doc}

    Run the command to download target.

    If the command fails, clean up before re-raising the error.
    

## download_file_powershell {doc}

    Download the file at url to target using Powershell.

    Powershell will validate trust.
    Raise an exception if the command cannot complete.
    

## has_powershell {doc}
Determine if Powershell is available.

## download_file_insecure {doc}
Use Python to download the file, without connection authentication.

## download_file_insecure#try/assign:data {lead}
Read all the data in one block.

## download_file_insecure#with:open(target, "wb") {lead}
Write all the data in one block to avoid creating a partial file.

## download_setuptools {doc}

    Download setuptools from a specified location and return its filename.

    `version` should be a valid setuptools version number that is available
    as an sdist for download under the `download_base` URL (which should end
    with a '/'). `to_dir` is the directory where the egg will be downloaded.
    `delay` is the number of seconds to pause before an actual download
    attempt.

    ``downloader_factory`` should be a function taking no arguments and
    returning a function for downloading a URL to a target.
    

## download_setuptools#assign:to_dir {lead}
making sure we use the absolute path

## download_setuptools#if:not os.path.exists(saveto) {trail}
Avoid repeated downloads

## _build_install_args {doc}

    Build the arguments to 'python setup.py install' on the setuptools package.

    Returns list of command line arguments.
    

## _parse_args {doc}
Parse the command line for options.

## _parse_args#return {lead}
positional arguments are ignored

## _download_args {doc}
Return args for download_setuptools function from cmdline args.

## main {doc}
Install or upgrade setuptools and EasyInstall.
