---
style: plain
---

## <module> {doc}

pythoncompat


## _ver {lead~1}
-------
Pythons
-------

## _ver {lead~2}
Syntax sugar.

## is_py2 {lead}
: Python 2.x?

## is_py3 {lead}
: Python 3.x?

## <module>#try/except:(ImportError, SyntaxError)/import:json {lead}
simplejson does not support Python 3.2, it throws a SyntaxError
because of u'...' Unicode literals.

## <module>#if:is_py2 {lead}
---------
Specifics
---------
