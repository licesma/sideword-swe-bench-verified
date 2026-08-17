---
style: plain
---

## Figure {doc}
The figure directive which applies `:name:` option to the figure node
    instead of the image node.
    

## Figure.run#if:name/assign:self.options['name'] {lead}
set ``name`` to figure_node if given

## Figure.run#if:figure_node.line is None and len(figure_node) == 2 {lead}
copy lineno from image node

## CSVTable {doc}
The csv-table directive which searches a CSV file from Sphinx project's source
    directory when an absolute path is given via :file: option.
    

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
