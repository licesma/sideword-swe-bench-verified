---
style: plain
---

## <module> {doc}

    sphinx.ext.inheritance_diagram
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

    Defines a docutils directive for inserting inheritance diagrams.

    Provide the directive with one or more classes or modules (separated
    by whitespace).  For modules, all of the classes in that module will
    be used.

    Example::

       Given the following classes:

       class A: pass
       class B(A): pass
       class C(A): pass
       class D(B, C): pass
       class E(B): pass

       .. inheritance-diagram: D E

       Produces a graph like the following:

                   A
                  / \
                 B   C
                / \ /
               E   D

    The graph is inserted as a PNG+image map into HTML and a PDF in
    LaTeX.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## try_import {doc}
Import a object or module using *name* and *currentmodule*.
    *name* should be a relative name from *currentmodule* or
    a fully-qualified name.

    Returns imported object or module.  If failed, returns None value.
    

## try_import#try/except:TypeError/return {lead}
Relative import

## import_classes {doc}
Import a class using its fully-qualified *name*.

## import_classes#if:currmodule {lead}
import class or module using currmodule

## import_classes#if:target is None~1 {lead}
import class or module without currmodule

## import_classes#if:inspect.isclass(target)/return {lead}
If imported object is a class, just return it

## import_classes#if:inspect.isclass(target)/elif:inspect.ismodule(target)/assign:classes {lead}
If imported object is a module, return classes defined on it

## InheritanceGraph {doc}

    Given a list of classes, determines the set of classes that they inherit
    from all the way to the root "object", and then is able to generate a
    graphviz dot graph from them.
    

## InheritanceGraph.__init__ {doc}
*class_names* is a list of child classes to show bases from.

        If *show_builtins* is True, then Python builtins will be shown
        in the graph.
        

## InheritanceGraph._import_classes {doc}
Import a list of classes.

## InheritanceGraph._class_info {doc}
Return name and bases for all classes that are ancestors of
        *classes*.

        *parts* gives the number of dotted name parts to include in the
        displayed node names, from right to left. If given as a negative, the
        number of parts to drop from the left. A value of 0 displays the full
        dotted name. E.g. ``sphinx.ext.inheritance_diagram.InheritanceGraph``
        with ``parts=2`` or ``parts=-2`` gets displayed as
        ``inheritance_diagram.InheritanceGraph``, and as
        ``ext.inheritance_diagram.InheritanceGraph`` with ``parts=3`` or
        ``parts=-1``.

        *top_classes* gives the name(s) of the top most ancestor class to
        traverse to. Multiple names can be specified separated by comma.
        

## InheritanceGraph._class_info.recurse#assign:tooltip {lead}
Use first line of docstring as tooltip, if available

## InheritanceGraph._class_info.recurse#try/except:Exception {trail}
might raise AttributeError for strange classes

## InheritanceGraph.class_name {doc}
Given a class object, return a fully-qualified name.

        This works for things I've tested in matplotlib so far, but may not be
        completely general.
        

## InheritanceGraph.get_all_class_names {doc}
Get all of the class names involved in the graph.

## InheritanceGraph.default_graph_attrs {lead}
These are the default attrs for graphviz

## InheritanceGraph.generate_dot {doc}
Generate a graphviz dot graph from the classes that were passed in
        to __init__.

        *name* is the name of the graph.

        *urls* is a dictionary mapping class names to HTTP URLs.

        *graph_attrs*, *node_attrs*, *edge_attrs* are dictionaries containing
        key/value pairs to pass on as graphviz properties.
        

## InheritanceGraph.generate_dot#for:name, fullname, bases, tooltip in sorted(self.class_info)/assign:this_node_attrs {lead}
Write the node

## InheritanceGraph.generate_dot#for:name, fullname, bases, tooltip in sorted(self.class_info)/for:base_name in bases {lead}
Write the edges

## inheritance_diagram {doc}

    A docutils node to use as a placeholder for the inheritance diagram.
    

## InheritanceDiagram {doc}

    Run when the inheritance_diagram directive is first encountered.
    

## InheritanceDiagram.run#assign:node['parts'] {lead}
Store the original content for use as a hash

## InheritanceDiagram.run#try {lead}
Create a graph starting with the list of classes

## InheritanceDiagram.run#for:name in graph.get_all_class_names() {lead}
Create xref nodes for each target of the graph's image map and
add them to the doc tree so that Sphinx can resolve the
references to real URLs later.  These nodes will eventually be
removed from the doctree after we're done with them.

## InheritanceDiagram.run#assign:node['graph'] {lead}
Store the graph object so we can use it to generate the
dot file later

## html_visit_inheritance_diagram {doc}

    Output the graph for HTML.  This will insert a PNG with clickable
    image map.
    

## html_visit_inheritance_diagram#assign:graphviz_output_format {lead}
Create a mapping from fully-qualified class names to URLs.

## latex_visit_inheritance_diagram {doc}

    Output the graph for LaTeX.  This will insert a PDF.
    

## texinfo_visit_inheritance_diagram {doc}

    Output the graph for Texinfo.  This will insert a PNG.
    
