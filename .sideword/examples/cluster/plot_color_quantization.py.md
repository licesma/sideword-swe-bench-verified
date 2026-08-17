---
style: plain
---

## <module> {doc}

==================================
Color Quantization using K-Means
==================================

Performs a pixel-wise Vector Quantization (VQ) of an image of the summer palace
(China), reducing the number of colors required to show the image from 96,615
unique colors to 64, while preserving the overall appearance quality.

In this example, pixels are represented in a 3D-space and K-means is used to
find 64 color clusters. In the image processing literature, the codebook
obtained from K-means (the cluster centers) is called the color palette. Using
a single byte, up to 256 colors can be addressed, whereas an RGB encoding
requires 3 bytes per pixel. The GIF file format, for example, uses such a
palette.

For comparison, a quantized image using a random codebook (colors picked up
randomly) is also shown.



## <module>#import:numpy {lead}
Authors: Robert Layton <robertlayton@gmail.com>
         Olivier Grisel <olivier.grisel@ensta.org>
         Mathieu Blondel <mathieu@mblondel.org>

License: BSD 3 clause

## china {lead}
Load the Summer Palace photo

## <module>#assign:china~2 {lead}
Convert to floats instead of the default 8 bits integer coding. Dividing by
255 is important so that plt.imshow behaves works well on float data (need to
be in the range [0-1])

## <module>#assign:w, h, d {lead}
Load Image and transform to a 2D numpy array.

## <module>#call:print~3 {lead}
Get labels for all points

## recreate_image {doc}
Recreate the (compressed) image from the code book & labels

## <module>#call:plt.figure~1 {lead}
Display all results, alongside original image
