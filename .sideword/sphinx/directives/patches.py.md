---
style: plain
---

## <module> {doc}

    sphinx.directives.patches
    ~~~~~~~~~~~~~~~~~~~~~~~~~

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## <module>#if:False/import:sphinx.application {lead}
For type annotation

## Figure {doc}
The figure directive which applies `:name:` option to the figure node
    instead of the image node.
    

## Figure.run#if:name/assign:self.options['name'] {lead}
set ``name`` to figure_node if given

## Figure.run#if:figure_node.line is None and len(figure_node) == 2 {lead}
copy lineno from image node

## Meta.run#for:node in result/if:isinstance(node, nodes.pending) and isinstance(node.details['nodes'][0], html.MetaBody.meta)/assign:meta.__class__ {lead}
docutils' meta nodes aren't picklable because the class is nested

## RSTTable {doc}
The table directive which sets source and line information to its caption.

    Only for docutils-0.13 or older version.

## CSVTable {doc}
The csv-table directive which sets source and line information to its caption.

    Only for docutils-0.13 or older version.

## ListTable {doc}
The list-table directive which sets source and line information to its caption.

    Only for docutils-0.13 or older version.

## Code {doc}
Parse and mark up content of a code block.

    This is compatible with docutils' :rst:dir:`code` directive.
    

## Code.run#if:self.arguments/assign:node['language'] {lead}
highlight language specified

## Code.run#if:self.arguments/else/assign:node['language'] {lead}
no highlight language specified.  Then this directive refers the current
highlight setting via ``highlight`` directive or ``highlight_language``
configuration.

## Code.run#if:'number-lines' in self.options/if:self.options['number-lines'] {lead}
if number given, treat as lineno-start.

## MathDirective.add_target#if:node['label'] == '' or (self.config.math_number_all and not node['label']) {lead}
assign label automatically if math_number_all enabled

## MathDirective.add_target#if:not node['label'] {lead}
no targets and numbers are needed

## MathDirective.add_target#assign:domain {lead}
register label to domain

## MathDirective.add_target#assign:node_id {lead}
add target node
