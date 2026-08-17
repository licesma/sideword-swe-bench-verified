---
style: plain
---

## <module> {doc}

A tool to help keep .mailmap and AUTHORS up-to-date.

See also bin/authors_update.py


## authors_skip {lead}
People who don't want to be listed in AUTHORS

## <module>#for:name in sorted(set(authors) - set(git_people))/if:name.startswith("*")/assign:predate_git {lead}
People who are in AUTHORS but predate git

## authors_count {lead}
+ 1 because the last newline is stripped by strip()
