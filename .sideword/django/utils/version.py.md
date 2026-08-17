---
style: plain
---

## get_version {doc}
Returns a PEP 440-compliant version number from VERSION.

## get_version#assign:main {lead}
Now build the two parts of the version number:
main = X.Y[.Z]
sub = .devN - for pre-alpha releases
    | {a|b|rc}N - for alpha, beta, and rc releases

## get_main_version {doc}
Returns main version (X.Y[.Z]) from VERSION.

## get_complete_version {doc}
Returns a tuple of the django version. If version argument is non-empty,
    then checks for correctness of the tuple provided.
    

## get_git_changeset {doc}
Returns a numeric identifier of the latest git changeset.

    The result is the UTC timestamp of the changeset in YYYYMMDDHHMMSS format.
    This value isn't guaranteed to be unique, but collisions are very unlikely,
    so it's sufficient for generating the development version numbers.
    
