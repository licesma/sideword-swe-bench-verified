---
style: plain
---

## _FakeSignal {doc}
If blinker is unavailable, create a fake class with the same
        interface that allows sending of signals but will fail with an
        error on anything else.  Instead of doing anything on send, it
        will just ignore the arguments and do nothing instead.
        

## _signals {lead}
The namespace for code signals.  If you are not Flask code, do
not put signals in here.  Create your own namespace instead.

## template_rendered {lead}
Core signals.  For usage examples grep the source code or consult
the API documentation in docs/api.rst as well as docs/signals.rst
