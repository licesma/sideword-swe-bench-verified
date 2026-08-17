---
style: plain
---

## <module> {doc}

A replacement wrapper around the subprocess module, which provides a stub
implementation of subprocess members on Google App Engine
(which are missing in subprocess).

Instead of importing subprocess, other modules should use this as follows:

from matplotlib.compat import subprocess

This module is safe to import from anywhere within matplotlib.


## PIPE {lead}
Assume that it also has the other constants.

## Popen {lead}
In restricted environments (such as Google App Engine), these are
non-existent. Replace them with dummy versions that always raise OSError.

## <module>#if:hasattr(subprocess, 'Popen')/else/assign:CalledProcessError {lead}
There is no need to catch CalledProcessError. These stubs cannot raise
it. None in an except clause will simply not match any exceptions.
