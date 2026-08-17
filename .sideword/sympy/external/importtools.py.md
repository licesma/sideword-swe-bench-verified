---
style: plain
---

## <module> {doc}
Tools to assist importing optional external modules.

## WARN_NOT_INSTALLED {lead}
Override these in the module to change the default warning behavior.
For example, you might set both to False before running the tests so that
warnings are not printed to the console, or set both to True for debugging.

## WARN_NOT_INSTALLED {trail}
Default is False

## WARN_OLD_VERSION {trail}
Default is True

## __sympy_debug#import:os {lead}
helper function from sympy/__init__.py
We don't just import SYMPY_DEBUG from that file because we don't want to
import all of sympy just to use this module.

## import_module#assign:warn_old_version {lead}
keyword argument overrides default, and global variable overrides
keyword argument.

## import_module#if:min_python_version {lead}
Check Python first so we don't waste time importing a module we can't use

## import_module#if:module == 'numpy' and '__pypy__' in sys.builtin_module_names {lead}
PyPy 1.6 has rudimentary NumPy support and importing it produces errors, so skip it

## import_module#try/assign:from_list {lead}
\# there's something funny about imports with matplotlib and py3k. doing
\#    from matplotlib import collections
\# gives python's stdlib collections module. explicitly re-importing
\# the module fixes this.

## import_module#if:min_module_version/if:StrictVersion(modversion) < StrictVersion(min_module_version) {lead}
NOTE: StrictVersion() is use here to make sure a comparison like
'1.11.2' < '1.6.1' doesn't fail. There is not a straight forward way
to create a unit test for this.

## import_module#if:min_module_version/if:StrictVersion(modversion) < StrictVersion(min_module_version)/if:warn_old_version/import:..core.compatibility {lead}
Attempt to create a pretty string version of the version

## import_module#if:min_module_version/if:StrictVersion(modversion) < StrictVersion(min_module_version)/if:warn_old_version/if:isinstance(min_module_version, string_types)/else/assign:verstr {lead}
Either don't know what this is.  Hopefully
it's something that has a nice str version, like an int.
