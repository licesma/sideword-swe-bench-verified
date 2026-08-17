---
style: plain
---

## BaseDatabaseValidation {doc}
Encapsulate backend-specific validation.

## BaseDatabaseValidation.check_field#if:hasattr(self, 'check_field_type') and not getattr(field, 'remote_field', None) {lead}
Backends may implement a check_field_type() method.

## BaseDatabaseValidation.check_field#assign:errors {post}
Ignore any related fields.

## BaseDatabaseValidation.check_field#if:hasattr(self, 'check_field_type') and not getattr(field, 'remote_field', None)/assign:db_supports_all_required_features {lead}
Ignore fields with unsupported features.

## BaseDatabaseValidation.check_field#if:hasattr(self, 'check_field_type') and not getattr(field, 'remote_field', None)/if:db_supports_all_required_features/if:field_type is not None {lead}
Ignore non-concrete fields.
