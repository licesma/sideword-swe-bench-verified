---
style: plain
---

## GenericInlineModelAdminChecks._check_exclude_of_parent_model#return {lead}
There's no FK to exclude, so no exclusion checks are required.

## GenericInlineModelAdminChecks._check_relation#param:self {post}
There's no FK, but we do need to confirm that the ct_field and ct_fk_field are valid,
and that they are part of a GenericForeignKey.

## GenericInlineModelAdminChecks._check_relation#if:len(gfks) == 0/else/try~1 {lead}
Check that the ct_field and ct_fk_fields exist

## GenericInlineModelAdminChecks._check_relation#if:len(gfks) == 0/else/for:gfk in gfks {lead}
There's one or more GenericForeignKeys; make sure that one of them
uses the right ct_field and ct_fk_field.

## GenericInlineModelAdmin.get_formset#if:self.exclude is None and hasattr(self.form, '_meta') and self.form._meta.exclude/call:exclude.extend {lead}
Take the custom ModelForm's Meta.exclude into account only if the
GenericInlineModelAdmin doesn't define its own.
