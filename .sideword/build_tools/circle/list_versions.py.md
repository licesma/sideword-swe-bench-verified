---
style: plain
---

## <module>#import:__future__ {lead}
List all available versions of the documentation

## <module>#try/except:ImportError/import:urllib {lead}
Python 2

## human_readable_data_quantity#if:quantity == 0 {lead}
https://stackoverflow.com/questions/1094841/reusable-library-to-get-human-readable-version-of-file-size

## dirs {lead}
Gather data for each version directory, including symlinks

## <module>#for:src, dst in symlinks.items() {lead}
Symlinks should have same data as target

## seen {lead}
Output in order: dev, stable, decreasing other version

## <module>#for:name in (NAMED_DIRS + sorted((k for k in dirs if k[:1].isdigit()), key=LooseVersion, reverse=True)/if:version_num in seen/continue {lead}
symlink came first
