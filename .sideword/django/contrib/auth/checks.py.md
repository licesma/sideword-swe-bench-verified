---
style: plain
---

## check_user_model#if:app_configs is None/else/for:app_config in app_configs/else/return {lead}
Checks might be run against a set of app configs that don't
include the specified user model. In this case we simply don't
perform the checks defined below.

## check_user_model#if:not isinstance(cls.REQUIRED_FIELDS, (list, tuple)) {lead}
Check that REQUIRED_FIELDS is a list

## check_user_model#if:cls.USERNAME_FIELD in cls.REQUIRED_FIELDS {lead}
Check that the USERNAME FIELD isn't included in REQUIRED_FIELDS.

## check_user_model#if:not cls._meta.get_field(cls.USERNAME_FIELD).unique and not any( constraint.fields == (cls.USERNAME_FIELD,) for constraint in cls._meta.total_unique_constraints ) {lead}
Check that the username field is unique

## check_models_permissions#for:model in models/assign:max_builtin_permission_name_length {lead}
Check builtin permission name length.

## check_models_permissions#for:model in models/assign:max_builtin_permission_codename_length {lead}
Check builtin permission codename length.

## check_models_permissions#for:model in models/for:codename, name in opts.permissions/if:len(name) > permission_name_max_length {lead}
Check custom permission name length.

## check_models_permissions#for:model in models/for:codename, name in opts.permissions/if:len(codename) > permission_codename_max_length {lead}
Check custom permission codename length.

## check_models_permissions#for:model in models/for:codename, name in opts.permissions/if:codename in builtin_permissions {lead}
Check custom permissions codename clashing.
