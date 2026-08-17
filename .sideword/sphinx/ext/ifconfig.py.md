---
style: plain
---

## <module> {doc}
Provides the ``ifconfig`` directive.

The ``ifconfig`` directive enables writing documentation
that is included depending on configuration variables.

Usage::

    .. ifconfig:: releaselevel in ('alpha', 'beta', 'rc')

       This stuff is only included in the built docs for unstable versions.

The argument for ``ifconfig`` is a plain Python expression, evaluated in the
namespace of the project configuration (that is, all variables from
``conf.py`` are available.)


## process_ifconfig_nodes#for:node in list(doctree.findall(ifconfig))/try/except:Exception/import:traceback {lead}
handle exceptions in a clean fashion
