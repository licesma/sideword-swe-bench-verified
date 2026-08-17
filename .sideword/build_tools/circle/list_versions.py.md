---
style: plain
---

## <module>#import:json {lead}
List all available versions of the documentation

## human_readable_data_quantity#if:quantity == 0 {lead}
https://stackoverflow.com/questions/1094841/reusable-library-to-get-human-readable-version-of-file-size

## get_file_extension#if:"dev" in version/return {lead}
The 'dev' branch should be explicitly handled

## dirs {lead}
Gather data for each version directory, including symlinks

## <module>#for:src, dst in symlinks.items() {lead}
Symlinks should have same data as target

## seen {lead}
Output in order: dev, stable, decreasing other version

## <module>#for:name in NAMED_DIRS + sorted( (k for k in dirs if k[:1].isdigit()), key=parse_version, reverse=True )/if:version_num in seen/continue {lead}
symlink came first
