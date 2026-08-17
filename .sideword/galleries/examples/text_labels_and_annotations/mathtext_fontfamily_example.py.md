---
style: plain
---

## <module> {doc}

===============
Math fontfamily
===============

A simple example showcasing the new *math_fontfamily* parameter that can
be used to change the family of fonts for each individual text
element in a plot.

If no parameter is set, the global value
:rc:`mathtext.fontset` will be used.


## <module>#call:ax.plot {lead}
A simple plot for the background.

## msg {lead}
A text mixing normal text and math text.

## <module>#call:ax.text~1 {lead}
Set the text in the plot.

## <module>#call:ax.text~2 {lead}
Set another font for the next text.

## <module>#call:ax.set_title {lead}
*math_fontfamily* can be used in most places where there is text,
like in the title:

## <module>#call:plt.show {lead}
Note that the normal text is not changed by *math_fontfamily*.
