---
style: plain
---

## <module> {doc}
sphinx-build -M command-line handling.

This replaces the old, platform-dependent and once-generated content
of Makefile / make.bat.

This is in its own module so that importing it is fast.  It should not
import the main Sphinx modules (like sphinx.applications, sphinx.builders).


## Make.makecmd#arg:'MAKE' {trail}
refer $MAKE to determine make command

## Make.run_generic_build#assign:papersize {lead}
compatibility with old Makefile
