---
style: plain
---

## SphinxDocString._str_header {lead}
string conversion routines

## SphinxDocString._str_member_list {doc}

        Generate a member listing, autosummary:: table where possible,
        and a table where not.

        

## SphinxDocString._str_member_list#if:self[name]/assign:others {lead}
Lines that are commented out are used to make the
autosummary:: table. Since SymPy does not use the
autosummary:: functionality, it is easiest to just comment it
out.
autosum = []

## SphinxDocString._str_member_list#if:self[name]/for:param, param_type, desc in self[name]/assign:param_obj {lead}
Check if the referenced member can have a docstring or not

## SphinxDocString._str_member_list#if:self[name]/for:param, param_type, desc in self[name]/call:others.append {lead}
if param_obj and (pydoc.getdoc(param_obj) or not desc):
    # Referenced object has a docstring
    autosum += ["   %s%s" % (prefix, param)]
else:

## SphinxDocString._str_member_list#if:self[name]/if:others {lead}
if autosum:
    out += ['.. autosummary::']
    if self.class_members_toctree:
        out += ['   :toctree:']
    out += [''] + autosum

## SphinxDocString._str_references#if:self['References']/if:sphinx.__version__ >= "0.6" {lead}
Latex collects all references to a separate bibliography,
so we need to insert links to it
