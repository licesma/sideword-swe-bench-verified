---
style: plain
---

## <module> {doc}
Contains classes for generating hatch patterns.

## HatchPatternBase {doc}
The base class for a hatch pattern.

## Shapes.set_vertices_and_codes#if:not self.filled/assign:shape_vertices {lead}
Forward, then backward.

## _validate_hatch_pattern#if:hatch is not None/if:invalids/call:_api.warn_deprecated/arg:removal {trail}
one release after custom hatches (#20690)

## get_path {doc}

    Given a hatch specifier, *hatchpattern*, generates Path to render
    the hatch in a unit square.  *density* is the number of lines per
    unit square.
    
