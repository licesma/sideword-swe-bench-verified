---
style: plain
---

## main {lead}
DO NOT IMPORT SYMPY HERE! Or the setting of the sympy environment variables
by the command line will break.

## main#if:'--version' in sys.argv/import:sympy {lead}
We cannot import sympy before this is run, because flags like -C and
-t set environment variables that must be set before SymPy is
imported. The only thing we need to import it for is to get the
version, which only matters with the --version flag.
