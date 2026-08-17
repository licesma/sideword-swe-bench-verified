---
style: plain
---

## <module> {doc}

==============
Demo Text Path
==============

Use a text as `Path`. The tool that allows for such conversion is a
`~matplotlib.textpath.TextPath`. The resulting path can be employed
e.g. as a clip path for an image.


## PathClippedImagePatch {doc}

    The given image is used to draw the face of the patch. Internally,
    it uses BboxImage whose clippath set to the path of the patch.

    FIXME : The result is currently dpi dependent.
    

## PathClippedImagePatch.set_facecolor {doc}
simply ignore facecolor

## PathClippedImagePatch.draw#call:self.bbox_image.set_clip_path {lead}
the clip path must be updated every draw. any solution? -JJ

## ax {lead}
EXAMPLE 1

## offsetbox {lead~1}
p.set_clip_on(False)

## offsetbox {lead~2}
make offset box

## ao {lead}
make anchored offset box

## <module>#if:__name__ == "__main__"/import:matplotlib.patches {lead}
another text

## <module>#if:__name__ == "__main__"/assign:ax~2 {lead}
EXAMPLE 2

## <module>#if:__name__ == "__main__"/assign:offsetbox~2 {lead}
make offset box

## <module>#if:__name__ == "__main__"/assign:ab~2 {lead}
place the anchored offset box using AnnotationBbox

## <module>#if:__name__ == "__main__"/assign:ab~2 {post}
text_path.set_size(10)
