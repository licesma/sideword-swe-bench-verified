---
style: plain
---

## <module> {lead}
Copyright © 2009 Pierre Raybaut
Licensed under the terms of the MIT License
see the Matplotlib licenses directory for a copy of the license

## <module> {doc}
Module that provides a GUI-based editor for Matplotlib's figure options.

## figure_edit {doc}
Edit matplotlib figure options

## figure_edit#assign:sep/item:None~1 {trail}
separator

## figure_edit.convert_limits {lead}
Get / General

## figure_edit.convert_limits {doc}
Convert axis limits for correct input editors.

## figure_edit.convert_limits#return {lead}
Cast to builtin floats as they have nicer reprs.

## figure_edit#assign:xunits {lead}
Save the unit data

## figure_edit#assign:labeled_lines {lead}
Get / Curves

## figure_edit.prepare_data {doc}

        Prepare entry for FormLayout.

        *d* is a mapping of shorthands to style names (a single style may
        have multiple shorthands, in particular the shorthands `None`,
        `"None"`, `"none"` and `""` are synonyms); *init* is one shorthand
        of the initial style.

        This function returns an list suitable for initializing a
        FormLayout combobox, namely `[initial_name, (shorthand,
        style_name), (shorthand, style_name), ...]`.
        

## figure_edit.prepare_data#assign:name2short {lead}
Drop duplicate shorthands from dict (by overwriting them during
the dict comprehension).

## figure_edit.prepare_data#assign:short2name {lead}
Convert back to {shorthand: name}.

## figure_edit.prepare_data#assign:canonical_init {lead}
Find the kept shorthand for the style specified by init.

## figure_edit.prepare_data#return {lead}
Sort by representation and prepend the initial value.

## figure_edit#assign:has_curve {lead}
Is there a curve displayed?

## figure_edit#assign:labeled_mappables {lead}
Get ScalarMappables.

## figure_edit#for:label, mappable in labeled_mappables/if:hasattr(mappable, "get_interpolation") {trail}
Images.

## figure_edit#assign:has_sm {lead}
Is there a scalarmappable displayed?

## figure_edit.apply_callback {doc}
A callback to apply changes.

## figure_edit.apply_callback#assign:(title, xmin, xmax, xlabel, xscale, ymin, ymax, ylabel, yscale, generate_legend) {lead}
Set / General

## figure_edit.apply_callback#assign:axes.xaxis.converter {lead}
Restore the unit data

## figure_edit.apply_callback#for:index, curve in enumerate(curves) {lead}
Set / Curves

## figure_edit.apply_callback#for:index, mappable_settings in enumerate(mappables) {lead}
Set ScalarMappables.

## figure_edit.apply_callback#if:generate_legend {lead}
re-generate legend, if checkbox is checked

## figure_edit.apply_callback#assign:figure {lead}
Redraw
