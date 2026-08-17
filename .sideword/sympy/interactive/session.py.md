---
style: plain
---

## <module> {doc}
Tools for setting up interactive sessions. 

## _make_message {doc}
Create a banner for an interactive session. 

## int_to_Integer._is_int {doc}

        Returns true if string value num (with token NUMBER) represents an integer.
        

## int_to_Integer._is_int#if:'.' in num or 'j' in num.lower() or 'e' in num.lower() {lead}
XXX: Is there something in the standard library that will do this?

## int_to_Integer#assign:g/arg:StringIO(s).readline/arg:s {trail}
tokenize the string

## int_to_Integer#for:toknum, tokval, _, _, _ in g/if:toknum == NUMBER and _is_int(tokval) {trail}
replace NUMBER tokens

## enable_automatic_int_sympification {doc}

    Allow IPython to automatically convert integer literals to Integer.
    

## enable_automatic_int_sympification.my_run_cell#try/call:ast.parse {lead}
Check the cell for syntax errors.  This way, the syntax error
will show the original input, not the transformed input.  The
downside here is that IPython magic like %timeit will not work
with transformed input (but on the other hand, IPython magic
that doesn't expect transformed input will continue to work).

## enable_automatic_symbols {doc}
Allow IPython to automatically create symbols (``isympy -a``). 

## enable_automatic_symbols#param:shell {post}
XXX: This should perhaps use tokenize, like int_to_Integer() above.
This would avoid re-executing the code, which can lead to subtle
issues.  For example:

In [1]: a = 1

In [2]: for i in range(10):
   ...:     a += 1
   ...:

In [3]: a
Out[3]: 11

In [4]: a = 1

In [5]: for i in range(10):
   ...:     a += 1
   ...:     print b
   ...:
b
b
b
b
b
b
b
b
b
b

In [6]: a
Out[6]: 12

Note how the for loop is executed again because `b` was not defined, but `a`
was already incremented once, so the result is that it is incremented
multiple times.

## enable_automatic_symbols._handler {doc}
Handle :exc:`NameError` exception and allow injection of missing symbols. 

## enable_automatic_symbols._handler#if:etype is NameError and tb.tb_next and not tb.tb_next.tb_next/if:match is not None/call:self.run_cell {lead}
XXX: Make sure Symbol is in scope. Otherwise you'll get infinite recursion.

## init_ipython_session {doc}
Construct new IPython session. 

## init_ipython_session#if:version_tuple(IPython.__version__) >= version_tuple('0.11')/if:not shell/if:version_tuple(IPython.__version__) >= version_tuple('1.0') {lead}
use an app to parse the command line, and init config
IPython 1.0 deprecates the frontend module, so we import directly
from the terminal module to prevent a deprecation message from being
shown.

## init_ipython_session#if:version_tuple(IPython.__version__) >= version_tuple('0.11')/if:not shell/assign:app.display_banner {lead}
don't draw IPython banner during initialization:

## init_python_session {doc}
Construct new Python session. 

## init_python_session.SymPyConsole {doc}
An interactive console with readline support. 

## init_session#if:ipython is False/else/if:version_tuple(IPython.__version__) >= version_tuple('0.11')/assign:ip.runsource {lead}
runsource is gone, use run_cell instead, which doesn't
take a symbol arg.  The second arg is `store_history`,
and False means don't add the line to IPython's history.

## init_session#if:ipython is False/else/if:version_tuple(IPython.__version__) >= version_tuple('0.11')/try {lead}
Enable interactive plotting using pylab.

## init_session#if:ipython is False/else/if:version_tuple(IPython.__version__) >= version_tuple('0.11')/try/except:Exception/pass {lead}
Causes an import error if matplotlib is not installed.
Causes other errors (depending on the backend) if there
is no display, or if there is some problem in the
backend, so we have a bare "except Exception" here
