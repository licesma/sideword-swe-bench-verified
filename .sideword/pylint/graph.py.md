---
style: sphinx
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## <module> {doc}
Graph manipulation utilities.

(dot generation adapted from pypy/translator/tool/make_dot.py)


## target_info_from_filename {doc}
Transforms /some/path/foo.png into ('/some/path', 'foo.png', 'png').

## DotBackend {doc}
Dot File back-end.

## DotBackend.get_source {doc}
Returns self._source.

## DotBackend.generate {doc}
Generates a graph file.

        :param str outputfile: filename and path [defaults to graphname.png]
        :param str mapfile: filename and path

        :rtype: str
        :return: a path to the generated file
        :raises RuntimeError: if the executable for rendering was not found
        

## DotBackend.emit {doc}
Adds <line> to final output.

## DotBackend.emit_edge {doc}
Emit an edge from <name1> to <name2>.

        For edge properties: see https://www.graphviz.org/doc/info/attrs.html
        

## DotBackend.emit_node {doc}
Emit a node with given properties.

        For node properties: see https://www.graphviz.org/doc/info/attrs.html
        

## normalize_node_id {doc}
Returns a suitable DOT node id for `nid`.

## get_cycles {doc}
Return a list of detected cycles in a dictionary representing an ordered graph
    (i.e. key are vertices and values is a list of destination vertices representing edges).
    

## _get_cycles {doc}
Recursive function doing the real work for get_cycles.

## _get_cycles#if:vertice in path/assign:start_from {lead}
make a canonical representation

## _get_cycles#if:vertice in path/if:cycle not in result {lead}
append it to result if not already in

## _get_cycles#try/for:node in graph_dict[vertice]/if:node not in visited {lead}
don't check already visited nodes again
