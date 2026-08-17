---
style: plain
---

## <module> {doc}
 version info, help messages, tracing configuration.  

## HelpAction {doc}
This is an argparse Action that will raise an exception in
    order to skip the rest of the argument parsing when --help is passed.
    This prevents argparse from quitting due to missing required arguments
    when any are defined, for example by ``pytest_addoption``.
    This is similar to the way that the builtin argparse --help option is
    implemented by raising SystemExit.
    

## HelpAction.__call__#if:getattr(parser._parser, "after_preparse", False) {lead}
We should only skip the rest of the parsing after preparse is done

## showhelp#assign:columns {trail}
costly call
