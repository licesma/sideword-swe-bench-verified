---
style: plain
---

## _issubclass {doc}

    issubclass() variant that doesn't raise an exception if cls isn't a
    class.
    

## _contains_subclass {doc}

    Return whether or not a dotted class path (or a subclass of that class) is
    found in a list of candidate paths.
    

## _contains_subclass#for:path in candidate_paths/try/except:ImportError/continue {lead}
ImportErrors are raised elsewhere.

## check_dependencies {doc}

    Check that the admin's dependencies are correctly installed.
    

## BaseModelAdminChecks._check_autocomplete_fields {doc}

        Check that `autocomplete_fields` is a list or tuple of model fields.
        

## BaseModelAdminChecks._check_autocomplete_fields_item {doc}

        Check that an item in `autocomplete_fields` is a ForeignKey or a
        ManyToManyField and that the item has a related ModelAdmin with
        search_fields defined.
        

## BaseModelAdminChecks._check_raw_id_fields {doc}
 Check that `raw_id_fields` only contains field names that are listed
        on the model. 

## BaseModelAdminChecks._check_raw_id_fields_item {doc}
 Check an item of `raw_id_fields`, i.e. check that field named
        `field_name` exists in model `model` and is a ForeignKey or a
        ManyToManyField. 

## BaseModelAdminChecks._check_raw_id_fields_item#try/else/if:field.name != field_name {lead}
Using attname is not supported.

## BaseModelAdminChecks._check_fields {doc}
 Check that `fields` only refer to existing fields, doesn't contain
        duplicates. Check if at most one of `fields` and `fieldsets` is defined.
        

## BaseModelAdminChecks._check_fieldsets {doc}
 Check that fieldsets is properly formatted and doesn't contain
        duplicates. 

## BaseModelAdminChecks._check_fieldsets_item {doc}
 Check an item of `fieldsets`, i.e. check that this is a pair of a
        set name and a dictionary containing "fields" key. 

## BaseModelAdminChecks._check_field_spec {doc}
 `fields` should be an item of `fields` or an item of
        fieldset[1]['fields'] for any `fieldset` in `fieldsets`. It should be a
        field name or a tuple of field names. 

## BaseModelAdminChecks._check_field_spec_item#if:field_name in obj.readonly_fields/return {lead}
Stuff can be put in fields that isn't actually a model field if
it's in readonly_fields, readonly_fields will handle the
validation of such things.

## BaseModelAdminChecks._check_field_spec_item#if:field_name in obj.readonly_fields/else/try/except:FieldDoesNotExist/return {lead}
If we can't find a field on the model that matches, it could
be an extra field on the form.

## BaseModelAdminChecks._check_exclude {doc}
 Check that exclude is a sequence without duplicates. 

## BaseModelAdminChecks._check_exclude#if:obj.exclude is None {trail}
default value is None

## BaseModelAdminChecks._check_form {doc}
 Check that form subclasses BaseModelForm. 

## BaseModelAdminChecks._check_filter_vertical {doc}
 Check that filter_vertical is a sequence of field names. 

## BaseModelAdminChecks._check_filter_horizontal {doc}
 Check that filter_horizontal is a sequence of field names. 

## BaseModelAdminChecks._check_filter_item {doc}
 Check one item of `filter_vertical` or `filter_horizontal`, i.e.
        check that given field exists and is a ManyToManyField. 

## BaseModelAdminChecks._check_radio_fields {doc}
 Check that `radio_fields` is a dictionary. 

## BaseModelAdminChecks._check_radio_fields_key {doc}
 Check that a key of `radio_fields` dictionary is name of existing
        field and that the field is a ForeignKey or has `choices` defined. 

## BaseModelAdminChecks._check_radio_fields_value {doc}
 Check type of a value of `radio_fields` dictionary. 

## BaseModelAdminChecks._check_prepopulated_fields {doc}
 Check that `prepopulated_fields` is a dictionary containing allowed
        field types. 

## BaseModelAdminChecks._check_prepopulated_fields_key {doc}
 Check a key of `prepopulated_fields` dictionary, i.e. check that it
        is a name of existing field and the field is one of the allowed types.
        

## BaseModelAdminChecks._check_prepopulated_fields_value {doc}
 Check a value of `prepopulated_fields` dictionary, i.e. it's an
        iterable of existing fields. 

## BaseModelAdminChecks._check_prepopulated_fields_value_item {doc}
 For `prepopulated_fields` equal to {"slug": ("title",)},
        `field_name` is "title". 

## BaseModelAdminChecks._check_ordering {doc}
 Check that ordering refers to existing fields or is random. 

## BaseModelAdminChecks._check_ordering#if:obj.ordering is None {lead}
ordering = None

## BaseModelAdminChecks._check_ordering#if:obj.ordering is None {trail}
The default value is None

## BaseModelAdminChecks._check_ordering_item {doc}
 Check that `ordering` refers to existing fields. 

## BaseModelAdminChecks._check_ordering_item#if:field_name == '?' and len(obj.ordering) != 1/elif:LOOKUP_SEP in field_name/return {lead}
Skip ordering in the format field1__field2 (FIXME: checking
this format would be nice, but it's a little fiddly).

## BaseModelAdminChecks._check_readonly_fields {doc}
 Check that readonly_fields refers to proper attribute or field. 

## ModelAdminChecks._check_save_as {doc}
 Check save_as is a boolean. 

## ModelAdminChecks._check_save_on_top {doc}
 Check save_on_top is a boolean. 

## ModelAdminChecks._check_inlines {doc}
 Check all inline model admin classes. 

## ModelAdminChecks._check_inlines_item {doc}
 Check one inline model admin. 

## ModelAdminChecks._check_list_display {doc}
 Check that list_display only contains fields or usable attributes.
        

## ModelAdminChecks._check_list_display_links {doc}
 Check that list_display_links is a unique subset of list_display.
        

## ModelAdminChecks._check_list_display_links#if:obj.list_display_links is None/elif:obj.get_list_display.__func__ is ModelAdmin.get_list_display {lead}
Check only if ModelAdmin.get_list_display() isn't overridden.

## ModelAdminChecks._check_list_filter_item {doc}

        Check one item of `list_filter`, i.e. check if it is one of three options:
        1. 'field' -- a basic field filter, possibly w/ relationships (e.g.
           'field__rel')
        2. ('field', SomeFieldListFilter) - a field-based list filter class
        3. SomeListFilter - a non-field list filter class
        

## ModelAdminChecks._check_list_filter_item#if:callable(item) and not isinstance(item, models.Field)/if:not _issubclass(item, ListFilter) {lead}
If item is option 3, it should be a ListFilter...

## ModelAdminChecks._check_list_filter_item#if:callable(item) and not isinstance(item, models.Field)/if:not _issubclass(item, ListFilter)/elif:issubclass(item, FieldListFilter) {lead}
...  but not a FieldListFilter.

## ModelAdminChecks._check_list_filter_item#if:callable(item) and not isinstance(item, models.Field)/elif:isinstance(item, (tuple, list))/assign:field, list_filter_class {lead}
item is option #2

## ModelAdminChecks._check_list_filter_item#if:callable(item) and not isinstance(item, models.Field)/else/assign:field {lead}
item is option #1

## ModelAdminChecks._check_list_filter_item#if:callable(item) and not isinstance(item, models.Field)/else/try {lead}
Validate the field string

## ModelAdminChecks._check_list_select_related {doc}
 Check that list_select_related is a boolean, a list or a tuple. 

## ModelAdminChecks._check_list_per_page {doc}
 Check that list_per_page is an integer. 

## ModelAdminChecks._check_list_max_show_all {doc}
 Check that list_max_show_all is an integer. 

## ModelAdminChecks._check_list_editable {doc}
 Check that list_editable is a sequence of editable fields from
        list_display without first element. 

## ModelAdminChecks._check_list_editable_item#try/else/if:field_name not in obj.list_display/elif:obj.list_display[0] == field_name and not obj.list_display_links and obj.list_display_links is not None {lead}
If list_display[0] is in list_editable, check that
list_display_links is set. See #22792 and #26229 for use cases.

## ModelAdminChecks._check_search_fields {doc}
 Check search_fields is a sequence. 

## ModelAdminChecks._check_date_hierarchy {doc}
 Check that date_hierarchy refers to DateField or DateTimeField. 

## ModelAdminChecks._check_action_permission_methods {doc}

        Actions with an allowed_permission attribute require the ModelAdmin to
        implement a has_<perm>_permission() method for each permission.
        

## ModelAdminChecks._check_actions_uniqueness {doc}
Check that every action has a unique __name__.

## InlineModelAdminChecks._check_exclude_of_parent_model#assign:errors {lead}
Do not perform more specific checks if the base checks result in an
error.

## InlineModelAdminChecks._check_exclude_of_parent_model#if:self._check_relation(obj, parent_model) {lead}
Skip if `fk_name` is invalid.

## InlineModelAdminChecks._check_extra {doc}
 Check that extra is an integer. 

## InlineModelAdminChecks._check_max_num {doc}
 Check that max_num is an integer. 

## InlineModelAdminChecks._check_min_num {doc}
 Check that min_num is an integer. 

## InlineModelAdminChecks._check_formset {doc}
 Check formset is a subclass of BaseModelFormSet. 
