---
style: plain
---

## FixDecimalInputMixin.as_postgresql#assign:output_field {lead}
Cast FloatField to DecimalField as PostgreSQL doesn't support the
following function signatures:
- LOG(double, double)
- MOD(double, double)
