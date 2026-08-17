---
style: plain
---

## <module> {doc}
Utilities parsing and analyzing Python code.

## ModuleAnalyzer.cache {lead}
cache for analyzer objects -- caches both by module and file name

## ModuleAnalyzer.get_module_source {doc}
Try to find the source code for a module.

        Returns ('filename', 'source'). One of it can be None if
        no filename or source found
        

## ModuleAnalyzer.get_module_source#if:loader and getattr(loader, 'get_source', None)/try {lead}
prefer Native loader, as it respects #coding directive

## ModuleAnalyzer.get_module_source#if:loader and getattr(loader, 'get_source', None)/try/if:source/return {lead}
no exception and not None - it must be module source

## ModuleAnalyzer.get_module_source#if:loader and getattr(loader, 'get_source', None)/try/except:ImportError/pass {trail}
Try other "source-mining" methods

## ModuleAnalyzer.get_module_source#if:filename is None and loader and getattr(loader, 'get_filename', None)/try {lead}
have loader, but no filename

## ModuleAnalyzer.get_module_source#if:filename is None/raise:PycodeError {lead}
all methods for getting filename failed, so raise...

## ModuleAnalyzer.modname {trail}
name of the module

## ModuleAnalyzer.srcname {trail}
name of the source file

## ModuleAnalyzer.code {lead}
cache the source code as well

## ModuleAnalyzer.analyze {doc}
Analyze the source code.

## ModuleAnalyzer.find_attr_docs {doc}
Find class and module-level attributes and their documentation.

## ModuleAnalyzer.find_tags {doc}
Find class, function and method definitions and their location.
