---
style: plain
---

## <module> {doc}

Configuration for the order of gallery sections and examples.
Paths are relative to the conf.py file.


## explicit_order_folders {lead}
Gallery sections shall be displayed in the following order.
Non-matching sections are inserted at UNSORTED

## MplExplicitOrder {doc}
For use within the 'subsection_order' key.

## MplExplicitOrder.__call__ {doc}
Return a string determining the sort order.

## list_all {lead}
Subsection order:
Subsections are ordered by filename, unless they appear in the following
lists in which case the list order determines the order within the section.
Examples/tutorials that do not appear in a list will be appended.

## list_all#item:"pyplot" {lead}
 **Tutorials**
 introductory

## list_all#item:"artists" {lead}
 intermediate

## list_all#item:"text_intro" {lead}
 advanced
 text

## list_all#item:"colors" {lead}
 colors

## list_all#item:"color_demo" {lead}
 **Examples**
 color

## list_all#item:"pie_demo2" {lead}
 pies

## list_all#item:"bar" {lead}
**Plot Types
Basic

## list_all#item:"imshow" {lead}
Arrays

## list_all#item:"violin" {lead}
Stats

## list_all#item:"triplot" {lead}
Unstructured

## list_all#item:"spines" {lead}
Spines

## MplExplicitSubOrder {doc}
For use within the 'within_subsection_order' key.

## MplExplicitSubOrder.src_dir {trail}
src_dir is unused here

## MplExplicitSubOrder.__call__ {doc}
Return a string determining the sort order.

## MplExplicitSubOrder.__call__#if:item in self.ordered_list/else/return {lead}
ensure not explicitly listed items come last.

## sectionorder {lead}
Provide the above classes for use in conf.py
