---
style: plain
---

## main {doc}

    WARNING: If push is given as --push then this will push the release to
    github.
    

## _GitHub_release {doc}

    Upload the release files to GitHub.

    The tag must be pushed up first. You can test on another repo by changing
    user and repo.
    

## _GitHub_release#if:not check_tag_exists(version) {lead}
If the tag in question is not pushed up yet, then GitHub will just
create it off of master automatically, which is not what we want.  We
could make it create it off the release branch, but even then, we would
not be sure that the correct commit is tagged.  So we require that the
tag exist first.

## _GitHub_release#assign:post {lead}
See https://developer.github.com/v3/repos/releases/#create-a-release
First, create the release

## _GitHub_release#for:key in descriptions {lead}
Then, upload all the files to it.

## _GitHub_release#for:key in descriptions {post}
TODO: download the files and check that they have the right sha256 sum

## GitHub_release_text {doc}

    Generate text to put in the GitHub release Markdown box
    

## get_sympy_short_version {doc}

    Get the short version of SymPy being released, not including any rc tags
    (like 0.7.3)
    

## get_sympy_short_version#if:not parts[-1].isdigit() {lead}
Remove rc tags
Handle both 1.0.rc1 and 1.1rc1

## URLs {doc}

    This class contains URLs and templates which used in requests to GitHub API
    

## URLs.__init__ {doc}
Generates all URLs and templates

## run {doc}

    Run command in subprocess and get lines of output
    

## check_tag_exists {doc}

    Check if the tag for this release has been uploaded yet.
    

## GitHub_check_authentication {doc}

    Checks that username & password is valid.
    

## query_GitHub {doc}

    Query GitHub API.

    In case of a multipage result, DOES NOT query the next page.

    

## table {doc}

    Make an html table of the downloads.

    This is for pasting into the GitHub releases page. See GitHub_release().
    

## table.tag#decorator:contextmanager {lead}
https://docs.python.org/2/library/contextlib.html#contextlib.contextmanager. Not
recommended as a real way to generate html, but it works better than
anything else I've tried.

## _size {doc}

    Print the sizes of the release files. Run locally.
    

## _sha256#if:local/else/raise:ValueError {post}
out = run(*(['shasum', '-a', '256', '/root/release/*']))

## _sha256#assign:out~1 {lead}
Remove the release/ part for printing. Useful for copy-pasting into the
release notes.

## get_tarball_name {doc}

    Get the name of a tarball

    file should be one of

    source-orig:       The original name of the source tarball
    source-orig-notar: The name of the untarred directory
    source:            The source tarball (after renaming)
    wheel:             The wheel
    html:              The name of the html zip
    html-nozip:        The name of the html, without ".zip"
    pdf-orig:          The original name of the pdf file
    pdf:               The name of the pdf file (after renaming)
    

## get_tarball_name#if:file in {'source-orig', 'source'}/elif:file in {'html', 'pdf', 'html-nozip'}/if:file == 'html-nozip'/assign:file {lead}
zip files keep the name of the original zipped directory. See
https://github.com/sympy/sympy/issues/7087.

## release_files {doc}

    Returns the list of local release files
    

## _tarball_format {lead}
Have to make this lazy so that version can be defined.
