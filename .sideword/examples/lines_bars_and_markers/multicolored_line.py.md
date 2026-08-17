---
style: plain
---

## <module> {doc}

==================
Multicolored lines
==================

This example shows how to make a multicolored line. In this example, the line
is colored based on its derivative.


## dydx#arg:0.5 * (x[:-1] + x[1:]) {trail}
first derivative

## points {lead}
Create a set of line segments so that we can color them individually
This creates the points as an N x 1 x 2 array so that we can stack points
together easily to get the segments. The segments array for line collection
needs to be (numlines) x (points per line) x 2 (for x and y)

## norm {lead}
Create a continuous norm to map from data points to colors

## <module>#call:lc.set_array~1 {lead}
Set the values used for colormapping

## cmap {lead}
Use a boundary norm instead
