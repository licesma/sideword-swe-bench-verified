---
style: plain
---

## GroupAdmin.formfield_for_manytomany#if:db_field.name == 'permissions'/assign:kwargs['queryset'] {lead}
Avoid a major performance hit resolving permission names which
triggers a content_type load:

## UserAdmin.get_form {doc}

        Use special form during user creation
        

## UserAdmin.lookup_allowed#if:lookup.startswith('password') {lead}
See #20078: we don't want to allow any lookups involving passwords.

## UserAdmin._add_view#if:not self.has_change_permission(request) {lead}
It's an error for a user to have add permission but NOT change
permission for users. If we allowed such users to add users, they
could create superusers, which would mean they would essentially have
the permission to change users. To avoid the problem entirely, we
disallow users from adding users if they don't have change
permission.

## UserAdmin._add_view#if:not self.has_change_permission(request)/if:self.has_add_permission(request) and settings.DEBUG/raise:Http404 {lead}
Raise Http404 in debug mode so that the user gets a helpful
error message.

## UserAdmin.response_add {doc}

        Determines the HttpResponse for the add_view stage. It mostly defers to
        its superclass implementation but is customized because the User model
        has a slightly different workflow.
        

## UserAdmin.response_add#if:'_addanother' not in request.POST and IS_POPUP_VAR not in request.POST {lead}
We should allow further modification of the user just added i.e. the
'Save' button should behave like the 'Save and continue editing'
button except in two scenarios:
* The user has pressed the 'Save and add another' button
* We are adding a user in a popup
