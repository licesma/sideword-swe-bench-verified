---
style: plain
---

## <module> {doc}

===============
Font properties
===============

This example lists the attributes of an `FT2Font` object, which describe global
font properties.  For individual character metrics, use the `Glyph` object, as
returned by `load_char`.


## font#arg:os.path.join(matplotlib.get_data_path(), 'fonts/ttf/DejaVuSans-Oblique.ttf') {lead}
Use a font shipped with Matplotlib.

## <module>#call:print~1/arg:'Num faces :' {trail}
number of faces in file

## <module>#call:print~2/arg:'Num glyphs :' {trail}
number of glyphs in the face

## <module>#call:print~3/arg:'Family name :' {trail}
face family name

## <module>#call:print~4/arg:'Style name :' {trail}
face style name

## <module>#call:print~5/arg:'PS name :' {trail}
the postscript name

## <module>#call:print~6/arg:'Num fixed :' {trail}
number of embedded bitmap in face

## <module>#if:font.scalable {lead}
the following are only available if face.scalable

## <module>#if:font.scalable/call:print~1 {lead}
the face global bounding box (xmin, ymin, xmax, ymax)

## <module>#if:font.scalable/call:print~2 {lead}
number of font units covered by the EM

## <module>#if:font.scalable/call:print~3 {lead}
the ascender in 26.6 units

## <module>#if:font.scalable/call:print~4 {lead}
the descender in 26.6 units

## <module>#if:font.scalable/call:print~5 {lead}
the height in 26.6 units

## <module>#if:font.scalable/call:print~6 {lead}
maximum horizontal cursor advance

## <module>#if:font.scalable/call:print~7 {lead}
same for vertical layout

## <module>#if:font.scalable/call:print~8 {lead}
vertical position of the underline bar

## <module>#if:font.scalable/call:print~9 {lead}
vertical thickness of the underline
