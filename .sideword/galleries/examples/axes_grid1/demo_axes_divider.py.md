---
style: plain
---

## <module> {doc}

============
Axes divider
============

Axes divider to calculate location of axes and
create a divider for them using existing axes instances.


## get_demo_image#return {lead}
z is a numpy array of 15x15

## demo_locatable_axes_hard#assign:ax {lead}
axes for image

## demo_locatable_axes_hard#assign:ax_cb {lead}
axes for colorbar
(the label prevents Axes.add_axes from incorrectly believing that the two
axes are the same)

## demo_locatable_axes_hard#assign:h/item:Size.AxesX(ax)/arg:ax {trail}
main axes

## demo_locatable_axes_hard#assign:h/item:Size.Fixed(0.05)/arg:0.05 {trail}
padding, 0.1 inch

## demo_locatable_axes_hard#assign:h/item:Size.Fixed(0.2)/arg:0.2 {trail}
colorbar, 0.3 inch

## demo#assign:ax~1 {lead}
PLOT 1
simple image & colorbar

## demo#call:demo_locatable_axes_hard {lead}
PLOT 2
image and colorbar whose location is adjusted in the drawing time.
a hard way

## demo#assign:ax~2 {lead}
PLOT 3
image and colorbar whose location is adjusted in the drawing time.
an easy way

## demo#assign:ax~3 {lead}
PLOT 4
two images side by side with fixed padding.
