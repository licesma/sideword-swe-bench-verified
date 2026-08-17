---
style: plain
---

## <module>#import:sys {lead}
\##############################################################################
Compat file to import the correct modules for each platform and python
version.

author: Thomas Moreau and Olivier grisel


## <module>#if:sys.platform == "win32" {lead}
Platform specific compat

## set_cause#if:not PY3/if:exc.__cause__ is not None {lead}
Preformat message here.
