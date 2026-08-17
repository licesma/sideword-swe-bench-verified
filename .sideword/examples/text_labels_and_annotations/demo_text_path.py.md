---
style: plain
---

## <module> {doc}

======================
Using a text as a Path
======================

`~matplotlib.textpath.TextPath` creates a `.Path` that is the outline of the
characters of a text. The resulting path can be employed e.g. as a clip path
for an image.


## PathClippedImagePatch {doc}

    The given image is used to draw the face of the patch. Internally,
    it uses BboxImage whose clippath set to the path of the patch.

    FIXME : The result is currently dpi dependent.
    

## PathClippedImagePatch.set_facecolor {doc}
Simply ignore facecolor.

## PathClippedImagePatch.draw#call:self.bbox_image.set_clip_path {lead}
the clip path must be updated every draw. any solution? -JJ

## arr {lead}
EXAMPLE 1

## offsetbox {lead}
make offset box

## ao {lead}
make anchored offset box

## <module>#if:__name__ == "__main__"/for:usetex, ypos, string in [ (False, 0.25, r"textpath supports mathtext"), (True, 0.05, r"textpath supports \TeX"), ] {lead}
another text

## <module>#if:__name__ == "__main__"/assign:arr~2 {lead}
EXAMPLE 2

## <module>#if:__name__ == "__main__"/for:usetex, xpos, string in [ (False, 0.25, r"$\left[\sum_{n=1}^\infty\frac{-e^{i\pi}}{2^n}\right]$!"), (True, 0.75, r"$\displaystyle\left[\sum_{n=1}^\infty" r"\frac{-e^{i\pi}}{2^n}\right]$!"), ]/assign:offsetbox {lead}
make offset box

## <module>#if:__name__ == "__main__"/for:usetex, xpos, string in [ (False, 0.25, r"$\left[\sum_{n=1}^\infty\frac{-e^{i\pi}}{2^n}\right]$!"), (True, 0.75, r"$\displaystyle\left[\sum_{n=1}^\infty" r"\frac{-e^{i\pi}}{2^n}\right]$!"), ]/assign:ab {lead}
place the anchored offset box using AnnotationBbox
