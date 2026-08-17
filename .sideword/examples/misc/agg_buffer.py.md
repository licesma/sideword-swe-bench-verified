---
style: plain
---

## <module> {doc}

==========
Agg Buffer
==========

Use backend agg to access the figure canvas as an RGB string and then
convert it to an array and pass it to Pillow for rendering.


## X {lead}
Convert to a NumPy array.

## <module>#import:PIL {lead}
Pass off to PIL.

## <module> {post}
Uncomment this line to display the image using ImageMagick's `display` tool.
im.show()
