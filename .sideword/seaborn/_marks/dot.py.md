---
style: plain
---

## DotBase._resolve_properties#if:isinstance(data, dict) {trail}
Properties for single dot

## DotBase._plot#for:_, data, ax in split_gen() {lead}
TODO Not backcompat with allowed (but nonfunctional) univariate plots
(That should be solved upstream by defaulting to "" for unset x/y?)
(Be mindful of xmin/xmax, etc!)

## Dot.pointsize#arg:6 {trail}
TODO rcParam?

## Dot.stroke#arg:.75 {trail}
TODO rcParam?

## Dot.edgewidth#arg:.5 {trail}
TODO rcParam?

## Dot._resolve_properties#if:not np.isscalar(filled)/assign:filled {lead}
Expand dims to use in np.where with rgba arrays

## Dot._resolve_properties#if:isinstance(main_color, tuple)/assign:main_color {lead}
TODO handle this in resolve_color

## Dots.marker {lead}
TODO retype marker as MappableMarker

## Dots.pointsize#arg:4 {trail}
TODO rcParam?

## Dots.stroke#arg:.75 {trail}
TODO rcParam?

## Dots.alpha#arg:1 {trail}
TODO auto alpha?

## Dots._resolve_properties#if:isinstance(fc, tuple)/else/assign:fc[:, 3] {trail}
TODO Is inplace mod a problem?
