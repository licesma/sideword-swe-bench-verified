---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## <module> {doc}
Class to generate files in dot format and image formats supported by Graphviz.

## DotPrinter._open_graph {doc}
Emit the header lines.

## DotPrinter.emit_node {doc}
Create a new node.

        Nodes can be classes, packages, participants etc.
        

## DotPrinter._build_label_for_node#if:is_interface/assign:label {lead}
add a stereotype

## DotPrinter._build_label_for_node#if:properties.attrs is None and properties.methods is None/return {lead}
return a "compact" form which only displays the class name in a box

## DotPrinter._build_label_for_node#assign:attrs {lead}
Add class attributes

## DotPrinter._build_label_for_node#assign:methods {lead}
Add class methods

## DotPrinter.emit_edge {doc}
Create an edge from one node to another to display relationships.

## DotPrinter._close_graph {doc}
Emit the lines needed to properly close the graph.
