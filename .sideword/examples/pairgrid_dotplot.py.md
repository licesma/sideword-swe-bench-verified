---
style: plain
---

## <module> {doc}

Dot plot with several variables
===============================

_thumb: .3, .3


## crashes {lead}
Load the dataset

## g {lead}
Make the PairGrid

## <module>#call:g.map {lead}
Draw a dot plot using the stripplot function

## <module>#call:g.set {lead}
Use the same x axis limits on all columns and add better labels

## titles {lead}
Use semantically meaningful titles for the columns

## <module>#for:ax, title in zip(g.axes.flat, titles)/call:ax.set {lead}
Set a different title for each axes

## <module>#for:ax, title in zip(g.axes.flat, titles)/call:ax.xaxis.grid {lead}
Make the grid horizontal instead of vertical
