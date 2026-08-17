---
style: plain
---

## AreaBase._plot#for:keys, data, ax in split_gen()/assign:fc {lead}
TODO should really move this logic into resolve_color

## Area.baseline {lead}
TODO should this be settable / mappable?

## Area._postprocess_artist#call:artist.set_linewidth {lead}
TODO copying a lot of code from Bar, let's abstract this
See comments there, I am not going to repeat them too

## Band._standardize_coordinate_parameters#assign:other {lead}
dv = {"x": "y", "y": "x"}[orient]
TODO assert that all(ymax >= ymin)?
TODO what if only one exist?
