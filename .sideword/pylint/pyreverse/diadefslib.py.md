---
style: sphinx
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## <module> {doc}
Handle diagram generation options for class diagram or default diagrams.

## DiaDefGenerator {lead}
diagram generators ##########################################################

## DiaDefGenerator {doc}
Handle diagram generation options.

## DiaDefGenerator.__init__ {doc}
Common Diagram Handler initialization.

## DiaDefGenerator.classdiagram {trail}
defined by subclasses

## DiaDefGenerator.get_title {doc}
Get title for objects.

## DiaDefGenerator._set_option {doc}
Activate some options if not explicitly deactivated.

## DiaDefGenerator._set_option#if:option is None {lead}
if we have a class diagram, we want more information by default;
so if the option is None, we return True

## DiaDefGenerator._set_default_options {doc}
Set different default options with _default dictionary.

## DiaDefGenerator._get_levels {doc}
Help function for search levels.

## DiaDefGenerator.show_node {doc}
True if builtins and not show_builtins.

## DiaDefGenerator.add_class {doc}
Visit one class and add it to diagram.

## DiaDefGenerator.get_ancestors {doc}
Return ancestor nodes of a class node.

## DiaDefGenerator.get_associated {doc}
Return associated nodes of a class node.

## DiaDefGenerator.extract_classes {doc}
Extract recursively classes related to klass_node.

## DefaultDiadefGenerator {doc}
Generate minimum diagram definition for the project :

    * a package diagram including project's modules
    * a class diagram including project's classes
    

## DefaultDiadefGenerator.visit_project {doc}
Visit a pyreverse.utils.Project node.

        create a diagram definition for packages
        

## DefaultDiadefGenerator.leave_project {doc}
Leave the pyreverse.utils.Project node.

        return the generated diagram definition
        

## DefaultDiadefGenerator.visit_module {doc}
Visit an astroid.Module node.

        add this class to the package diagram definition
        

## DefaultDiadefGenerator.visit_classdef {doc}
Visit an astroid.Class node.

        add this class to the class diagram definition
        

## DefaultDiadefGenerator.visit_importfrom {doc}
Visit astroid.ImportFrom  and catch modules for package diagram.

## ClassDiadefGenerator {doc}
Generate a class diagram definition including all classes related to a
    given class.
    

## ClassDiadefGenerator.class_diagram {doc}
Return a class diagram definition for the class and related classes.

## DiadefsHandler {lead}
diagram handler #############################################################

## DiadefsHandler {doc}
Get diagram definitions from user (i.e. xml files) or generate them.

## DiadefsHandler.get_diadefs {doc}
Get the diagram's configuration data.

        :param project:The pyreverse project
        :type project: pyreverse.utils.Project
        :param linker: The linker
        :type linker: pyreverse.inspector.Linker(IdGeneratorMixIn, LocalsVisitor)

        :returns: The list of diagram definitions
        :rtype: list(:class:`pylint.pyreverse.diagrams.ClassDiagram`)
        

## DiadefsHandler.get_diadefs#assign:diagrams {lead}
 read and interpret diagram definitions (Diadefs)
