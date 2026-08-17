---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## <module> {doc}
Functions to generate files readable with George Sander's vcg
(Visualization of Compiler Graphs).

You can download vcg at https://rw4.cs.uni-sb.de/~sander/html/gshome.html
Note that vcg exists as a debian package.
See vcg's documentation for explanation about the different values that
maybe used for the functions parameters.


## GRAPH_ATTRS {lead}
meaning of possible values:
  O    -> string
  1    -> int
  list -> value in list

## VCGPrinter {lead}
Misc utilities ###############################################################

## VCGPrinter._open_graph {doc}
Emit the header lines.

## VCGPrinter._close_graph {doc}
Emit the lines needed to properly close the graph.

## VCGPrinter.emit_node {doc}
Create a new node.

        Nodes can be classes, packages, participants etc.
        

## VCGPrinter._build_label_for_node#if:properties.attrs is None and properties.methods is None/return {lead}
return a compact form which only displays the classname in a box

## VCGPrinter._build_label_for_node#assign:maxlen {lead}
box width for UML like diagram

## VCGPrinter.emit_edge {doc}
Create an edge from one node to another to display relationships.

## VCGPrinter._write_attributes {doc}
Write graph, node or edge attributes.
