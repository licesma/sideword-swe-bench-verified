---
style: plain
---

## <module> {doc}

    sphinx.jinja2glue
    ~~~~~~~~~~~~~~~~~

    Glue code for the jinja2 templating engine.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## <module>#if:False/import:sphinx.builders {lead}
For type annotation

## _todim {doc}

    Make val a css dimension. In particular the following transformations
    are performed:

    - None -> 'initial' (default CSS value)
    - 0 -> '0'
    - ints and string representations of ints are interpreted as pixels.

    Everything else is returned unchanged.
    

## _slice_index#for:value in values/assign:length {trail}
count includes subitems

## _slice_index#for:slice_number in range(slices)/if:slices == slice_number + 1 {trail}
last column

## accesskey {doc}
Helper to output each access key only once.

## idgen.next {trail}
Python 2/Jinja compatibility

## warning#return {trail}
return empty string not to output any values

## SphinxFileSystemLoader {doc}

    FileSystemLoader subclass that is not so strict about '..'  entries in
    template names.
    

## BuiltinTemplateLoader {doc}

    Interfaces the rendering environment of jinja2 for use in Sphinx.
    

## BuiltinTemplateLoader.init {lead}
TemplateBridge interface

## BuiltinTemplateLoader.init#if:theme {lead}
create a chain of paths to search

## BuiltinTemplateLoader.init#if:theme/assign:pathchain {lead}
the theme's own dir and its bases' dirs

## BuiltinTemplateLoader.init#if:theme/assign:loaderchain {lead}
the loader dirs: pathchain + the parent directories for all themes

## BuiltinTemplateLoader.templatepathlen {lead}
prepend explicit template paths

## BuiltinTemplateLoader.pathchain {lead}
store it for use in newest_template_mtime

## BuiltinTemplateLoader.loaders {lead}
make the paths into loaders

## BuiltinTemplateLoader.get_source {lead}
Loader interface

## BuiltinTemplateLoader.get_source#if:template.startswith('!') {lead}
exclamation mark starts search from theme
