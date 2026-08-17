---
style: plain
---

## <module>#import:glob {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## handle_options.store_list {lead}
This is a callback--less trouble than actually adding a new action type

## handle_options.store_list#if:value and value[0] == '@' {lead}
Accept either a comma-separated list or a filename (starting with @)
containing a value on each line

## handle_options#if:len(args) != 2 {lead}
Determine which filenames to compare

## setup_logging.LevelFilter {doc}
Log only messages matching the specified level.

## setup_logging#if:outfile is not None/else/call:output_handler.addFilter {lead}
File output logs all messages, but stdout logs only INFO messages
(since errors are already logged to stderr)

## match_files#if:os.path.isfile(paths[0]) and os.path.isfile(paths[1])/return {lead}
shortcut if both paths are files

## main#if:opts.exact_comparisons/assign:opts.ignore_keywords {lead}
override the options so that each is the most restrictive

## main#try/for:a, b in files/assign:diff {lead}
TODO: pass in any additional arguments here too

## main#try/finally/for:handler in log.handlers {lead}
Close the file if used for the logging output, and remove handlers to
avoid having them multiple times for unit tests.
