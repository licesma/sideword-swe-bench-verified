---
style: plain
---

## <module> {lead}

This Python file contains utility scripts to manage Django translations.
It has to be run inside the django git root directory.

The following commands are available:

* update_catalogs: check for new strings in core and contrib catalogs, and
                   output how much strings are new/changed.

* lang_stats: output statistics for each catalog/language combination

* fetch: fetch translations from transifex.com

Each command support the --languages and --resources options to limit their
operation to the specified language or resource. For example, to get stats
for Spanish in contrib.admin, run:

 $ python scripts/manage_translations.py lang_stats --language=es --resources=admin

## _get_locale_dirs {doc}

    Return a tuple (contrib name, absolute path) for all locale directories,
    optionally including the django core catalog.
    If resources list is not None, filter directories matching resources content.
    

## _get_locale_dirs#for:contrib_name in os.listdir(contrib_dir) {lead}
Collect all locale directories

## _get_locale_dirs#if:resources is not None {lead}
Filter by resources, if any

## _tx_resource_for_name {doc}
 Return the Transifex resource name 

## _check_diff {doc}

    Output the approximate number of changed/added strings in the en catalog.
    

## update_catalogs {doc}

    Update the en/LC_MESSAGES/django.po (main and contrib) files with
    new/updated translatable strings.
    

## update_catalogs#call:_check_diff {lead}
Output changed stats

## lang_stats {doc}

    Output language statistics of committed translation files for each
    Django catalog.
    If resources is provided, it should be a list of translation resource to
    limit the output (e.g. ['core', 'gis']).
    

## lang_stats#for:name, dir_ in locale_dirs/for:lang in langs/assign:po_path {lead}
TODO: merge first with the latest en catalog

## lang_stats#for:name, dir_ in locale_dirs/for:lang in langs/if:p.returncode == 0/call:print {lead}
msgfmt output stats on stderr

## fetch {doc}

    Fetch translations from Transifex, wrap long lines, generate mo files.
    

## fetch#for:name, dir_ in locale_dirs/if:languages is None {lead}
Transifex pull

## fetch#for:name, dir_ in locale_dirs/for:lang in target_langs {lead}
msgcat to wrap lines and msgfmt for compilation of .mo file
