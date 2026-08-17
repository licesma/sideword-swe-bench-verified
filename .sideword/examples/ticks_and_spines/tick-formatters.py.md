---
style: plain
---

## <module> {doc}

===============
Tick formatters
===============

Show the different tick formatters.


## setup {lead}
Setup a plot such that only the bottom spine is shown

## ax {lead}
Null formatter

## <module>#assign:ax~2 {lead}
Fixed formatter

## major_formatter#decorator:ticker.FuncFormatter {lead}
FuncFormatter can be used as a decorator

## <module>#assign:ax~4 {lead}
FormatStr formatter

## <module>#assign:ax~5 {lead}
Scalar formatter

## <module>#assign:ax~6 {lead}
StrMethod formatter

## <module>#assign:ax~7 {lead}
Percent formatter

## <module>#call:fig.subplots_adjust {lead}
Push the top of the top axes outside the figure because we only show the
bottom spine.
