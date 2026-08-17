---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## _config_initialization {doc}
Parse all available options, read config files and command line arguments and
    set options accordingly.
    

## _config_initialization#call:linter.set_current_module~1 {lead}
Set the current module to the configuration file
to allow raising messages on the configuration file.

## _config_initialization#assign:config_file_parser {lead}
Read the configuration file

## _config_initialization#if:"init-hook" in config_data {lead}
Run init hook, if present, before loading plugins

## _config_initialization#if:"load-plugins" in config_data {lead}
Load plugins if specified in the config file

## _config_initialization#try~2 {lead}
First we parse any options from a configuration file

## _config_initialization#if:reporter {lead}
Then, if a custom reporter is provided as argument, it may be overridden
by file parameters, so we re-set it here. We do this before command line
parsing, so it's still overridable by command line options

## _config_initialization#call:linter.set_current_module~2 {lead}
Set the current module to the command line
to allow raising messages on it

## _config_initialization#assign:parsed_args_list {lead}
Now we parse any options from the command line, so they can override
the configuration file

## _config_initialization#assign:unrecognized_options {lead}
Check if there are any options that we do not recognize

## _config_initialization#call:linter.set_current_module~3 {lead}
Set the current module to configuration as we don't know where
the --load-plugins key is coming from

## _config_initialization#call:linter.load_plugin_configuration {lead}
We have loaded configuration from config file and command line. Now, we can
load plugin specific configuration.

## _config_initialization#if:not parsed_args_list {lead}
parsed_args_list should now only be a list of files/directories to lint.
All other options have been removed from the list.

## _config_initialization#call:linter.enable_fail_on_messages {lead}
Now that plugins are loaded, get list of all fail_on messages, and enable them
