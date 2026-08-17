---
style: numpy
---

## <module> {doc}

Common functionality between the PDF and PS backends.


## get_glyphs_subset {doc}

    Subset a TTF font

    Reads the named fontfile and restricts the font to the characters.
    Returns a serialization of the subset font as file-like object.

    Parameters
    ----------
    symbol : str
        Path to the font file
    characters : str
        Continuous set of characters to include in subset
    

## get_glyphs_subset#assign:options.drop_tables {lead}
prevent subsetting FontForge Timestamp and other tables

## get_glyphs_subset#if:fontfile.endswith(".ttc") {lead}
if fontfile is a ttc, specify font number

## CharacterTracker {doc}

    Helper for font subsetting by the pdf and ps backends.

    Maintains a mapping of font paths to the set of character codepoints that
    are being used from that font.
    

## CharacterTracker.track {doc}
Record that string *s* is being typeset using font *font*.

## CharacterTracker.track_glyph {doc}
Record that codepoint *glyph* is being typeset using font *font*.

## RendererPDFPSBase.__init__ {lead}
The following attributes must be defined by the subclasses:
- _afm_font_dir
- _use_afm_rc_name

## RendererPDFPSBase.flipy#return {lead}
docstring inherited

## RendererPDFPSBase.flipy#return {trail}
y increases from bottom to top.

## RendererPDFPSBase.option_scale_image#return {lead}
docstring inherited

## RendererPDFPSBase.option_scale_image#return {trail}
PDF and PS support arbitrary image scaling.

## RendererPDFPSBase.option_image_nocomposite#return {lead}
docstring inherited
Decide whether to composite image based on rcParam value.

## RendererPDFPSBase.get_canvas_width_height#return {lead}
docstring inherited

## RendererPDFPSBase.get_text_width_height_descent#if:ismath == "TeX" {lead}
docstring inherited
