---
style: plain
---

## <module>#import:numpy {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## ShiftType.assert_equal#call:TransformType.assert_equal {lead}
TODO: If models become comparable themselves, remove this.

## ScaleType.assert_equal#call:TransformType.assert_equal {lead}
TODO: If models become comparable themselves, remove this.

## MultiplyType.assert_equal#call:TransformType.assert_equal {lead}
TODO: If models become comparable themselves, remove this.

## PolynomialTypeBase.to_tree_transform#if:cls.version >= PolynomialTypeBase.DOMAIN_WINDOW_MIN_VERSION/if:ndim == 1 {lead}
Schema versions prior to 1.2 included an unrelated "domain"
property.  We can't serialize the new domain values with those
versions because they don't validate.

## PolynomialTypeBase.assert_equal#call:TransformType.assert_equal {lead}
TODO: If models become comparable themselves, remove this.

## PolynomialTypeBase.assert_equal#if:cls.version > PolynomialTypeBase.DOMAIN_WINDOW_MIN_VERSION/if:isinstance(a, modeling.models.Polynomial1D) {lead}
Schema versions prior to 1.2 are known not to serialize
domain or window.

## OrthoPolynomialType.assert_equal#call:TransformType.assert_equal {lead}
TODO: If models become comparable themselves, remove this.
There should be a more elegant way of doing this

## Linear1DType.assert_equal#call:TransformType.assert_equal {lead}
TODO: If models become comparable themselves, remove this.
