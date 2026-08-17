---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## <module> {doc}
Utilities for creating VCG and Dot diagrams.

## DiagramWriter {doc}
Base class for writing project diagrams.

## DiagramWriter.printer {trail}
defined in set_printer

## DiagramWriter.file_name {trail}
defined in set_printer

## DiagramWriter.write {doc}
Write files for <project> according to <diadefs>.

## DiagramWriter.write_packages {doc}
Write a package diagram.

## DiagramWriter.write_packages#for:module in sorted(diagram.modules(), key=lambda x: x.title) {lead}
sorted to get predictable (hence testable) results

## DiagramWriter.write_packages#for:rel in diagram.get_relationships("depends") {lead}
package dependencies

## DiagramWriter.write_classes {doc}
Write a class diagram.

## DiagramWriter.write_classes#for:obj in sorted(diagram.objects, key=lambda x: x.title) {lead}
sorted to get predictable (hence testable) results

## DiagramWriter.write_classes#for:rel in diagram.get_relationships("specialization") {lead}
inheritance links

## DiagramWriter.write_classes#for:rel in diagram.get_relationships("implements") {lead}
implementation links

## DiagramWriter.write_classes#for:rel in diagram.get_relationships("association") {lead}
generate associations

## DiagramWriter.set_printer {doc}
Set printer.

## DiagramWriter.get_package_properties {doc}
Get label and shape for packages.

## DiagramWriter.get_class_properties {doc}
Get label and shape for classes.

## DiagramWriter.get_shape_color {doc}
Get shape color.

## DiagramWriter.save {doc}
Write to disk.
