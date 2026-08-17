---
style: plain
---

## <module>#import:numpy {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## TransformType._from_tree_base_transform_members#if:"input_units_equivalencies" in node/if:not isinstance(model, CompoundModel) {lead}
this still writes eqs. for compound, but operates on each sub model

## TransformType._to_tree_base_transform_members#if:not isinstance(model, CompoundModel)~1 {lead}
model / parameter constraints

## TransformType.assert_equal#assert:a.name == b.name {lead}
TODO: If models become comparable themselves, remove this.

## TransformType.assert_equal#assert:a.get_bounding_box() == b.get_bounding_box() {lead}
TODO: Assert inverses are the same
assert the bounding_boxes are the same

## IdentityType.assert_equal#call:TransformType.assert_equal {lead}
TODO: If models become comparable themselves, remove this.

## ConstantType.from_tree_transform#if:cls.version < AsdfVersion("1.4.0")/return {lead}
The 'dimensions' property was added in 1.4.0,
previously all values were 1D.
