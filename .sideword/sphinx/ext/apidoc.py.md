---
style: plain
---

## <module> {doc}

    sphinx.ext.apidoc
    ~~~~~~~~~~~~~~~~~

    Parses a directory tree looking for Python modules and packages and creates
    ReST files appropriately to create code documentation with Sphinx.  It also
    creates a modules index (named modules.<suffix>).

    This is derived from the "sphinx-autopackage" script, which is:
    Copyright 2008 Société des arts technologiques (SAT),
    https://sat.qc.ca/

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## <module>#if:'SPHINX_APIDOC_OPTIONS' in os.environ {lead}
automodule options

## <module>#if:'SPHINX_APIDOC_OPTIONS' in os.environ/else/assign:OPTIONS/item:'show-inheritance' {lead}
'inherited-members', # disabled because there's a bug in sphinx

## makename {doc}
Join package and module with a dot.

## makename#if:package {lead}
Both package and module can be None/empty.

## is_initpy {doc}
Check *filename* is __init__ file or not.

## module_join {doc}
Join module names with dots.

## is_packagedir {doc}
Check given *files* contains __init__ file.

## write_file {doc}
Write the output file for module/package <name>.

## format_heading {doc}
Create a heading of <level> [1, 2 or 3 supported].

## format_directive {doc}
Create the automodule directive and add the options.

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

## shall_skip {doc}
Check if we want to skip this module.

## shall_skip#if:not opts.implicit_namespaces and not path.exists(module) {lead}
skip if the file doesn't exist and not using implicit namespaces

## shall_skip#if:is_initpy(module) {lead}
Are we a package (here defined as __init__.py, not the folder in itself)

## shall_skip#if:is_initpy(module)/assign:all_skipped {lead}
Yes, check if we have any non-excluded modules at all here

## shall_skip#if:is_initpy(module)/for:submodule in glob.glob(path.join(basemodule, '*.py'))/if:not is_excluded(path.join(basemodule, submodule), excludes)/assign:all_skipped {lead}
There's a non-excluded module here, we won't skip

## shall_skip#assign:filename {lead}
skip if it has a "private" name and this is selected

## is_skipped_package {doc}
Check if we want to skip this module.

## is_skipped_package#if:not regular_package and not opts.implicit_namespaces/return {lead}
*dirname* is not both a regular package and an implicit namespace pacage

## is_skipped_package#if:all(is_excluded(path.join(dirname, f), excludes) for f in files) {lead}
Check there is some showable module inside package

## is_skipped_package#if:all(is_excluded(path.join(dirname, f), excludes) for f in files)/return {lead}
all submodules are excluded

## is_skipped_module {doc}
Check if we want to skip this module.

## is_skipped_module#if:not path.exists(filename)/return {lead}
skip if the file doesn't exist

## is_skipped_module#if:not path.exists(filename)/elif:path.basename(filename).startswith('_') and not opts.includeprivate/return {lead}
skip if the module has a "private" name

## recurse_tree {doc}

    Look for every file in the directory tree and create the corresponding
    ReST files.
    

## recurse_tree#if:is_packagedir(rootpath) or implicit_namespaces {lead}
check if the base directory is a package and get its name

## recurse_tree#if:is_packagedir(rootpath) or implicit_namespaces/else/assign:root_package {lead}
otherwise, the base is a directory with packages

## recurse_tree#for:root, subs, files in os.walk(rootpath, followlinks=followlinks)/assign:py_files {lead}
document only Python module files (that aren't excluded)

## recurse_tree#for:root, subs, files in os.walk(rootpath, followlinks=followlinks)/if:is_pkg/elif:root != rootpath/if:not implicit_namespaces {lead}
only accept non-package at toplevel unless using implicit namespaces

## recurse_tree#for:root, subs, files in os.walk(rootpath, followlinks=followlinks)/if:includeprivate {lead}
remove hidden ('.') and private ('_') directories, as well as
excluded dirs

## recurse_tree#for:root, subs, files in os.walk(rootpath, followlinks=followlinks)/if:is_pkg or is_namespace/if:subs or len(py_files) > 1 or not is_skipped_package(root, opts) {lead}
we are in a package with something to document

## recurse_tree#for:root, subs, files in os.walk(rootpath, followlinks=followlinks)/if:is_pkg or is_namespace/if:subs or len(py_files) > 1 or not is_skipped_package(root, opts)/if:not is_namespace or len(py_files) > 0 {lead}
if this is not a namespace or
a namespace and there is something there to document

## recurse_tree#for:root, subs, files in os.walk(rootpath, followlinks=followlinks)/if:is_pkg or is_namespace/else/assert:root == rootpath and root_package is None {lead}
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
