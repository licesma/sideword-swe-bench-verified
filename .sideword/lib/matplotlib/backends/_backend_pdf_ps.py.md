---
style: plain
---

## <module> {doc}

Common functionality between the PDF and PS backends.


## RendererPDFPSBase.flipy {lead}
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

## RendererPDFPSBase.get_text_width_height_descent#if:mpl.rcParams["text.usetex"] {lead}
docstring inherited
