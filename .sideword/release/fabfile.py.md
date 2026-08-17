---
style: plain
---

## <module> {doc}

Fab file for releasing

Please read the README in this directory.

Guide for this file
===================

Vagrant is a tool that gives us a reproducible VM, and fabric is a tool that
we use to run commands on that VM.

Each function in this file should be run as

fab vagrant func

Even those functions that do not use vagrant must be run this way, because of
the vagrant configuration at the bottom of this file.

Any function that should be made available from the command line needs to have
the @task decorator.

Save any files that should be reset between runs somewhere in the repos
directory, so that the remove_userspace() function will clear it.  It's best
to do a complete vagrant destroy before a full release, but that takes a
while, so the remove_userspace() ensures that things are mostly reset for
testing.

Do not enforce any naming conventions on the release branch. By tradition, the
name of the release branch is the same as the version being released (like
0.7.3), but this is not required. Use get_sympy_version() and
get_sympy_short_version() to get the SymPy version (the SymPy __version__
*must* be changed in sympy/release.py for this to work).


## <module>#try~1/assign:env.colorize_errors {lead}
Only works in newer versions of fabric

## <module>#try~3/import:fabvenv {lead}
https://pypi.python.org/pypi/fabric-virtualenv/

## <module>#try~3/import:fabvenv/item:virtualenv {post}
Note, according to fabvenv docs, always use an absolute path with
virtualenv().

## <module>#assign:env.use_ssh_config {lead}
Note, it's actually good practice to use absolute paths
everywhere. Otherwise, you will get surprising results if you call one
function from another, because your current working directory will be
whatever it was in the calling function, not ~.  Also, due to what should
probably be considered a bug, ~ is not treated as an absolute path. You have
to explicitly write out /home/vagrant/

## full_path_split {doc}

    Function to do a full split on a path.
    

## full_path_split#assign:rest, tail {lead}
Based on http://stackoverflow.com/a/13505966/161801

## use_venv {doc}

    Change make_virtualenv to use a given cmd

    pyversion should be '2' or '3'
    

## prepare {doc}

    Setup the VM

    This only needs to be run once.  It downloads all the necessary software,
    and a git cache. To reset this, use vagrant destroy and vagrant up.  Note,
    this may take a while to finish, depending on your internet connection
    speed.
    

## prepare_apt {doc}

    Download software from apt

    Note, on a slower internet connection, this will take a while to finish,
    because it has to download many packages, include latex and all its
    dependencies.
    

## prepare_apt#call:sudo~3 {lead}
Need 7.1.2 for Python 3.2 support

## prepare_apt#call:sudo~5 {lead}
Be sure to use the Python 2 pip

## prepare_apt#call:sudo~6 {lead}
Needed to build the docs

## prepare_apt#call:sudo~7 {lead}
Our Ubuntu is too old to include Python 3.3

## remove_userspace {doc}

    Deletes (!) the SymPy changes. Use with great care.

    This should be run between runs to reset everything.
    

## checkout_cache {doc}

    Checkout a cache of SymPy

    This should only be run once. The cache is use as a --reference for git
    clone.  This makes deleting and recreating the SymPy a la
    remove_userspace() and gitrepos() and clone very fast.
    

## gitrepos {doc}

    Clone the repo

    fab vagrant prepare (namely, checkout_cache()) must be run first. By
    default, the branch checked out is the same one as the one checked out
    locally. The master branch is not allowed--use a release branch (see the
    README). No naming convention is put on the release branch.

    To test the release, create a branch in your fork, and set the fork
    option.
    

## gitrepos#if:not branch/assign:branch {lead}
Use the current branch (of this git repo, not the one in Vagrant)

## get_sympy_version {doc}

    Get the full version of SymPy being released (like 0.7.3.rc1)
    

## get_sympy_short_version {doc}

    Get the short version of SymPy being released, not including any rc tags
    (like 0.7.3)
    

## get_sympy_short_version#return/arg:non_rc_parts {trail}
Remove any rc tags

## test_sympy {doc}

    Run the SymPy test suite
    

## test_tarball {doc}

    Test that the tarball can be unpacked and installed, and that sympy
    imports in the install.
    

## test_tarball#if:release not in {'2', '3'} {trail}
TODO: Add win32

## release {doc}

    Perform all the steps required for the release, except uploading

    In particular, it builds all the release files, and puts them in the
    release/ directory in the same directory as this one.  At the end, it
    prints some things that need to be pasted into various places as part of
    the release.

    To test the release, push a branch to your fork on GitHub and set the fork
    option to your username.
    

## release#call:local {lead}
This has to be run locally because it itself uses fabric. I split it out
into a separate script so that it can be used without vagrant.

## source_tarball {doc}

    Build the source tarball
    

## build_docs {doc}

    Build the html and pdf docs
    

## copy_release_files {doc}

    Move the release files from the VM to release/ locally
    

## show_files {doc}

    Show the contents of a tarball.

    The current options for file are

    source: The source tarball
    win: The Python 2 Windows installer (Not yet implemented!)
    html: The html docs zip

    Note, this runs locally, not in vagrant.
    

## show_files#if:file == 'source' {lead}
TODO: Test the unarchived name. See
https://github.com/sympy/sympy/issues/7087.

## show_files#if:file == 'source'/elif:file == 'win'/raise:NotImplementedError {lead}
TODO: Windows

## git_whitelist {lead~1}
If a file does not end up in the tarball that should, add it to setup.py if
it is Python, or MANIFEST.in if it is not.  (There is a command at the top
of setup.py to gather all the things that should be there).

## git_whitelist {lead~2}
TODO: Also check that this whitelist isn't growning out of date from files
removed from git.

## git_whitelist {lead~3}
TODO: Address the "why?" comments below.

## git_whitelist {lead~4}
Files that are in git that should not be in the tarball

## git_whitelist#item:'.gitattributes' {lead}
Git specific dotfiles

## git_whitelist#item:'.travis.yml' {lead}
Travis

## git_whitelist#item:'CODE_OF_CONDUCT.md' {lead}
Code of conduct

## git_whitelist#item:'bin/adapt_paths.py' {lead}
Nothing from bin/ should be shipped unless we intend to install it. Most
of this stuff is for development anyway. To run the tests from the
tarball, use setup.py test, or import sympy and run sympy.test() or
sympy.doctest().

## git_whitelist#item:'examples/advanced/identitysearch_example.ipynb' {lead}
The notebooks are not ready for shipping yet. They need to be cleaned
up, and preferrably doctested.  See also
https://github.com/sympy/sympy/issues/6039.

## git_whitelist#item:'release/.gitignore' {lead}
This stuff :)

## git_whitelist#item:'setupegg.py' {lead}
This is just a distribute version of setup.py. Used mainly for setup.py
develop, which we don't care about in the release tarball

## git_whitelist#item:'tox.ini.sample' {lead}
Example on how to use tox to test Sympy. For development.

## tarball_whitelist {lead}
Files that should be in the tarball should not be in git

## tarball_whitelist#item:"PKG-INFO" {lead}
Generated by setup.py. Contains metadata for PyPI.

## tarball_whitelist#item:'setup.cfg' {lead}
Generated by setuptools. More metadata.

## compare_tar_against_git {doc}

    Compare the contents of the tarball against git ls-files
    

## compare_tar_against_git#for:file in tar_output_orig/assign:split_path {lead}
The tar files are like sympy-0.7.3/sympy/__init__.py, and the git
files are like sympy/__init__.py.

## compare_tar_against_git#for:file in tar_output_orig/if:split_path[-1]/call:tar_output.add {lead}
Exclude directories, as git ls-files does not include them

## compare_tar_against_git#assign:fail {lead}
print tar_output
print git_lsfiles

## md5 {doc}

    Print the md5 sums of the release files
    

## md5#assign:out~2 {lead}
Remove the release/ part for printing. Useful for copy-pasting into the
release notes.

## size {doc}

    Print the sizes of the release files
    

## table {doc}

    Make an html table of the downloads.

    This is for pasting into the GitHub releases page. See GitHub_release().
    

## table#assign:tarball_formatter_dict {lead}
TODO: Add the file size

## table.tag#decorator:contextmanager {lead}
http://docs.python.org/2/library/contextlib.html#contextlib.contextmanager. Not
recommended as a real way to generate html, but it works better than
anything else I've tried.

## get_tarball_name {doc}

    Get the name of a tarball

    file should be one of

    source-orig:       The original name of the source tarball
    source-orig-notar: The name of the untarred directory
    source:            The source tarball (after renaming)
    win32-orig:        The original name of the win32 installer
    win32:             The name of the win32 installer (after renaming)
    html:              The name of the html zip
    html-nozip:        The name of the html, without ".zip"
    pdf-orig:          The original name of the pdf file
    pdf:               The name of the pdf file (after renaming)
    

## get_tarball_name#if:file in {'source-orig', 'source'}/elif:file in {'html', 'pdf', 'html-nozip'}/if:file == 'html-nozip'/assign:file {lead}
zip files keep the name of the original zipped directory. See
https://github.com/sympy/sympy/issues/7087.

## tarball_formatter {lead}
This has to be a function, because you cannot call any function here at
import time (before the vagrant() function is run).

## get_previous_version_tag {doc}

    Get the version of the previous release
    

## get_previous_version_tag#returns {post}
We try, probably too hard, to portably get the number of the previous
release of SymPy. Our strategy is to look at the git tags.  The
following assumptions are made about the git tags:

## get_previous_version_tag#assign:shortversion {lead}
- The only tags are for releases
- The tags are given the consistent naming:
   sympy-major.minor.micro[.rcnumber]
   (e.g., sympy-0.7.2 or sympy-0.7.2.rc1)
In particular, it goes back in the tag history and finds the most recent
tag that doesn't contain the current short version number as a substring.

## get_previous_version_tag#with:cd("/home/vagrant/repos/sympy")/while:True/if:shortversion in curtag/assign:parents {lead}
If the tagged commit is a merge commit, we cannot be sure
that it will go back in the right direction. This almost
never happens, so just error

## get_previous_version_tag#with:cd("/home/vagrant/repos/sympy")/while:True/if:shortversion in curtag/assert:len(parents) == 2 {lead}
rev-list prints the current commit and then all its parents
If the tagged commit *is* a merge commit, just comment this
out, and make sure `fab vagrant get_previous_version_tag` is correct

## get_previous_version_tag#with:cd("/home/vagrant/repos/sympy")/while:True/if:shortversion in curtag/assign:curcommit {trail}
The parent of the tagged commit

## get_authors {doc}

    Get the list of authors since the previous release

    Returns the list in alphabetical order by last name.  Authors who
    contributed for the first time for this release will have a star appended
    to the end of their names.

    Note: it's a good idea to use ./bin/mailmap_update.py (from the base sympy
    directory) to make AUTHORS and .mailmap up-to-date first before using
    this. fab vagrant release does this automatically.
    

## get_authors.lastnamekey {doc}

        Sort key to sort by last name

        Note, we decided to sort based on the last name, because that way is
        fair. We used to sort by commit count or line number count, but that
        bumps up people who made lots of maintenance changes like updating
        mpmath or moving some files around.
        

## get_authors.lastnamekey#param:name {post}
Note, this will do the wrong thing for people who have multi-word
last names, but there are also people with middle initials. I don't
know of a perfect way to handle everyone. Feel free to fix up the
list by hand.

## get_authors.lastnamekey#assign:text {lead}
Note, you must call unicode() *before* lower, or else it won't
lowercase non-ASCII characters like Č -> č

## get_authors.lastnamekey#return {lead}
Convert things like Čertík to Certik

## print_authors {doc}

    Print authors text to put at the bottom of the release notes
    

## check_tag_exists {doc}

    Check if the tag for this release has been uploaded yet.
    

## update_websites#decorator:task {lead}
------------------------------------------------
Updating websites

## update_websites {doc}

    Update various websites owned by SymPy.

    So far, supports the docs and sympy.org
    

## get_location {doc}

    Read/save a location from the configuration file.
    

## update_docs {doc}

    Update the docs hosted at docs.sympy.org
    

## update_docs#call:local~1 {lead}
Check that the docs directory is clean

## update_docs#assign:current_version {lead}
See the README of the docs repo. We have to remove the old redirects,
move in the new docs, and create redirects.

## update_sympy_org {doc}

    Update sympy.org

    This just means adding an entry to the news section.
    

## update_sympy_org#call:local~1 {lead}
Check that the website directory is clean

## update_sympy_org#with:open(os.path.join(website_location, "templates", "index.html"), 'r')/try {lead}
We could try to use some html parser, but this way is easier

## update_sympy_org#with:open(os.path.join(website_location, "templates", "index.html"), 'r')/call:lines.insert/arg:news + 2 {trail}
There is a <p> after the news line. Put it

## update_sympy_org#with:open(os.path.join(website_location, "templates", "index.html"), 'r')/call:lines.insert/arg:r""" <span class="date">{{ datetime(""" + release_year + """, """ + release_month + """, """ + release_day + """) }}</span> {% trans v='""" + version + """' %}Version {{ v }} released{% endtrans %} (<a href="https://github.com/sympy/sympy/wiki/Release-Notes-for-""" + version + """">{% trans %}changes{% endtrans %}</a>)<br/> </p><p>""" {lead}
after that.

## upload#decorator:task {lead}
------------------------------------------------
Uploading

## upload {doc}

    Upload the files everywhere (PyPI and GitHub)

    

## distutils_check {doc}

    Runs setup.py check
    

## pypi_register {doc}

    Register a release with PyPI

    This should only be done for the final release. You need PyPI
    authentication to do this.
    

## pypi_upload {doc}

    Upload files to PyPI. You will need to enter a password.
    

## test_pypi {doc}

    Test that the sympy can be pip installed, and that sympy imports in the
    install.
    

## test_pypi#param:release {post}
This function is similar to test_tarball()

## test_pypi#if:release not in {'2', '3'} {trail}
TODO: Add win32

## GitHub_release_text {doc}

    Generate text to put in the GitHub release Markdown box
    

## GitHub_release {doc}

    Upload the release files to GitHub.

    The tag must be pushed up first. You can test on another repo by changing
    user and repo.
    

## GitHub_release#if:not check_tag_exists() {lead}
If the tag in question is not pushed up yet, then GitHub will just
create it off of master automatically, which is not what we want.  We
could make it create it off the release branch, but even then, we would
not be sure that the correct commit is tagged.  So we require that the
tag exist first.

## GitHub_release#assign:post {lead}
See http://developer.github.com/v3/repos/releases/#create-a-release
First, create the release

## GitHub_release#for:key in descriptions {lead}
Then, upload all the files to it.

## GitHub_release#for:key in descriptions {post}
TODO: download the files and check that they have the right md5 sum

## GitHub_check_authentication {doc}

    Checks that username & password is valid.
    

## URLs {doc}

    This class contains URLs and templates which used in requests to GitHub API
    

## URLs.__init__ {doc}
Generates all URLs and templates

## query_GitHub {doc}

    Query GitHub API.

    In case of a multipage result, DOES NOT query the next page.

    

## vagrant#decorator:task {lead}
------------------------------------------------
Vagrant related configuration

## vagrant {doc}

    Run commands using vagrant
    

## vagrant#assign:env.user {lead}
change from the default user to 'vagrant'

## vagrant#assign:env.hosts {lead}
connect to the port-forwarded ssh

## vagrant#assign:env.key_filename {lead}
use vagrant ssh key

## vagrant#assign:env.forward_agent {lead}
Forward the agent if specified:

## get_vagrant_config {doc}

    Parses vagrant configuration and returns it as dict of ssh parameters
    and their values
    

## restart_network {doc}

    Do this if the VM won't connect to the internet.
    

## uname#decorator:task {lead}
---------------------------------------
Just a simple testing command:

## uname {doc}

    Get the uname in Vagrant. Useful for testing that Vagrant works.
    
