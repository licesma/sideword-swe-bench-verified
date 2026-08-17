---
style: plain
---

## <module> {doc}
Creates reST files corresponding to Python modules for code documentation.

Parses a directory tree looking for Python modules and packages and creates
ReST files appropriately to create code documentation with Sphinx.  It also
creates a modules index (named modules.<suffix>).

This is derived from the "sphinx-autopackage" script, which is:
Copyright 2008 Société des arts technologiques (SAT),
https://sat.qc.ca/


## <module>#if:'SPHINX_APIDOC_OPTIONS' in os.environ {lead}
automodule options

## <module>#if:'SPHINX_APIDOC_OPTIONS' in os.environ/else/assign:OPTIONS/item:'show-inheritance' {lead}
'inherited-members', # disabled because there's a bug in sphinx

## is_initpy {doc}
Check *filename* is __init__ file or not.

## module_join {doc}
Join module names with dots.

## is_packagedir {doc}
Check given *files* contains __init__ file.

## write_file {doc}
Write the output file for module/package <name>.

## create_module_file {doc}
Build the text of the file and write the file.

## create_package_file {doc}
Build the text of the file and write the file.

## create_package_file#assign:subpackages {lead}
build a list of sub packages (directories containing an __init__ file)

## create_package_file#assign:submodules~1 {lead}
build a list of sub modules

## create_modules_toc_file {doc}
Create the module's index.

## create_modules_toc_file#for:module in modules[:]/if:module.startswith(prev_module + '.') {lead}
look if the module is a subpackage and, if yes, ignore it

## is_skipped_package {doc}
Check if we want to skip this module.

## is_skipped_package#if:not regular_package and not opts.implicit_namespaces/return {lead}
*dirname* is not both a regular package and an implicit namespace package

## is_skipped_package#return {lead}
Check there is some showable module inside package

## is_skipped_module {doc}
Check if we want to skip this module.

## is_skipped_module#if:not path.exists(filename)/return {lead}
skip if the file doesn't exist

## is_skipped_module#if:path.basename(filename).startswith('_') and not opts.includeprivate/return {lead}
skip if the module has a "private" name

## walk {doc}
Walk through the directory and list files and subdirectories up.

## walk#for:root, subs, files in os.walk(rootpath, followlinks=followlinks)/assign:files {lead}
document only Python module files (that aren't excluded)

## walk#for:root, subs, files in os.walk(rootpath, followlinks=followlinks)/if:includeprivate {lead}
remove hidden ('.') and private ('_') directories, as well as
excluded dirs

## has_child_module {doc}
Check the given directory contains child module/s (at least one).

## recurse_tree {doc}

    Look for every file in the directory tree and create the corresponding
    ReST files.
    

## recurse_tree#if:is_packagedir(rootpath) or implicit_namespaces {lead}
check if the base directory is a package and get its name

## recurse_tree#if:is_packagedir(rootpath) or implicit_namespaces/else/assign:root_package {lead}
otherwise, the base is a directory with packages

## recurse_tree#for:root, subs, files in walk(rootpath, excludes, opts)/if:is_pkg/elif:root != rootpath/if:not implicit_namespaces {lead}
only accept non-package at toplevel unless using implicit namespaces

## recurse_tree#for:root, subs, files in walk(rootpath, excludes, opts)/if:is_pkg or is_namespace/if:subs or len(files) > 1 or not is_skipped_package(root, opts) {lead}
we are in a package with something to document

## recurse_tree#for:root, subs, files in walk(rootpath, excludes, opts)/if:is_pkg or is_namespace/if:subs or len(files) > 1 or not is_skipped_package(root, opts)/if:not is_namespace or has_child_module(root, excludes, opts) {lead}
if this is not a namespace or
a namespace and there is something there to document

## recurse_tree#for:root, subs, files in walk(rootpath, excludes, opts)/if:is_pkg or is_namespace/else/assert:root == rootpath {lead}
if we are at the root level, we don't require it to be a package

## is_excluded {doc}
Check if the directory is in the exclude list.

    Note: by having trailing slashes, we avoid common prefix issues, like
          e.g. an exclude "foo" also accidentally excluding "foobar".
    

## main {doc}
Parse and check the command line arguments.

## main#if:args.header is None {lead}
normalize opts

## <module>#if:__name__ == "__main__" {lead}
So program can be started with "python -m sphinx.apidoc ..."
