---
style: numpy
---

## <module> {doc}

This bootstrap module contains code for ensuring that the astropy_helpers
package will be importable by the time the setup.py script runs.  It also
includes some workarounds to ensure that a recent-enough version of setuptools
is being used for the installation.

This module should be the first thing imported in the setup.py of distributions
that make use of the utilities in astropy_helpers.  If the distribution ships
with its own copy of astropy_helpers, this module will first attempt to import
from the shipped copy.  However, it will also check PyPI to see if there are
any bug-fix releases on top of the current version that may be useful to get
past platform-specific bugs that have been fixed.  When running setup.py, use
the ``--offline`` command-line option to disable the auto-upgrade checks.

When this module is imported or otherwise executed it automatically calls a
main function that attempts to read the project's setup.cfg file, which it
checks for a configuration section called ``[ah_bootstrap]`` the presences of
that section, and options therein, determine the next step taken:  If it
contains an option called ``auto_use`` with a value of ``True``, it will
automatically call the main function of this module called
`use_astropy_helpers` (see that function's docstring for full details).
Otherwise no further action is taken and by default the system-installed version
of astropy-helpers will be used (however, ``ah_bootstrap.use_astropy_helpers``
may be called manually from within the setup.py script).

This behavior can also be controlled using the ``--auto-use`` and
``--no-auto-use`` command-line flags. For clarity, an alias for
``--no-auto-use`` is ``--use-system-astropy-helpers``, and we recommend using
the latter if needed.

Additional options in the ``[ah_boostrap]`` section of setup.cfg have the same
names as the arguments to `use_astropy_helpers`, and can be used to configure
the bootstrap script when ``auto_use = True``.

See https://github.com/astropy/astropy-helpers for more details, and for the
latest version of this module.


## <module>#try~2 {lead~1}
What follows are several import statements meant to deal with install-time
issues with either missing or misbehaving pacakges (including making sure
setuptools itself is installed):

## <module>#try~2 {lead~2}
Some pre-setuptools checks to ensure that either distribute or setuptools >=
0.7 is used (over pre-distribute setuptools) if it is available on the path;
otherwise the latest setuptools will be downloaded and bootstrapped with
``ez_setup.py``.  This used to be included in a separate file called
setuptools_bootstrap.py; but it was combined into ah_bootstrap.py

## _setuptools {lead}
This may raise a DistributionNotFound in which case no version of
setuptools or distribute is properly installed

## _distribute {lead}
Older version of setuptools; check if we have distribute; again if
this results in DistributionNotFound we want to give up

## <module>#try~2/if:_setuptools not in _setuptools_req/if:_setuptools != _distribute/call:sys.path.insert {lead}
It's possible on some pathological systems to have an old version
of setuptools and distribute on sys.path simultaneously; make
sure distribute is the one that's used

## <module>#try~2/except:*/import:ez_setup {lead}
There are several types of exceptions that can occur here; if all else
fails bootstrap and use the bootstrapped version

## <module>#try~3 {lead}
typing as a dependency for 1.6.1+ Sphinx causes issues when imported after
initializing submodule with ah_boostrap.py
See discussion and references in
https://github.com/astropy/astropy-helpers/issues/302

## <module>#try~4 {lead}
Note: The following import is required as a workaround to
https://github.com/astropy/astropy-helpers/issues/89; if we don't import this
module now, it will get cleaned up after `run_setup` is called, but that will
later cause the TemporaryDirectory class defined in it to stop working when
used later on by setuptools

## <module>#try~5 {lead}
matplotlib can cause problems if it is imported from within a call of
run_setup(), because in some circumstances it will try to write to the user's
home directory, resulting in a SandboxViolation.  See
https://github.com/matplotlib/matplotlib/pull/4165
Making sure matplotlib, if it is available, is imported early in the setup
process can mitigate this (note importing matplotlib.pyplot has the same
issue)

## <module>#try~5/except:*/pass {lead}
Ignore if this fails for *any* reason*

## <module>#import:pkg_resources {lead~1}
End compatibility imports...

## <module>#import:pkg_resources {lead~2}
In case it didn't successfully import before the ez_setup checks

## DIST_NAME {lead}
TODO: Maybe enable checking for a specific version of astropy_helpers?

## DOWNLOAD_IF_NEEDED {lead}
Defaults for other options

## CFG_OPTIONS {lead}
A list of all the configuration options and their required types

## _Bootstrapper {doc}

    Bootstrapper implementation.  See ``use_astropy_helpers`` for parameter
    documentation.
    

## _Bootstrapper.__init__#if:not isinstance(path, str)/assign:path/arg:fs_encoding {trail}
path to unicode

## _Bootstrapper.index_url {lead}
Set other option attributes, using defaults where necessary

## _Bootstrapper.__init__#if:self.offline {lead}
If offline=True, override download and auto-upgrade

## _Bootstrapper.__init__#assign:git_dir_exists {lead}
If this is a release then the .git directory will not exist so we
should not use git.

## _Bootstrapper.is_submodule {lead}
Declared as False by default--later we check if astropy-helpers can be
upgraded from PyPI, but only if not using a source distribution (as in
the case of import from a git submodule)

## _Bootstrapper.main#if:auto_use/call:bootstrapper.run {lead}
Run the bootstrapper, otherwise the setup.py is using the old
use_astropy_helpers() interface, in which case it will run the
bootstrapper manually after reconfiguring it.

## _Bootstrapper.parse_command_line#if:'--no-git' in argv {lead}
For now we just pop recognized ah_bootstrap options out of the
arg list.  This is imperfect; in the unlikely case that a setup.py
custom command or even custom Distribution class defines an argument
of the same name then we will break that.  However there's a catch22
here that we can't just do full argument parsing right here, because
we don't yet know *how* to parse all possible command-line arguments.

## _Bootstrapper.run#for:key in list(sys.modules) {lead}
First, remove any previously imported versions of astropy_helpers;
this is necessary for nested installs where one package's installer
is installing another package via setuptools.sandbox.run_setup, as in
the case of setup_requires

## _Bootstrapper.run#for:key in list(sys.modules)/try/except:AttributeError/continue {lead}
Sometimes mysterious non-string things can turn up in
sys.modules

## _Bootstrapper.run#assign:self.is_submodule {lead}
Check to see if the path is a submodule

## _Bootstrapper.run#assign:dist~2 {lead}
This is a bit hacky, but if astropy_helpers was loaded from a
directory/submodule its Distribution object gets a "precedence" of
"DEVELOP_DIST".  However, in other cases it gets a precedence of
"EGG_DIST".  However, when activing the distribution it will only be
placed early on sys.path if it is treated as an EGG_DIST, so always
do that

## _Bootstrapper.run#try {lead}
Otherwise we found a version of astropy-helpers, so we're done
Just active the found distribution on sys.path--if we did a
download this usually happens automatically but it doesn't hurt to
do it again
Note: Adding the dist to the global working set also activates it
(makes it importable on sys.path) by default.

## _Bootstrapper.run#try/except:TypeError/if:dist.key in pkg_resources.working_set.by_key {lead}
Some (much) older versions of setuptools do not have the
replace=True option here.  These versions are old enough that all
bets may be off anyways, but it's easy enough to work around just
in case...

## _Bootstrapper.config {doc}

        A `dict` containing the options this `_Bootstrapper` was configured
        with.
        

## _Bootstrapper.get_local_directory_dist {doc}

        Handle importing a vendored package from a subdirectory of the source
        distribution.
        

## _Bootstrapper.get_local_directory_dist#if:dist is None/elif:self.auto_upgrade and not self.is_submodule/assign:upgrade {lead}
A version of astropy-helpers was found on the available path, but
check to see if a bugfix release is available on PyPI

## _Bootstrapper.get_local_file_dist {doc}

        Handle importing from a source archive; this also uses setup_requires
        but points easy_install directly to the source archive.
        

## _Bootstrapper.get_local_file_dist#if:dist is not None and self.auto_upgrade/assign:upgrade {lead}
A version of astropy-helpers was found on the available path, but
check to see if a bugfix release is available on PyPI

## _Bootstrapper.get_index_dist#return {lead}
No need to run auto-upgrade here since we've already presumably
gotten the most up-to-date version from the package index

## _Bootstrapper._directory_import {doc}

        Import astropy_helpers from the given path, which will be added to
        sys.path.

        Must return True if the import succeeded, and False otherwise.
        

## _Bootstrapper._directory_import#assign:path {lead}
Return True on success, False on failure but download is allowed, and
otherwise raise SystemExit

## _Bootstrapper._directory_import#assign:ws {lead}
Use an empty WorkingSet rather than the man
pkg_resources.working_set, since on older versions of setuptools this
will invoke a VersionConflict when trying to install an upgrade

## _Bootstrapper._directory_import#if:dist is None/assign:setup_py {lead}
We didn't find an egg-info/dist-info in the given path, but if a
setup.py exists we can generate it

## _Bootstrapper._directory_import#if:dist is None/if:os.path.isfile(setup_py)/call:sp.check_output {lead}
We use subprocess instead of run_setup from setuptools to
avoid segmentation faults - see the following for more details:
https://github.com/cython/cython/issues/2104

## _Bootstrapper._directory_import#if:dist is None/if:os.path.isfile(setup_py)/for:dist in pkg_resources.find_distributions(path, True)/return {lead}
There should be only one...

## _Bootstrapper._do_download._Distribution {lead}
Annoyingly, setuptools will not handle other arguments to
Distribution (such as options) before handling setup_requires, so it
is not straightforward to programmatically augment the arguments which
are passed to easy_install

## _Bootstrapper._do_download#try {lead}
NOTE: we need to parse the config file (e.g. setup.cfg) to make sure
it honours the options set in the [easy_install] section, and we need
to explicitly fetch the requirement eggs as setup_requires does not
get honored in recent versions of setuptools:
https://github.com/pypa/setuptools/issues/1273

## _Bootstrapper._do_download#try/with:context()/try/except:TypeError/pass {lead}
On older versions of setuptools, ignore_option_errors
doesn't exist, and the above two lines are not needed
so we can just continue

## _Bootstrapper._do_download#try/return {lead}
If the setup_requires succeeded it will have added the new dist to
the main working_set

## _Bootstrapper._do_upgrade#assign:next_version {lead}
Build up a requirement for a higher bugfix release but a lower minor
release (so API compatibility is guaranteed)

## _Bootstrapper._check_submodule {doc}

        Check if the given path is a git submodule.

        See the docstrings for ``_check_submodule_using_git`` and
        ``_check_submodule_no_git`` for further details.
        

## _Bootstrapper._check_submodule_using_git {doc}

        Check if the given path is a git submodule.  If so, attempt to initialize
        and/or update the submodule if needed.

        This function makes calls to the ``git`` command in subprocesses.  The
        ``_check_submodule_no_git`` option uses pure Python to check if the given
        path looks like a git submodule, but it cannot perform updates.
        

## _Bootstrapper._check_submodule_using_git#try/except:_CommandNotFound/return {lead}
The git command simply wasn't found; this is most likely the
case on user systems that don't have git and are simply
trying to install the package from PyPI or a source
distribution.  Silently ignore this case and simply don't try
to use submodules

## _Bootstrapper._check_submodule_using_git#if:returncode != 0 and stderr/assign:perl_warning {lead~1}
Unfortunately the return code alone cannot be relied on, as
earlier versions of git returned 0 even if the requested submodule
does not exist

## _Bootstrapper._check_submodule_using_git#if:returncode != 0 and stderr/assign:perl_warning {lead~2}
This is a warning that occurs in perl (from running git submodule)
which only occurs with a malformatted locale setting which can
happen sometimes on OSX.  See again
https://github.com/astropy/astropy/issues/2749

## _Bootstrapper._check_submodule_using_git#if:returncode != 0 and stderr/if:not stderr.strip().endswith(perl_warning)/call:log.warn {lead}
Some other unknown error condition occurred

## _Bootstrapper._check_submodule_using_git#assign:_git_submodule_status_re {lead}
Output of `git submodule status` is as follows:

1: Status indicator: '-' for submodule is uninitialized, '+' if
submodule is initialized but is not at the commit currently indicated
in .gitmodules (and thus needs to be updated), or 'U' if the
submodule is in an unstable state (i.e. has merge conflicts)

2. SHA-1 hash of the current commit of the submodule (we don't really
need this information but it's useful for checking that the output is
correct)

3. The output of `git describe` for the submodule's current commit
hash (this includes for example what branches the commit is on) but
only if the submodule is initialized.  We ignore this information for
now

## _Bootstrapper._check_submodule_using_git#assign:m {lead}
The stdout should only contain one line--the status of the
requested submodule

## _Bootstrapper._check_submodule_using_git#if:m/call:self._update_submodule {lead}
Yes, the path *is* a git submodule

## _Bootstrapper._check_submodule_no_git {doc}

        Like ``_check_submodule_using_git``, but simply parses the .gitmodules file
        to determine if the supplied path is a git submodule, and does not exec any
        subprocesses.

        This can only determine if a path is a submodule--it does not perform
        updates, etc.  This function may need to be updated if the format of the
        .gitmodules file is changed between git versions.
        

## _Bootstrapper._check_submodule_no_git#assign:gitmodules_fileobj {lead}
This is a minimal reader for gitconfig-style files.  It handles a few of
the quirks that make gitconfig files incompatible with ConfigParser-style
files, but does not support the full gitconfig syntax (just enough
needed to read a .gitmodules file).

## _Bootstrapper._check_submodule_no_git#with:io.open(gitmodules_path) {lead}
Must use io.open for cross-Python-compatible behavior wrt unicode

## _Bootstrapper._check_submodule_no_git#with:io.open(gitmodules_path)/for:line in f/assign:line {lead}
gitconfig files are more flexible with leading whitespace; just
go ahead and remove it

## _Bootstrapper._check_submodule_no_git#with:io.open(gitmodules_path)/for:line in f/if:line and line[0] in (':', ';') {lead}
comments can start with either # or ;

## _Bootstrapper._update_submodule#if:status == ' '/return {lead}
The submodule is up to date; no action necessary

## _CommandNotFound {doc}

    An exception raised when a command run with run_cmd is not found on the
    system.
    

## run_cmd {doc}

    Run a command in a subprocess, given as a list of command-line
    arguments.

    Returns a ``(returncode, stdout, stderr)`` tuple.
    

## run_cmd#try~1/assign:stdout, stderr {lead}
XXX: May block if either stdout or stderr fill their buffers;
however for the commands this is currently used for that is
unlikely (they should have very brief output)

## run_cmd#try~2 {lead}
Can fail of the default locale is not configured properly.  See
https://github.com/astropy/astropy/issues/2749.  For the purposes under
consideration 'latin1' is an acceptable fallback.

## run_cmd#try~2/except:ValueError/assign:stdio_encoding {lead}
Due to an OSX oddity locale.getdefaultlocale() can also crash
depending on the user's locale/language settings.  See:
http://bugs.python.org/issue18378

## run_cmd#if:not isinstance(stdout, str) {lead}
Unlikely to fail at this point but even then let's be flexible

## _next_version#if:hasattr(version, 'base_version')/if:version.base_version {lead}
New version parsing from setuptools >= 8.0

## _DummyFile {doc}
A noop writeable object.

## _DummyFile.errors {trail}
Required for Python 3.x

## _silence {doc}
A context manager that silences sys.stdout and sys.stderr.

## _silence#try/except:*/assign:sys.stdout {lead}
Go ahead and clean up so that exception handling can work normally

## use_astropy_helpers {doc}

    Ensure that the `astropy_helpers` module is available and is importable.
    This supports automatic submodule initialization if astropy_helpers is
    included in a project as a git submodule, or will download it from PyPI if
    necessary.

    Parameters
    ----------

    path : str or None, optional
        A filesystem path relative to the root of the project's source code
        that should be added to `sys.path` so that `astropy_helpers` can be
        imported from that path.

        If the path is a git submodule it will automatically be initialized
        and/or updated.

        The path may also be to a ``.tar.gz`` archive of the astropy_helpers
        source distribution.  In this case the archive is automatically
        unpacked and made temporarily available on `sys.path` as a ``.egg``
        archive.

        If `None` skip straight to downloading.

    download_if_needed : bool, optional
        If the provided filesystem path is not found an attempt will be made to
        download astropy_helpers from PyPI.  It will then be made temporarily
        available on `sys.path` as a ``.egg`` archive (using the
        ``setup_requires`` feature of setuptools.  If the ``--offline`` option
        is given at the command line the value of this argument is overridden
        to `False`.

    index_url : str, optional
        If provided, use a different URL for the Python package index than the
        main PyPI server.

    use_git : bool, optional
        If `False` no git commands will be used--this effectively disables
        support for git submodules. If the ``--no-git`` option is given at the
        command line the value of this argument is overridden to `False`.

    auto_upgrade : bool, optional
        By default, when installing a package from a non-development source
        distribution ah_boostrap will try to automatically check for patch
        releases to astropy-helpers on PyPI and use the patched version over
        any bundled versions.  Setting this to `False` will disable that
        functionality. If the ``--offline`` option is given at the command line
        the value of this argument is overridden to `False`.

    offline : bool, optional
        If `False` disable all actions that require an internet connection,
        including downloading packages from the package index and fetching
        updates to any git submodule.  Defaults to `True`.
    

## use_astropy_helpers#assign:BOOTSTRAPPER {lead}
Create a new bootstrapper with the updated configuration and run it
