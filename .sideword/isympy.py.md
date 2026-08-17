---
style: plain
---

## <module> {lead}
XXX: Don't put a newline here, or it will add an extra line with
isympy --help
 |
 v

## main {lead}
DO NOT IMPORT SYMPY HERE! Or the setting of the sympy environment variables
by the command line will break.

## main#if:'-h' in sys.argv or '--help' in sys.argv/call:print {lead}
XXX: We can't use description=__doc__  in the OptionParser call
below because optparse line wraps it weird.  The argparse module
allows you to disable this, though.

## main#if:'-h' in sys.argv or '--help' in sys.argv/call:print/arg:__doc__ {trail}
the docstring of this module above

## main#if:'--version' in sys.argv/import:sympy {lead}
We cannot import sympy before this is run, because flags like -C and
-t set environment variables that must be set before SymPy is
imported. The only thing we need to import it for is to get the
version, which only matters with the --version flag.

## main#assign:parser {lead}
XXX: We need a more centralized place to store the version.
It is currently stored in sympy.__version__, but we can't yet
import sympy at this point.
