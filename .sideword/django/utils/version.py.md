---
style: plain
---

## PY36 {lead}
Private, stable API for detecting the Python version. PYXY means "Python X.Y
or later". So that third-party apps can use these values, each constant
should remain as long as the oldest supported Django version supports that
Python version.

## get_version {doc}
Return a PEP 440-compliant version number from VERSION.

## get_version#assign:main {lead}
Now build the two parts of the version number:
main = X.Y[.Z]
sub = .devN - for pre-alpha releases
    | {a|b|rc}N - for alpha, beta, and rc releases

## get_main_version {doc}
Return main version (X.Y[.Z]) from VERSION.

## get_complete_version {doc}

    Return a tuple of the django version. If version argument is non-empty,
    check for correctness of the tuple provided.
    

## get_git_changeset {doc}
Return a numeric identifier of the latest git changeset.

    The result is the UTC timestamp of the changeset in YYYYMMDDHHMMSS format.
    This value isn't guaranteed to be unique, but collisions are very unlikely,
    so it's sufficient for generating the development version numbers.
    

## get_git_changeset#if:'__file__' not in globals() {lead}
Repository may not be found if __file__ is undefined, e.g. in a frozen
module.

## get_version_tuple {doc}

    Return a tuple of version numbers (e.g. (1, 2, 3)) from the version
    string (e.g. '1.2.3').
    
