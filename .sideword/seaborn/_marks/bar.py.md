---
style: plain
---

## BarBase._make_patches#for:i in range(len(data))/if:not np.nan_to_num(row[val_dim]) {lead}
Skip bars with no value. It's possible we'll want to make this
an option (i.e so you have an artist for animating or annotating),
but let's keep things simple for now.

## BarBase._resolve_properties#if:isinstance(fc, tuple)/else/assign:fc[:, 3] {trail}
TODO Is inplace mod a problem?

## BarBase._legend_artist#assign:key~1 {lead}
TODO return some sensible default?

## Bar.edgestyle#arg:"-" {post}
pattern: MappableString = Mappable(None)  # TODO no Property yet

## Bar.baseline#arg:0 {trail}
TODO *is* this mappable?

## Bar._plot#for:_, data, ax in split_gen()/for:bar in bars/call:bar.set_linewidth {lead}
Because we are clipping the artist (see below), the edges end up
looking half as wide as they actually are. I don't love this clumsy
workaround, which is going to cause surprises if you work with the
artists directly. We may need to revisit after feedback.

## Bar._plot#for:_, data, ax in split_gen()/for:bar in bars/call:bar.set_clip_path {lead}
This is a bit of a hack to handle the fact that the edge lines are
centered on the actual extents of the bar, and overlap when bars are
stacked or dodged. We may discover that this causes problems and needs
to be revisited at some point. Also it should be faster to clip with
a bbox than a path, but I cant't work out how to get the intersection
with the axes bbox.

## Bar._plot#for:_, data, ax in split_gen()/for:bar in bars/if:self.artist_kws.get("clip_on", True)/call:bar.set_clip_box {lead}
It seems the above hack undoes the default axes clipping

## Bar._plot#for:_, data, ax in split_gen()/if:Version(mpl.__version__) >= Version("3.4.0") {lead}
Add a container which is useful for, e.g. Axes.bar_label

## Bars.edgestyle#arg:"-" {post}
pattern: MappableString = Mappable(None)  # TODO no Property yet

## Bars.baseline#arg:0 {trail}
TODO *is* this mappable?

## Bars._plot#for:ax, ax_patches in patches.items()/assign:xys {lead}
Workaround for matplotlib autoscaling bug
https://github.com/matplotlib/matplotlib/issues/11898
https://github.com/matplotlib/matplotlib/issues/23129
