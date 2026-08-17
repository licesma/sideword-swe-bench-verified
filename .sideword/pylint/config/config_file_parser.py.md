---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## <module> {doc}
Configuration file parser class.

## _ConfigurationFileParser {doc}
Class to parse various formats of configuration files.

## _ConfigurationFileParser._parse_ini_file {doc}
Parse and handle errors of a ini configuration file.

## _ConfigurationFileParser._parse_ini_file#with:open(file_path, encoding="utf_8_sig") {lead}
Use this encoding in order to strip the BOM marker, if any.

## _ConfigurationFileParser._parse_ini_file#for:section in parser.sections()/if:"setup.cfg" in str(file_path) and not section.startswith("pylint")/if:section.lower() == "master"/call:warnings.warn {lead}
TODO: 3.0: Remove deprecated handling of master, only allow 'pylint.' sections

## _ConfigurationFileParser._parse_toml_file {doc}
Parse and handle errors of a toml configuration file.

## _ConfigurationFileParser.parse_config_file {doc}
Parse a config file and return str-str pairs.
