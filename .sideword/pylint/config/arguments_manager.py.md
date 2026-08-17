---
style: sphinx
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## <module> {doc}
Arguments manager class used to handle command-line arguments and options.

## _ArgumentsManager {doc}
Arguments manager class used to handle command-line arguments and options.

## _ArgumentsManager.__init__#with:warnings.catch_warnings() {lead}
TODO: 3.0: Remove deprecated attributes introduced to keep API
parity with optparse. Until '_maxlevel'

## _ArgumentsManager._options_providers {lead}
list of registered options providers

## _ArgumentsManager._all_options {lead}
dictionary associating option name to checker

## _ArgumentsManager._maxlevel {lead}
verbosity

## _ArgumentsManager.config~1 {doc}
Namespace for all options.

## _ArgumentsManager.options_providers~1#call:warnings.warn {lead}
TODO: 3.0: Remove deprecated attribute.

## _ArgumentsManager._register_options_provider {doc}
Register an options provider and load its defaults.

## _ArgumentsManager._register_options_provider#for:opt, optdict in provider.options/if:provider.name != MAIN_CHECKER_NAME and provider.__doc__ {lead}
We exclude master since its docstring comes from PyLinter

## _ArgumentsManager._add_arguments_to_parser {doc}
Add an argument to the correct argument section/group.

## _ArgumentsManager._add_parser_option {doc}
Add an argument.

## _ArgumentsManager._add_parser_option#if:isinstance(argument, _StoreArgument)/elif:isinstance(argument, _StoreOldNamesArgument)/assert:argument.kwargs["old_names"] {lead}
We add the old name as hidden option to make it's default value gets loaded when
argparse initializes all options from the checker

## _ArgumentsManager._load_default_argument_values {doc}
Loads the default values of all registered options.

## _ArgumentsManager._parse_configuration_file {doc}
Parse the arguments found in a configuration file into the namespace.

## _ArgumentsManager._parse_command_line_configuration {doc}
Parse the arguments found on the command line into the namespace.

## _ArgumentsManager.reset_parsers {doc}
DEPRECATED.

## _ArgumentsManager.cfgfile_parser {lead}
configuration file parser

## _ArgumentsManager.cmdline_parser {lead}
command line parser

## _ArgumentsManager.register_options_provider {doc}
DEPRECATED: Register an options provider.

## _ArgumentsManager.add_option_group {doc}
DEPRECATED.

## _ArgumentsManager.add_option_group#if:group_name in self._mygroups {lead}
add option group to the command line parser

## _ArgumentsManager.add_option_group#if:group_name in self._mygroups/else/if:group_name != "DEFAULT" and group_name not in self.cfgfile_parser._sections {lead}
add section to the config file

## _ArgumentsManager.add_option_group#for:opt, optdict in options {lead}
add provider's specific options

## _ArgumentsManager.add_optik_option {doc}
DEPRECATED.

## _ArgumentsManager.optik_option {doc}
DEPRECATED: Get our personal option definition and return a suitable form for
        use with optik/optparse.
        

## _ArgumentsManager.optik_option#if:"default" in optdict {lead}
default is handled here and *must not* be given to optik if you
want the whole machinery to work

## _ArgumentsManager.optik_option#for:key in list(optdict.keys()) {lead}
cleanup option definition dict before giving it to optik

## _ArgumentsManager.generate_config {doc}
DEPRECATED: Write a configuration file according to the current configuration
        into the given stream or stdout.
        

## _ArgumentsManager.load_provider_defaults {doc}
DEPRECATED: Initialize configuration using default values.

## _ArgumentsManager.read_config_file {doc}
DEPRECATED: Read the configuration file but do not load it (i.e. dispatching
        values to each option's provider).

        :raises OSError: When the specified config file doesn't exist
        

## _ArgumentsManager.read_config_file#if:config_file.suffix == ".toml"/else/with:open(config_file, encoding="utf_8_sig") {lead}
Use this encoding in order to strip the BOM marker, if any.

## _ArgumentsManager.read_config_file#if:config_file.suffix == ".toml"/else/for:sect, values in list(parser._sections.items()) {lead}
normalize each section's title

## _ArgumentsManager._parse_toml {doc}
DEPRECATED: Parse and handle errors of a toml configuration file.

        TODO: 3.0: Remove deprecated method.
        

## _ArgumentsManager._parse_toml#for:section, values in sections_values.items()/if:not isinstance(values, dict) {lead}
TOML has rich types, convert values to
strings as ConfigParser expects.

## _ArgumentsManager.load_config_file {doc}
DEPRECATED: Dispatch values previously read from a configuration file to each
        option's provider.
        

## _ArgumentsManager.load_configuration {doc}
DEPRECATED: Override configuration according to given parameters.

## _ArgumentsManager.load_command_line_configuration {doc}
DEPRECATED: Override configuration according to command line parameters.

        return additional arguments
        

## _ArgumentsManager.help {doc}
Return the usage string based on the available options.

## _ArgumentsManager.cb_set_provider_option {doc}
DEPRECATED: Optik callback for option setting.

## _ArgumentsManager.cb_set_provider_option#call:warnings.warn {lead}
TODO: 3.0: Remove deprecated method.

## _ArgumentsManager.cb_set_provider_option#if:opt.startswith("--")/assign:opt {lead}
remove -- on long option

## _ArgumentsManager.cb_set_provider_option#if:opt.startswith("--")/else/assign:opt {lead}
short option, get its long equivalent

## _ArgumentsManager.cb_set_provider_option#if:value is None {lead}
trick since we can't set action='store_true' on options

## _ArgumentsManager.global_set_option {doc}
DEPRECATED: Set option on the correct option provider.

## _ArgumentsManager.global_set_option#call:warnings.warn {lead}
TODO: 3.0: Remove deprecated method.

## _ArgumentsManager._generate_config_file {doc}
Write a configuration file according to the current configuration into stdout.

## _ArgumentsManager._generate_config_file#for:group in sorted( self._arg_parser._action_groups, key=lambda x: (x.title != "Master", x.title), )/if:group.title == "options" {lead}
Skip the options section with the --help option

## _ArgumentsManager._generate_config_file#for:group in sorted( self._arg_parser._action_groups, key=lambda x: (x.title != "Master", x.title), )/if:not group._group_actions {lead}
Skip sections without options such as "positional arguments"

## _ArgumentsManager._generate_config_file#for:group in sorted( self._arg_parser._action_groups, key=lambda x: (x.title != "Master", x.title), )/for:action in sorted( group._group_actions, key=lambda x: x.option_strings[0][2:] )/try {lead}
We skip old name options that don't have their own optdict

## _ArgumentsManager._generate_config_file#for:group in sorted( self._arg_parser._action_groups, key=lambda x: (x.title != "Master", x.title), )/for:action in sorted( group._group_actions, key=lambda x: x.option_strings[0][2:] )/assign:help_msg {lead}
Add help comment

## _ArgumentsManager._generate_config_file#for:group in sorted( self._arg_parser._action_groups, key=lambda x: (x.title != "Master", x.title), )/for:action in sorted( group._group_actions, key=lambda x: x.option_strings[0][2:] )/assign:value {lead}
Get current value of option

## _ArgumentsManager._generate_config_file#for:group in sorted( self._arg_parser._action_groups, key=lambda x: (x.title != "Master", x.title), )/for:action in sorted( group._group_actions, key=lambda x: x.option_strings[0][2:] )/if:not value {lead}
Create a comment if the option has no value

## _ArgumentsManager._generate_config_file#for:group in sorted( self._arg_parser._action_groups, key=lambda x: (x.title != "Master", x.title), )/for:action in sorted( group._group_actions, key=lambda x: x.option_strings[0][2:] )/if:isinstance(value, re.Pattern) {lead}
Tomlkit doesn't support regular expressions

## _ArgumentsManager._generate_config_file#for:group in sorted( self._arg_parser._action_groups, key=lambda x: (x.title != "Master", x.title), )/for:action in sorted( group._group_actions, key=lambda x: x.option_strings[0][2:] )/call:group_table.add~1 {lead}
Add to table

## _ArgumentsManager._generate_config_file#call:tomllib.loads {lead}
Make sure the string we produce is valid toml and can be parsed

## _ArgumentsManager.set_option {doc}
Set an option on the namespace object.

## _ArgumentsManager.set_option#if:action != "default_value" {lead}
TODO: 3.0: Remove deprecated arguments.
