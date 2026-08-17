---
style: plain
---

## Path._plot#for:keys, data, ax in split_gen(keep_na=not self._sort)/if:Version(mpl.__version__) < Version("3.3.0") {lead}
https://github.com/matplotlib/matplotlib/pull/16692

## Path._legend_artist#if:Version(mpl.__version__) < Version("3.3.0") {lead}
https://github.com/matplotlib/matplotlib/pull/16692

## Path._handle_capstyle#if:vals["linestyle"][1] is None {lead}
Work around for this matplotlib issue:
https://github.com/matplotlib/matplotlib/issues/23437

## Paths.__post_init__#call:self.artist_kws.setdefault {lead}
LineCollection artists have a capstyle property but don't source its value
from the rc, so we do that manually here. Unfortunately, because we add
only one LineCollection, we have the use the same capstyle for all lines
even when they are dashed. It's a slight inconsistency, but looks fine IMO.

## Paths._setup_lines#for:keys, data, ax in split_gen(keep_na=not self._sort)/assign:xy {lead}
Column stack to avoid block consolidation

## Paths._plot#for:ax, ax_data in line_data.items()/call:ax.add_collection {lead}
Handle datalim update manually
https://github.com/matplotlib/matplotlib/issues/23129

## Range._setup_lines#for:keys, data, ax in split_gen(keep_na=not self._sort)/assign:vals {lead}
TODO better checks on what variables we have

## Range._setup_lines#for:keys, data, ax in split_gen(keep_na=not self._sort)/if:not set(data.columns) & {f"{other}min", f"{other}max"} {lead}
TODO what if only one exist?
