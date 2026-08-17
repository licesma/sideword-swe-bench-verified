---
style: plain
---

## <module> {doc}
Version info, help messages, tracing configuration.

## HelpAction {doc}
An argparse Action that will raise an exception in order to skip the
    rest of the argument parsing when --help is passed.

    This prevents argparse from quitting due to missing required arguments
    when any are defined, for example by ``pytest_addoption``.
    This is similar to the way that the builtin argparse --help option is
    implemented by raising SystemExit.
    

## HelpAction.__call__#if:getattr(parser._parser, "after_preparse", False) {lead}
We should only skip the rest of the parsing after preparse is done.

## pytest_cmdline_parse#if:config.option.debug/assign:path {lead}
--debug | --debug <file.log> was provided.

## showhelp#assign:columns {trail}
costly call

## showhelp#assign:indent_len {trail}
based on argparse's max_help_position=24

## showhelp#for:name in config._parser._ininames/if:spec_len > (indent_len - 3)/call:tw.line {lead}
Display help starting at a new line.

## showhelp#for:name in config._parser._ininames/if:spec_len > (indent_len - 3)/else/call:tw.write {lead}
Display help starting after the spec, following lines indented.
