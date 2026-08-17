---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## <module> {doc}
Base class defining the interface for a printer.

## Printer {doc}
Base class defining the interface for a printer.

## Printer._inc_indent {doc}
Increment indentation.

## Printer._dec_indent {doc}
Decrement indentation.

## Printer._open_graph {doc}
Emit the header lines, i.e. all boilerplate code that defines things like layout etc.

## Printer.emit_node {doc}
Create a new node.

        Nodes can be classes, packages, participants etc.
        

## Printer.emit_edge {doc}
Create an edge from one node to another to display relationships.

## Printer.generate {doc}
Generate and save the final outputfile.

## Printer._close_graph {doc}
Emit the lines needed to properly close the graph.
