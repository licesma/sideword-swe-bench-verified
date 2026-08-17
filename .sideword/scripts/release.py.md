---
style: plain
---

## <module> {doc}
Invoke development tasks.

## announce {doc}
Generates a new release announcement entry in the docs.

## announce#assign:stdout~1 {lead}
Get our list of authors

## announce#assign:index_path {lead}
Update index with the new release entry

## regen {doc}
Call regendoc tool to update examples and pytest output in the docs.

## fix_formatting {doc}
Runs pre-commit in all files to ensure they are formatted correctly

## check_links {doc}
Runs sphinx-build to check links

## pre_release {doc}
Generates new docs, release announcements and creates a local tag.
