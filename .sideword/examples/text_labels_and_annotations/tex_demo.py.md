---
style: plain
---

## <module> {doc}

==================================
Rendering math equations using TeX
==================================

You can use TeX to render all of your Matplotlib text by setting
:rc:`text.usetex` to True.  This requires that you have TeX and the other
dependencies described in the :doc:`/tutorials/text/usetex` tutorial properly
installed on your system.  Matplotlib caches processed TeX expressions, so that
only the first occurrence of an expression triggers a TeX compilation. Later
occurrences reuse the rendered image from the cache and are thus faster.

Unicode input is supported, e.g. for the y-axis label in this example.


## <module>#assign:fig, ax~2 {lead}
\############################################################################
A more complex example.

## N {lead}
interface tracking profiles

## <module>#call:ax.plot~2/arg:X~1 {trail}
phase field tanh profiles

## <module>#call:ax.plot~2/arg:X~2 {trail}
composition profile

## <module>#call:ax.plot~2/arg:X~3 {trail}
sharp interface

## <module>#call:ax.legend {lead}
legend

## <module>#call:ax.annotate {lead}
the arrow

## <module>#call:ax.set_xticks {lead}
Use tex in labels

## <module>#call:ax.set_ylabel~2 {lead}
Left Y-axis labels, combine math mode and text mode

## <module>#call:ax.text~2 {lead}
Right Y-axis labels

## eq1 {lead}
Use multiline environment inside a `text`.
level set equations

## eq2 {lead}
phase field equations
