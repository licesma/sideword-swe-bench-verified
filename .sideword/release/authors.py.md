---
style: plain
---

## main {doc}

    Print authors text to put at the bottom of the release notes
    

## main#with:open(outdir / 'authors.txt', 'w') {lead}
Output to file and to screen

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

## get_authors.lastnamekey#return {lead}
Convert things like Čertík to Certik

## get_authors#assign:old_release_tag {lead}
The get_previous_version function can be flakey so we require the
previous version to be provided explicitly by the caller.

old_release_tag = get_previous_version_tag(version)

## get_previous_version_tag {doc}

    Get the version of the previous release
    

## get_previous_version_tag#param:version {post}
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

## get_previous_version_tag#while:True/if:shortversion in curtag/assign:cmdline {lead}
If the tagged commit is a merge commit, we cannot be sure
that it will go back in the right direction. This almost
never happens, so just error

## get_previous_version_tag#while:True/if:shortversion in curtag/assign:curcommit {lead}
rev-list prints the current commit and then all its parents
If the tagged commit *is* a merge commit, just comment this
out, and manually make sure `get_previous_version_tag` is correct
assert len(parents) == 2, curtag

## get_previous_version_tag#while:True/if:shortversion in curtag/assign:curcommit {trail}
The parent of the tagged commit

## get_sympy_short_version {doc}

    Get the short version of SymPy being released, not including any rc tags
    (like 0.7.3)
    

## get_sympy_short_version#if:not parts[-1].isdigit() {lead}
Remove rc tags
Handle both 1.0.rc1 and 1.1rc1
