---
style: plain
---

## get_content_type_for_model#import:django.contrib.contenttypes.models {lead}
Since this module gets imported in the application's root package,
it cannot import models from other applications at the module level.

## FORMFIELD_FOR_DBFIELD_DEFAULTS {lead}
Defaults for formfield_overrides. ModelAdmin subclasses can change this
by adding to ModelAdmin.formfield_overrides.

## BaseModelAdmin {doc}
Functionality common to both ModelAdmin and InlineAdmin.

## BaseModelAdmin.__init__#assign:overrides {lead}
Merge FORMFIELD_FOR_DBFIELD_DEFAULTS with the formfield_overrides
rather than simply overwriting.

## BaseModelAdmin.formfield_for_dbfield {doc}

        Hook for specifying the form Field instance for a given database Field
        instance.

        If kwargs are given, they're passed to the form Field's constructor.
        

## BaseModelAdmin.formfield_for_dbfield#if:db_field.choices {lead}
If the field specifies choices, we don't need to look for special
admin widgets - we just need to use a select widget of some kind.

## BaseModelAdmin.formfield_for_dbfield#if:isinstance(db_field, (models.ForeignKey, models.ManyToManyField)) {lead}
ForeignKey or ManyToManyFields

## BaseModelAdmin.formfield_for_dbfield#if:isinstance(db_field, (models.ForeignKey, models.ManyToManyField))/if:db_field.__class__ in self.formfield_overrides {lead}
Combine the field kwargs with any options for formfield_overrides.
Make sure the passed in **kwargs override anything in
formfield_overrides because **kwargs is more specific, and should
always win.

## BaseModelAdmin.formfield_for_dbfield#if:isinstance(db_field, (models.ForeignKey, models.ManyToManyField))/if:isinstance(db_field, models.ForeignKey) {lead}
Get the correct formfield.

## BaseModelAdmin.formfield_for_dbfield#if:isinstance(db_field, (models.ForeignKey, models.ManyToManyField))/if:formfield and db_field.name not in self.raw_id_fields {lead}
For non-raw_id fields, wrap the widget with a wrapper that adds
extra HTML -- the "add other" interface -- to the end of the
rendered output. formfield can be None if it came from a
OneToOneField with parent_link=True or a M2M intermediary.

## BaseModelAdmin.formfield_for_dbfield#for:klass in db_field.__class__.mro() {lead}
If we've got overrides for the formfield defined, use 'em. **kwargs
passed to formfield_for_dbfield override the defaults.

## BaseModelAdmin.formfield_for_dbfield#return {lead}
For any other type of field, just call its formfield() method.

## BaseModelAdmin.formfield_for_choice_field {doc}

        Get a form Field for a database Field that has declared choices.
        

## BaseModelAdmin.formfield_for_choice_field#if:db_field.name in self.radio_fields {lead}
If the field is named as a radio_field, use a RadioSelect

## BaseModelAdmin.formfield_for_choice_field#if:db_field.name in self.radio_fields/if:'widget' not in kwargs {lead}
Avoid stomping on custom widget/choices arguments.

## BaseModelAdmin.get_field_queryset {doc}

        If the ModelAdmin specifies ordering, the queryset should respect that
        ordering.  Otherwise don't specify the queryset, let the field decide
        (return None in that case).
        

## BaseModelAdmin.formfield_for_foreignkey {doc}

        Get a form Field for a ForeignKey.
        

## BaseModelAdmin.formfield_for_manytomany {doc}

        Get a form Field for a ManyToManyField.
        

## BaseModelAdmin.formfield_for_manytomany#if:not db_field.remote_field.through._meta.auto_created {lead}
If it uses an intermediary model that isn't auto created, don't show
a field in admin.

## BaseModelAdmin.get_autocomplete_fields {doc}

        Return a list of ForeignKey and/or ManyToMany fields which should use
        an autocomplete widget.
        

## BaseModelAdmin.get_view_on_site_url#if:callable(self.view_on_site)/elif:hasattr(obj, 'get_absolute_url')/return {lead}
use the ContentType lookup if view_on_site is True

## BaseModelAdmin.get_empty_value_display {doc}

        Return the empty_value_display set on ModelAdmin or AdminSite.
        

## BaseModelAdmin.get_exclude {doc}

        Hook for specifying exclude.
        

## BaseModelAdmin.get_fields {doc}

        Hook for specifying fields.
        

## BaseModelAdmin.get_fields#assign:form {lead}
_get_form_for_get_fields() is implemented in subclasses.

## BaseModelAdmin.get_fieldsets {doc}

        Hook for specifying fieldsets.
        

## BaseModelAdmin.get_inlines {doc}
Hook for specifying custom inlines.

## BaseModelAdmin.get_ordering {doc}

        Hook for specifying field ordering.
        

## BaseModelAdmin.get_ordering#return {trail}
otherwise we might try to *None, which is bad ;)

## BaseModelAdmin.get_readonly_fields {doc}

        Hook for specifying custom readonly fields.
        

## BaseModelAdmin.get_prepopulated_fields {doc}

        Hook for specifying custom prepopulated fields.
        

## BaseModelAdmin.get_queryset {doc}

        Return a QuerySet of all model instances that can be edited by the
        admin site. This is used by changelist_view.
        

## BaseModelAdmin.get_queryset#assign:ordering {lead}
TODO: this should be handled by some parameter to the ChangeList.

## BaseModelAdmin.get_sortable_by {doc}
Hook for specifying which fields can be sorted in the changelist.

## BaseModelAdmin.lookup_allowed#for:fk_lookup in model._meta.related_fkey_lookups {lead}
Check FKey lookups that are allowed, so that popups produced by
ForeignKeyRawIdWidget, on the basis of ForeignKey.limit_choices_to,
are allowed to work.

## BaseModelAdmin.lookup_allowed#for:fk_lookup in model._meta.related_fkey_lookups/if:callable(fk_lookup) {lead}
As ``limit_choices_to`` can be a callable, invoke it here.

## BaseModelAdmin.lookup_allowed#for:part in lookup.split(LOOKUP_SEP)/try/except:FieldDoesNotExist/break {lead}
Lookups on nonexistent fields are ok, since they're ignored
later.

## BaseModelAdmin.lookup_allowed#for:part in lookup.split(LOOKUP_SEP)/if:not prev_field or (prev_field.is_relation and field not in prev_field.get_path_info()[-1].target_fields) {lead}
It is allowed to filter on values that would be found from local
model anyways. For example, if you filter on employee__department__id,
then the id value would be found already from employee__department_id.

## BaseModelAdmin.lookup_allowed#for:part in lookup.split(LOOKUP_SEP)/if:not getattr(field, 'get_path_info', None)/break {lead}
This is not a relational field, so further parts
must be transforms.

## BaseModelAdmin.lookup_allowed#if:len(relation_parts) <= 1/return {lead}
Either a local field filter, or no fields at all.

## BaseModelAdmin.lookup_allowed#return {lead}
Is it a valid relational lookup?

## BaseModelAdmin.to_field_allowed {doc}

        Return True if the model associated with this admin should be
        allowed to be referenced by the specified field.
        

## BaseModelAdmin.to_field_allowed#if:field.primary_key {lead}
Always allow referencing the primary key since it's already possible
to get this information from the change view URL.

## BaseModelAdmin.to_field_allowed#for:many_to_many in opts.many_to_many {lead}
Allow reverse relationships to models defining m2m fields if they
target the specified field.

## BaseModelAdmin.to_field_allowed#assign:registered_models {lead}
Make sure at least one of the models registered for this site
references this field through a FK or a M2M relationship.

## BaseModelAdmin.has_add_permission {doc}

        Return True if the given request has permission to add an object.
        Can be overridden by the user in subclasses.
        

## BaseModelAdmin.has_change_permission {doc}

        Return True if the given request has permission to change the given
        Django model instance, the default implementation doesn't examine the
        `obj` parameter.

        Can be overridden by the user in subclasses. In such case it should
        return True if the given request has permission to change the `obj`
        model instance. If `obj` is None, this should return True if the given
        request has permission to change *any* object of the given type.
        

## BaseModelAdmin.has_delete_permission {doc}

        Return True if the given request has permission to change the given
        Django model instance, the default implementation doesn't examine the
        `obj` parameter.

        Can be overridden by the user in subclasses. In such case it should
        return True if the given request has permission to delete the `obj`
        model instance. If `obj` is None, this should return True if the given
        request has permission to delete *any* object of the given type.
        

## BaseModelAdmin.has_view_permission {doc}

        Return True if the given request has permission to view the given
        Django model instance. The default implementation doesn't examine the
        `obj` parameter.

        If overridden by the user in subclasses, it should return True if the
        given request has permission to view the `obj` model instance. If `obj`
        is None, it should return True if the request has permission to view
        any object of the given type.
        

## BaseModelAdmin.has_module_permission {doc}

        Return True if the given request has any permission in the given
        app label.

        Can be overridden by the user in subclasses. In such case it should
        return True if the given request has permission to view the module on
        the admin index page and access the module's index page. Overriding it
        does not restrict access to the add, change or delete views. Use
        `ModelAdmin.has_(add|change|delete)_permission` for that.
        

## ModelAdmin {doc}
Encapsulate all admin options and functionality for a given model.

## ModelAdmin.add_form_template {lead}
Custom templates (designed to be over-ridden in subclasses)

## ModelAdmin.actions {lead}
Actions

## ModelAdmin.get_urls#return/item:path('<path:object_id>/', wrap(RedirectView.as_view( pattern_name='%s:%s_%s_change' % ((self.admin_site.name,) + info) ))) {lead}
For backwards compatibility (was the change url before 1.9)

## ModelAdmin.get_model_perms {doc}

        Return a dict of all perms for this model. This dict has the keys
        ``add``, ``change``, ``delete``, and ``view`` mapping to the True/False
        for each of those actions.
        

## ModelAdmin.get_form {doc}

        Return a Form class for use in the admin add view. This is used by
        add_view and change_view.
        

## ModelAdmin.get_form#if:change and hasattr(request, 'user') and not self.has_change_permission(request, obj) {lead}
Exclude all fields if it's a change form and the user doesn't have
the change permission.

## ModelAdmin.get_form#if:excluded is None and hasattr(self.form, '_meta') and self.form._meta.exclude/call:exclude.extend {lead}
Take the custom ModelForm's Meta.exclude into account only if the
ModelAdmin doesn't define its own.

## ModelAdmin.get_form#assign:exclude~2 {lead}
if exclude is an empty list we pass None to be consistent with the
default on modelform_factory

## ModelAdmin.get_form#assign:new_attrs {lead}
Remove declared form fields which are in readonly_fields.

## ModelAdmin.get_changelist {doc}

        Return the ChangeList class for use on the changelist page.
        

## ModelAdmin.get_changelist_instance {doc}

        Return a `ChangeList` instance based on `request`. May raise
        `IncorrectLookupParameters`.
        

## ModelAdmin.get_changelist_instance#if:self.get_actions(request) {lead}
Add the action checkboxes if any actions are available.

## ModelAdmin.get_object {doc}

        Return an instance matching the field and value provided, the primary
        key is used if no field is provided. Return ``None`` if no match is
        found or the object_id fails validation.
        

## ModelAdmin.get_changelist_form {doc}

        Return a Form class for use in the Formset on the changelist page.
        

## ModelAdmin.get_changelist_formset {doc}

        Return a FormSet class for use on the changelist page if list_editable
        is used.
        

## ModelAdmin.get_formsets_with_inlines {doc}

        Yield formsets and the corresponding inlines.
        

## ModelAdmin.log_addition {doc}

        Log that an object has been successfully added.

        The default implementation creates an admin LogEntry object.
        

## ModelAdmin.log_change {doc}

        Log that an object has been successfully changed.

        The default implementation creates an admin LogEntry object.
        

## ModelAdmin.log_deletion {doc}

        Log that an object will be deleted. Note that this method must be
        called before the deletion.

        The default implementation creates an admin LogEntry object.
        

## ModelAdmin.action_checkbox {doc}

        A list_display column containing a checkbox widget.
        

## ModelAdmin._get_base_actions {doc}
Return the list of actions, prior to any request-based filtering.

## ModelAdmin._get_base_actions#assign:base_actions~2 {lead}
get_action might have returned None, so filter any of those out.

## ModelAdmin._get_base_actions#for:(name, func) in self.admin_site.actions {lead}
Gather actions from the admin site first

## ModelAdmin._get_base_actions#call:actions.extend {lead}
Add actions from this ModelAdmin.

## ModelAdmin._filter_actions_by_permissions {doc}
Filter out any actions that the user doesn't have access to.

## ModelAdmin.get_actions {doc}

        Return a dictionary mapping the names of all actions for this
        ModelAdmin to a tuple of (callable, name, description) for each action.
        

## ModelAdmin.get_actions#if:self.actions is None or IS_POPUP_VAR in request.GET {lead}
If self.actions is set to None that means actions are disabled on
this page.

## ModelAdmin.get_action_choices {doc}

        Return a list of choices for use in a form object.  Each choice is a
        tuple (name, description).
        

## ModelAdmin.get_action {doc}

        Return a given action from a parameter, which can either be a callable,
        or the name of a method on the ModelAdmin.  Return is a tuple of
        (callable, name, description).
        

## ModelAdmin.get_action#if:callable(action) {lead}
If the action is a callable, just use it.

## ModelAdmin.get_action#if:callable(action)/elif:hasattr(self.__class__, action) {lead}
Next, look for a method. Grab it off self.__class__ to get an unbound
method instead of a bound one; this ensures that the calling
conventions are the same for functions and methods.

## ModelAdmin.get_action#if:callable(action)/else {lead}
Finally, look for a named method on the admin site

## ModelAdmin.get_list_display {doc}

        Return a sequence containing the fields to be displayed on the
        changelist.
        

## ModelAdmin.get_list_display_links {doc}

        Return a sequence containing the fields to be displayed as links
        on the changelist. The list_display parameter is the list of fields
        returned by get_list_display().
        

## ModelAdmin.get_list_display_links#if:self.list_display_links or self.list_display_links is None or not list_display/else/return {lead}
Use only the first item in list_display as link

## ModelAdmin.get_list_filter {doc}

        Return a sequence containing the fields to be displayed as filters in
        the right sidebar of the changelist page.
        

## ModelAdmin.get_list_select_related {doc}

        Return a list of fields to add to the select_related() part of the
        changelist items query.
        

## ModelAdmin.get_search_fields {doc}

        Return a sequence containing the fields to be searched whenever
        somebody submits a search query.
        

## ModelAdmin.get_search_results {doc}

        Return a tuple containing a queryset to implement the search
        and a boolean indicating if the results may contain duplicates.
        

## ModelAdmin.get_search_results.construct_search {lead}
Apply keyword searches.

## ModelAdmin.get_search_results.construct_search#assign:opts {lead}
Use field_name if it includes a lookup.

## ModelAdmin.get_search_results.construct_search#assign:prev_field {lead}
Go through the fields, following all relations.

## ModelAdmin.get_search_results.construct_search#for:path_part in lookup_fields/try/except:FieldDoesNotExist/if:prev_field and prev_field.get_lookup(path_part) {lead}
Use valid query lookups.

## ModelAdmin.get_search_results.construct_search#for:path_part in lookup_fields/try/else/if:hasattr(field, 'get_path_info')/assign:opts {lead}
Update opts to follow the relation.

## ModelAdmin.get_search_results.construct_search#return {lead}
Otherwise, use the field with icontains.

## ModelAdmin.get_preserved_filters {doc}

        Return the preserved filters querystring.
        

## ModelAdmin.construct_change_message {doc}

        Construct a JSON structure describing changes from a changed object.
        

## ModelAdmin.message_user {doc}

        Send a message to the user. The default implementation
        posts a message using the django.contrib.messages backend.

        Exposes almost the same API as messages.add_message(), but accepts the
        positional arguments in a different order to maintain backwards
        compatibility. For convenience, it accepts the `level` argument as
        a string rather than the usual level number.
        

## ModelAdmin.message_user#if:not isinstance(level, int)/try {lead}
attempt to get the level if passed a string

## ModelAdmin.save_form {doc}

        Given a ModelForm return an unsaved instance. ``change`` is True if
        the object is being changed, and False if it's being added.
        

## ModelAdmin.save_model {doc}

        Given a model instance save it to the database.
        

## ModelAdmin.delete_model {doc}

        Given a model instance delete it from the database.
        

## ModelAdmin.delete_queryset {doc}
Given a queryset, delete it from the database.

## ModelAdmin.save_formset {doc}

        Given an inline formset save it to the database.
        

## ModelAdmin.save_related {doc}

        Given the ``HttpRequest``, the parent ``ModelForm`` instance, the
        list of inline formsets and a boolean value based on whether the
        parent is being added or changed, save the related objects to the
        database. Note that at this point save_form() and save_model() have
        already been called.
        

## ModelAdmin.response_add {doc}

        Determine the HttpResponse for the add_view stage.
        

## ModelAdmin.response_add#if:self.has_change_permission(request, obj) {lead}
Add a link to the object's change form if the user can edit the obj.

## ModelAdmin.response_add#assign:msg_dict {post}
Here, we distinguish between different save types by checking for
the presence of keys in request.POST.

## ModelAdmin.response_add#if:IS_POPUP_VAR in request.POST/return/arg:{ 'popup_response_data': popup_response_data, } {post}
Redirecting after "Save as new".

## ModelAdmin.response_change {doc}

        Determine the HttpResponse for the change_view stage.
        

## ModelAdmin.response_post_save_add {doc}

        Figure out where to redirect after the 'Save' button has been pressed
        when adding a new object.
        

## ModelAdmin.response_post_save_change {doc}

        Figure out where to redirect after the 'Save' button has been pressed
        when editing an existing object.
        

## ModelAdmin.response_action {doc}

        Handle an admin action. This is called if a request is POSTed to the
        changelist; it returns an HttpResponse if the action was handled, and
        None otherwise.
        

## ModelAdmin.response_action#try~1 {lead}
There can be multiple action forms on the page (at the top
and bottom of the change list, for example). Get the action
whose button was pushed.

## ModelAdmin.response_action#assign:data {lead}
Construct the action form.

## ModelAdmin.response_action#try~2 {lead}
Use the action whose button was pushed

## ModelAdmin.response_action#try~2/except:IndexError/pass {lead}
If we didn't get an action from the chosen form that's invalid
POST data, so by deleting action it'll fail the validation check
below. So no need to do anything here

## ModelAdmin.response_action#if:action_form.is_valid() {lead}
If the form's valid we can handle the action.

## ModelAdmin.response_action#if:action_form.is_valid()/assign:selected {lead}
Get the list of selected PKs. If nothing's selected, we can't
perform an action on it, so bail. Except we want to perform
the action explicitly on all objects.

## ModelAdmin.response_action#if:action_form.is_valid()/if:not selected and not select_across/assign:msg {lead}
Reminder that something needs to be selected or nothing will happen

## ModelAdmin.response_action#if:action_form.is_valid()/if:not select_across/assign:queryset {lead}
Perform the action only on the selected objects

## ModelAdmin.response_action#if:action_form.is_valid()/if:isinstance(response, HttpResponseBase) {lead}
Actions may return an HttpResponse-like object, which will be
used as the response from the POST. If not, we'll be a good
little HTTP citizen and redirect back to the changelist page.

## ModelAdmin.response_delete {doc}

        Determine the HttpResponse for the delete_view stage.
        

## ModelAdmin.get_inline_formsets#assign:can_edit_parent {lead}
Edit permissions on parent model are required for editable inlines.

## ModelAdmin.get_inline_formsets#for:inline, formset in zip(inline_instances, formsets)/if:can_edit_parent/else/assign:has_add_permission {lead}
Disable all edit-permissions, and overide formset settings.

## ModelAdmin.get_changeform_initial_data {doc}

        Get the initial form data from the request's GET params.
        

## ModelAdmin.get_changeform_initial_data#for:k in initial/if:isinstance(f, models.ManyToManyField) {lead}
We have to special-case M2Ms as a list of comma-separated PKs.

## ModelAdmin._get_obj_does_not_exist_redirect {doc}

        Create a message informing the user that the object doesn't exist
        and return a redirect to the admin index page.
        

## ModelAdmin._changeform_view#assign:adminForm/arg:self.get_prepopulated_fields(request, obj) if add or self.has_change_permission(request, obj) else {} {lead}
Clear prepopulated fields on a view-only form to avoid a crash.

## ModelAdmin._changeform_view#if:request.method == 'POST' and not form_validated and "_saveasnew" in request.POST {lead}
Hide the "Save" and "Save and continue" buttons if "Save as New" was
previously chosen to prevent the interface from getting confusing.

## ModelAdmin._changeform_view#if:request.method == 'POST' and not form_validated and "_saveasnew" in request.POST/assign:add {lead}
Use the change template instead of the add template.

## ModelAdmin._get_edited_object_pks {doc}
Return POST data values of list_editable primary keys.

## ModelAdmin._get_list_editable_queryset {doc}

        Based on POST data, return a queryset of the objects that were edited
        via list_editable.
        

## ModelAdmin._get_list_editable_queryset#try/except:ValidationError/return {lead}
Disable the optimization if the POST data was tampered with.

## ModelAdmin.changelist_view {doc}

        The 'change list' admin view for this model.
        

## ModelAdmin.changelist_view#try/except:IncorrectLookupParameters/if:ERROR_FLAG in request.GET {lead}
Wacky lookup parameters were given, so redirect to the main
changelist page, without parameters, and pass an 'invalid=1'
parameter via the query string. If wacky parameters were given
and the 'invalid=1' parameter was already in the query string,
something is screwed up with the database, so display an error
page.

## ModelAdmin.changelist_view#assign:action_failed {lead}
If the request was POSTed, this might be a bulk action or a bulk
edit. Try to look up an action or confirmation first, but if this
isn't an action the POST will fall through to the bulk edit check,
below.

## ModelAdmin.changelist_view#if:actions and request.method == 'POST' and 'index' in request.POST and '_save' not in request.POST {lead}
Actions with no confirmation

## ModelAdmin.changelist_view#if:actions and request.method == 'POST' and helpers.ACTION_CHECKBOX_NAME in request.POST and 'index' not in request.POST and '_save' not in request.POST {lead}
Actions with confirmation

## ModelAdmin.changelist_view#if:action_failed/return {lead}
Redirect back to the changelist page to avoid resubmitting the
form if the user refreshes the browser or uses the "No, take
me back" button on the action confirmation page.

## ModelAdmin.changelist_view#assign:formset {lead}
If we're allowing changelist editing, we need to construct a formset
for the changelist given all the fields to be edited. Then we'll
use the formset to validate/process POSTed data.

## ModelAdmin.changelist_view#if:request.method == 'POST' and cl.list_editable and '_save' in request.POST {lead}
Handle POSTed bulk-edit data.

## ModelAdmin.changelist_view#if:request.method == 'POST' and cl.list_editable and '_save' in request.POST/elif:cl.list_editable and self.has_change_permission(request) {lead}
Handle GET -- construct a formset for display.

## ModelAdmin.changelist_view#if:formset {lead}
Build the list of media to be used by the formset.

## ModelAdmin.changelist_view#if:actions {lead}
Build the action form and populate it with available actions.

## ModelAdmin.get_deleted_objects {doc}

        Hook for customizing the delete process for the delete view and the
        "delete selected" action.
        

## ModelAdmin._delete_view {doc}
The 'delete' admin view for this model.

## ModelAdmin._delete_view#assign:deleted_objects, model_count, perms_needed, protected {lead}
Populate deleted_objects, a data structure of all related objects that
will also be deleted.

## ModelAdmin._delete_view#if:request.POST and not protected {trail}
The user has confirmed the deletion.

## ModelAdmin.history_view {doc}
The 'history' admin view for this model.

## ModelAdmin.history_view#assign:model {lead}
First check if the user can see this history.

## ModelAdmin.history_view#assign:opts {lead}
Then get the history for this object.

## ModelAdmin._create_formsets {doc}
Helper function to generate formsets for add/change_view.

## ModelAdmin._create_formsets.user_deleted_form {doc}
Return whether or not the user deleted the form.

## ModelAdmin._create_formsets#for:FormSet, inline in self.get_formsets_with_inlines(*get_formsets_args)/if:not inline.has_change_permission(request, obj if change else None) {lead}
Bypass validation of each view-only inline form (since the form's
data won't be in request.POST), unless the form was deleted.

## InlineModelAdmin {doc}

    Options for inline editing of ``model`` instances.

    Provide ``fk_name`` to specify the attribute name of the ``ForeignKey``
    from ``model`` to its parent. This is required if ``model`` has more than
    one ``ForeignKey`` to its parent.
    

## InlineModelAdmin.get_extra {doc}
Hook for customizing the number of extra inline forms.

## InlineModelAdmin.get_min_num {doc}
Hook for customizing the min number of inline forms.

## InlineModelAdmin.get_max_num {doc}
Hook for customizing the max number of extra inline forms.

## InlineModelAdmin.get_formset {doc}
Return a BaseInlineFormSet class for use in admin add/change views.

## InlineModelAdmin.get_formset#if:excluded is None and hasattr(self.form, '_meta') and self.form._meta.exclude/call:exclude.extend {lead}
Take the custom ModelForm's Meta.exclude into account only if the
InlineModelAdmin doesn't define its own.

## InlineModelAdmin.get_formset#assign:exclude~2 {lead}
If exclude is an empty list we use None, since that's the actual
default.

## InlineModelAdmin.get_formset.DeleteProtectedModelForm.hand_clean_DELETE {doc}

                We don't validate the 'DELETE' field itself because on
                templates it's not rendered using the field information, but
                just using a generic "deletion_field" of the InlineModelAdmin.
                

## InlineModelAdmin.get_formset.DeleteProtectedModelForm.hand_clean_DELETE#if:self.cleaned_data.get(DELETION_FIELD_NAME, False)/if:collector.protected/for:p in collector.protected/call:objs.append/arg:_('%(class_name)s %(instance)s') % { 'class_name': p._meta.verbose_name, 'instance': p} {lead}
suitable to be an item in a list.

## InlineModelAdmin.get_formset.DeleteProtectedModelForm.has_changed#if:not can_change and not self.instance._state.adding {lead}
Protect against unauthorized edits.

## InlineModelAdmin._has_any_perms_for_target_model {doc}

        This method is called only when the ModelAdmin's model is for an
        ManyToManyField's implicit through model (if self.opts.auto_created).
        Return True if the user has any of the given permissions ('add',
        'change', etc.) for the model that points to the through model.
        

## InlineModelAdmin._has_any_perms_for_target_model#for:field in opts.fields {lead}
Find the target model of an auto-created many-to-many relationship.

## InlineModelAdmin.has_add_permission#if:self.opts.auto_created/return {lead}
Auto-created intermediate models don't have their own
permissions. The user needs to have the change permission for the
related model in order to be able to do anything with the
intermediate model.

## InlineModelAdmin.has_change_permission#if:self.opts.auto_created/return {lead}
Same comment as has_add_permission().

## InlineModelAdmin.has_delete_permission#if:self.opts.auto_created/return {lead}
Same comment as has_add_permission().

## InlineModelAdmin.has_view_permission#if:self.opts.auto_created/return {lead}
Same comment as has_add_permission(). The 'change' permission
also implies the 'view' permission.
