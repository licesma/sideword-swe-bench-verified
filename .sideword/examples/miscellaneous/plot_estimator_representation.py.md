---
style: plain
---

## <module> {doc}

===========================================
Displaying estimators and complex pipelines
===========================================

This example illustrates different ways estimators and pipelines can be
displayed.


## lr {lead}
Compact text representation
---------------------------

Estimators will only show the parameters that have been set to non-default
values when displayed as a string. This reduces the visual noise and makes it
easier to spot what the differences are when comparing instances.

## num_proc {lead}
Rich HTML representation
------------------------
In notebooks estimators and pipelines will use a rich HTML representation.
This is particularly useful to summarise the
structure of pipelines and other composite estimators, with interactivity to
provide detail.  Click on the example image below to expand Pipeline
elements.  See :ref:`visualizing_composite_estimators` for how you can use
this feature.
