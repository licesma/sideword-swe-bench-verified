---
style: plain
---

## _parse_ini_config {doc}
Parse the given generic '.ini' file using legacy IniConfig parser, returning
    the parsed object.

    Raise UsageError if the file cannot be parsed.
    

## load_config_dict_from_file {doc}
Load pytest configuration from the given file path, if supported.

    Return None if the file does not contain valid pytest configuration.
    

## load_config_dict_from_file#if:filepath.suffix == ".ini" {lead}
Configuration from ini files are obtained from the [pytest] section, if present.

## load_config_dict_from_file#if:filepath.suffix == ".ini"/if:"pytest" in iniconfig/else/if:filepath.name == "pytest.ini" {lead}
"pytest.ini" files are always the source of configuration, even if empty.

## load_config_dict_from_file#if:filepath.suffix == ".ini"/elif:filepath.suffix == ".cfg" {lead}
'.cfg' files are considered if they contain a "[tool:pytest]" section.

## load_config_dict_from_file#if:filepath.suffix == ".ini"/elif:filepath.suffix == ".cfg"/if:"tool:pytest" in iniconfig.sections/elif:"pytest" in iniconfig.sections/call:fail {lead}
If a setup.cfg contains a "[pytest]" section, we raise a failure to indicate users that
plain "[pytest]" sections in setup.cfg files is no longer supported (#3086).

## load_config_dict_from_file#if:filepath.suffix == ".ini"/elif:filepath.suffix == ".toml" {lead}
'.toml' files are considered if they contain a [tool.pytest.ini_options] table.

## load_config_dict_from_file.make_scalar {lead}
TOML supports richer data types than ini files (strings, arrays, floats, ints, etc),
however we need to convert all scalar values to str for compatibility with the rest
of the configuration system, which expects strings only.

## locate_config {doc}
Search in the list of arguments for a valid ini-file for pytest,
    and return a tuple of (rootdir, inifile, cfg-dict).

## get_dirs_from_args.safe_exists#try {lead}
This can throw on paths that contain characters unrepresentable at the OS level,
or with invalid syntax on Windows (https://bugs.python.org/issue35306)

## get_dirs_from_args#assign:possible_paths {lead}
These look like paths but may not exist
