---
style: plain
---

## JSONField.from_db_value#if:isinstance(expression, KeyTransform) and not isinstance(value, str) {lead}
Some backends (SQLite at least) extract non-string values in their
SQL datatypes.

## compile_json_path#for:key_transform in key_transforms/try/except:ValueError {trail}
non-integer

## HasKeyLookup.as_sql#if:isinstance(self.lhs, KeyTransform) {lead}
Process JSON path from the left-hand side.

## HasKeyLookup.as_sql#assign:rhs {lead}
Process JSON path from the right-hand side.

## HasKeyLookup.as_sql#if:self.logical_operator {lead}
Add condition for each key.

## HasKeyLookup.as_oracle#return {lead}
Add paths directly into SQL because path expressions cannot be passed
as bind variables on Oracle.

## CaseInsensitiveMixin {doc}

    Mixin to allow case-insensitive comparison of JSON values on MySQL.
    MySQL handles strings used in JSON context using the utf8mb4_bin collation.
    Because utf8mb4_bin is a binary collation, comparison of JSON values is
    case-sensitive.
    

## JSONExact.process_rhs#if:rhs == '%s' and rhs_params == [None] {lead}
Treat None lookup values as null.

## KeyTransform.preprocess_lhs#if:connection.vendor == 'oracle'/assign:key_transforms {lead}
Escape string-formatting.

## KeyTransformTextLookupMixin {doc}

    Mixin for combining with a lookup expecting a text lhs from a JSONField
    key lookup. On PostgreSQL, make use of the ->> operator instead of casting
    key values to text and performing the lookup on the resulting
    representation.
    

## KeyTransformIsNull.as_oracle {lead}
key__isnull=False is the same as has_key='key'

## KeyTransformIsNull.as_oracle#assign:lhs, lhs_params, _ {lead}
Column doesn't have a key or IS NULL.

## KeyTransformExact.as_oracle#if:rhs_params == ['null']/assign:has_key_expr {lead}
Field has key and it's NULL.
