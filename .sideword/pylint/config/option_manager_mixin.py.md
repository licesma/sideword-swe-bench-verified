---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## _expand_default {doc}
Patch OptionParser.expand_default with custom behaviour.

    This will handle defaults to avoid overriding values in the
    configuration file.
    

## OptionsManagerMixIn {doc}
Handle configuration from both a configuration file and command line options.

## OptionsManagerMixIn.__init__#call:warnings.warn {lead}
TODO: 3.0: Remove deprecated class

## OptionsManagerMixIn.options_providers {lead}
list of registered options providers

## OptionsManagerMixIn._all_options {lead}
dictionary associating option name to checker

## OptionsManagerMixIn._maxlevel {lead}
verbosity

## OptionsManagerMixIn.cfgfile_parser {lead}
configuration file parser

## OptionsManagerMixIn.cmdline_parser {lead}
command line parser

## OptionsManagerMixIn.register_options_provider {doc}
Register an options provider.

## OptionsManagerMixIn.add_option_group#if:group_name in self._mygroups {lead}
add option group to the command line parser

## OptionsManagerMixIn.add_option_group#if:group_name in self._mygroups/else/if:group_name != "DEFAULT" and group_name not in self.cfgfile_parser._sections {lead}
add section to the config file

## OptionsManagerMixIn.add_option_group#for:opt, optdict in options {lead}
add provider's specific options

## OptionsManagerMixIn.optik_option {doc}
Get our personal option definition and return a suitable form for
        use with optik/optparse.
        

## OptionsManagerMixIn.optik_option#if:"default" in optdict {lead}
default is handled here and *must not* be given to optik if you
want the whole machinery to work

## OptionsManagerMixIn.optik_option#for:key in list(optdict.keys()) {lead}
cleanup option definition dict before giving it to optik

## OptionsManagerMixIn.cb_set_provider_option {doc}
Optik callback for option setting.

## OptionsManagerMixIn.cb_set_provider_option#if:opt.startswith("--")/assign:opt {lead}
remove -- on long option

## OptionsManagerMixIn.cb_set_provider_option#if:opt.startswith("--")/else/assign:opt {lead}
short option, get its long equivalent

## OptionsManagerMixIn.cb_set_provider_option#if:value is None {lead}
trick since we can't set action='store_true' on options

## OptionsManagerMixIn.global_set_option {doc}
Set option on the correct option provider.

## OptionsManagerMixIn.generate_config {doc}
Write a configuration file according to the current configuration
        into the given stream or stdout.
        

## OptionsManagerMixIn.load_provider_defaults {doc}
Initialize configuration using default values.

## OptionsManagerMixIn.read_config_file {doc}
Read the configuration file but do not load it (i.e. dispatching
        values to each option's provider).
        

## OptionsManagerMixIn.read_config_file#if:config_file/if:config_file.suffix == ".toml"/else/with:open(config_file, encoding="utf_8_sig") {lead}
Use this encoding in order to strip the BOM marker, if any.

## OptionsManagerMixIn.read_config_file#if:config_file/if:config_file.suffix == ".toml"/else/for:sect, values in list(parser._sections.items()) {lead}
normalize each section's title

## OptionsManagerMixIn._parse_toml {doc}
Parse and handle errors of a toml configuration file.

## OptionsManagerMixIn._parse_toml#for:section, values in sections_values.items()/if:not isinstance(values, dict) {lead}
TOML has rich types, convert values to
strings as ConfigParser expects.

## OptionsManagerMixIn._parse_toml#for:section, values in sections_values.items()/if:not isinstance(values, dict)/call:self.add_message {lead}
This class is a mixin: add_message comes from the `PyLinter` class

## OptionsManagerMixIn.load_config_file {doc}
Dispatch values previously read from a configuration file to each
        option's provider.
        

## OptionsManagerMixIn.load_configuration {doc}
Override configuration according to given parameters.

## OptionsManagerMixIn.load_command_line_configuration {doc}
Override configuration according to command line parameters.

        return additional arguments
        

## OptionsManagerMixIn.help {doc}
Return the usage string for available options.
