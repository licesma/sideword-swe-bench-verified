---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## <module> {doc}
Diagram objects.

## Figure {doc}
Base class for counter handling.

## Relationship {doc}
A relationship from an object in the diagram to another.

## DiagramEntity {doc}
A diagram object, i.e. a label associated to an astroid node.

## PackageEntity {doc}
A diagram object representing a package.

## ClassEntity {doc}
A diagram object representing a class.

## ClassDiagram {doc}
Main class diagram handling.

## ClassDiagram.objects {lead}
TODO: Specify 'Any' after refactor of `DiagramEntity`

## ClassDiagram.get_relationships#return {lead}
sorted to get predictable (hence testable) results

## ClassDiagram.add_relationship {doc}
Create a relationship.

## ClassDiagram.get_relationship {doc}
Return a relationship or None.

## ClassDiagram.get_attrs {doc}
Return visible attributes, possibly with class name.

## ClassDiagram.get_methods {doc}
Return visible methods.

## ClassDiagram.add_object {doc}
Create a diagram object.

## ClassDiagram.class_names {doc}
Return class names if needed in diagram.

## ClassDiagram.has_node {doc}
Return true if the given node is included in the diagram.

## ClassDiagram.object_from_node {doc}
Return the diagram object mapped to node.

## ClassDiagram.classes {doc}
Return all class nodes in the diagram.

## ClassDiagram.classe {doc}
Return a class by its name, raise KeyError if not found.

## ClassDiagram.extract_relationships {doc}
Extract relationships between nodes in the diagram.

## ClassDiagram.extract_relationships#for:obj in self.classes()/if:is_interface(node) {lead}
shape

## ClassDiagram.extract_relationships#for:obj in self.classes()/for:par_node in node.ancestors(recurs=False) {lead}
inheritance link

## ClassDiagram.extract_relationships#for:obj in self.classes()/for:impl_node in node.implements {lead}
implements link

## ClassDiagram.extract_relationships#for:obj in self.classes()/for:name, values in list(node.instance_attrs_type.items()) + list( node.locals_type.items() ) {lead}
associations link

## PackageDiagram {doc}
Package diagram handling.

## PackageDiagram.modules {doc}
Return all module nodes in the diagram.

## PackageDiagram.module {doc}
Return a module by its name, raise KeyError if not found.

## PackageDiagram.add_object {doc}
Create a diagram object.

## PackageDiagram.get_module {doc}
Return a module by its name, looking also for relative imports;
        raise KeyError if not found.
        

## PackageDiagram.get_module#for:mod in self.modules()/assign:package {lead}
search for fullname of relative import modules

## PackageDiagram.add_from_depend {doc}
Add dependencies created by from-imports.

## PackageDiagram.extract_relationships {doc}
Extract relationships between nodes in the diagram.

## PackageDiagram.extract_relationships#for:class_obj in self.classes()/try {lead}
ownership

## PackageDiagram.extract_relationships#for:package_obj in self.modules()/for:dep_name in package_obj.node.depends {lead}
dependencies
