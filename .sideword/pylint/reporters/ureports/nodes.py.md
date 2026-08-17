---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## <module> {doc}
Micro reports objects.

A micro report is a tree of layout and content objects.


## BaseLayout {doc}
Base container node.

    attributes
    * children : components in this table (i.e. the table's cells)
    

## BaseLayout.append {doc}
Add a node to children.

## BaseLayout.insert {doc}
Insert a child node.

## BaseLayout.parents {doc}
Return the ancestor nodes.

## BaseLayout.add_text {doc}
Shortcut to add text data.

## Text {lead}
non container nodes #########################################################

## Text {doc}
A text portion.

    attributes :
    * data : the text value as an encoded or unicode string
    

## VerbatimText {doc}
A verbatim text, display the raw data.

    attributes :
    * data : the text value as an encoded or unicode string
    

## Section {lead}
container nodes #############################################################

## Section {doc}
A section.

    attributes :
    * BaseLayout attributes

    a title may also be given to the constructor, it'll be added
    as a first element
    a description may also be given to the constructor, it'll be added
    as a first paragraph
    

## Section.report_id {trail}
Used in ReportHandlerMixin.make_reports

## Title {doc}
A title.

    attributes :
    * BaseLayout attributes

    A title must not contain a section nor a paragraph!
    

## Paragraph {doc}
A simple text paragraph.

    attributes :
    * BaseLayout attributes

    A paragraph must not contains a section !
    

## Table {doc}
Some tabular data.

    attributes :
    * BaseLayout attributes
    * cols : the number of columns of the table (REQUIRED)
    * rheaders : the first row's elements are table's header
    * cheaders : the first col's elements are table's header
    * title : the table's optional title
    
