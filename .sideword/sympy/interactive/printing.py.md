---
style: plain
---

## <module> {doc}
Tools for setting up printing in interactive sessions. 

## _init_python_printing {doc}
Setup printing in Python interactive session. 

## _init_python_printing._displayhook {doc}
Python's pretty-printer display hook.

           This function was adapted from:

            http://www.python.org/dev/peps/pep-0217/

        

## _init_ipython_printing {doc}
Setup printing in IPython interactive session. 

## _init_ipython_printing._print_plain {doc}
caller for pretty, for use in IPython 0.11

## _init_ipython_printing._preview_wrapper#try/except:Exception/call:debug {lead}
IPython swallows exceptions

## _init_ipython_printing._matplotlib_wrapper#assign:o~1 {lead}
mathtext does not understand certain latex flags, so we try to
replace them with suitable subs

## _init_ipython_printing._matplotlib_wrapper#try {lead}
mathtext can't render some LaTeX commands. For example, it can't
render any LaTeX environments such as array or matrix. So here we
ensure that if mathtext fails to render, we return None.

## _init_ipython_printing#assign:sympy_latex_types {lead}
These should all have _repr_latex_ and _repr_latex_orig. If you update
this also update printable_types below.

## _init_ipython_printing._can_print_latex {doc}
Return True if type o can be printed with LaTeX.

        If o is a container type, this is True if and only if every element of
        o can be printed with LaTeX.
        

## _init_ipython_printing._can_print_latex#try/assign:builtin_types {lead}
If you're adding another type, make sure you add it to printable_types
later in this file as well

## _init_ipython_printing._can_print_latex#try/if:isinstance(o, builtin_types)/if:type(o).__str__ not in (i.__str__ for i in builtin_types) or type(o).__repr__ not in (i.__repr__ for i in builtin_types) {lead}
If the object is a custom subclass with a custom str or
repr, use that instead.

## _init_ipython_printing._can_print_latex#try/if:isinstance(o, builtin_types)/elif:isinstance(o, sympy_latex_types) {lead}
TODO : Investigate if "elif hasattr(o, '_latex')" is more useful
to use here, than these explicit imports.

## _init_ipython_printing._can_print_latex#try/except:RuntimeError/return {post}
This is in case maximum recursion depth is reached.
Since RecursionError is for versions of Python 3.5+
so this is to guard against RecursionError for older versions.

## _init_ipython_printing._print_latex_png {doc}

        A function that returns a png rendered by an external latex
        distribution, falling back to matplotlib rendering
        

## _init_ipython_printing._print_latex_matplotlib {doc}

        A function that returns a png rendered by mathtext
        

## _init_ipython_printing._print_latex_text {doc}

        A function to generate the latex representation of sympy expressions.
        

## _init_ipython_printing._result_display {doc}
IPython's pretty-printer display hook, for use in IPython 0.10

           This function was adapted from:

            ipython/IPython/hooks.py:155

        

## _init_ipython_printing#if:V(IPython.__version__) >= '0.11'/if:use_latex in (True, 'png')/else/for:cls in printable_types/if:cls in png_formatter.type_printers {lead}
Better way to set this, but currently does not work in IPython
png_formatter.for_type(cls, None)

## _init_ipython_printing#if:V(IPython.__version__) >= '0.11'/if:use_latex in (True, 'mathjax')/else/for:cls in printable_types/if:cls in latex_formatter.type_printers {lead}
Better way to set this, but currently does not work in IPython
latex_formatter.for_type(cls, None)

## _is_ipython {doc}
Is a shell instance an IPython shell?

## _is_ipython#if:'IPython' not in sys.modules {lead}
shortcut, so we don't import IPython if we don't have to

## _is_ipython#try/except:ImportError/try {lead}
IPython < 0.11

## _is_ipython#try/except:ImportError/try/except:ImportError/return {lead}
Reaching this points means IPython has changed in a backward-incompatible way
that we don't know about. Warn?

## NO_GLOBAL {lead}
Used by the doctester to override the default for no_global

## init_printing#assign:in_ipython {lead}
Even if ip is not passed, double check that not in IPython shell

## init_printing#if:in_ipython and pretty_print/try/if:V(IPython.__version__) >= '1.0' {lead}
IPython 1.0 deprecates the frontend module, so we import directly
from the terminal module to prevent a deprecation message from being
shown.

## init_printing#if:in_ipython and pretty_print/try/else/if:not isinstance(ip, (InteractiveConsole, TerminalInteractiveShell)) and 'ipython-console' not in ''.join(sys.argv) {lead}
This will be True if we are in the qtconsole or notebook
