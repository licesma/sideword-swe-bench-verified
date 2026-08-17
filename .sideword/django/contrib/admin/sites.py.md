---
style: plain
---

## AdminSite {doc}

    An AdminSite object encapsulates an instance of the Django admin application, ready
    to be hooked in to your URLconf. Models are registered with the AdminSite using the
    register() method, and the get_urls() method can then be used to access Django view
    functions that present a full admin interface for the collection of registered
    models.
    

## AdminSite.site_title {lead}
Text to put at the end of each page's <title>.

## AdminSite.site_header {lead}
Text to put in each page's <h1>.

## AdminSite.index_title {lead}
Text to put at the top of the admin index page.

## AdminSite.site_url {lead}
URL for the "View site" link at the top of each admin page.

## AdminSite._registry {trail}
model_class class -> admin_class instance

## AdminSite.check {doc}

        Run the system checks on all ModelAdmins, except if they aren't
        customized at all.
        

## AdminSite.check#assign:app_configs/arg:app_configs {trail}
Speed up lookups below

## AdminSite.register {doc}

        Register the given model(s) with the given admin class.

        The model(s) should be Model classes, not instances.

        If an admin class isn't given, use ModelAdmin (the default admin
        options). If keyword arguments are given -- e.g., list_display --
        apply them as options to the admin class.

        If a model is already registered, raise AlreadyRegistered.

        If a model is abstract, raise ImproperlyConfigured.
        

## AdminSite.register#for:model in model_or_iterable/if:model in self._registry/if:registered_admin.endswith('.ModelAdmin')/assign:msg {lead}
Most likely registered without a ModelAdmin subclass.

## AdminSite.register#for:model in model_or_iterable/if:not model._meta.swapped {lead}
Ignore the registration if the model has been
swapped out.

## AdminSite.register#for:model in model_or_iterable/if:not model._meta.swapped/if:options {lead}
If we got **options then dynamically construct a subclass of
admin_class with those **options.

## AdminSite.register#for:model in model_or_iterable/if:not model._meta.swapped/if:options/assign:options['__module__'] {lead}
For reasons I don't quite understand, without a __module__
the created class appears to "live" in the wrong place,
which causes issues later on.

## AdminSite.register#for:model in model_or_iterable/if:not model._meta.swapped/assign:self._registry[model] {lead}
Instantiate the admin class to save in the registry

## AdminSite.unregister {doc}

        Unregister the given model(s).

        If a model isn't already registered, raise NotRegistered.
        

## AdminSite.is_registered {doc}

        Check if a model class is registered with this `AdminSite`.
        

## AdminSite.add_action {doc}

        Register an action to be available globally.
        

## AdminSite.disable_action {doc}

        Disable a globally-registered action. Raise KeyError for invalid names.
        

## AdminSite.get_action {doc}

        Explicitly get a registered global action whether it's enabled or
        not. Raise KeyError for invalid names.
        

## AdminSite.actions {doc}

        Get all the enabled actions as an iterable of (name, func).
        

## AdminSite.has_permission {doc}

        Return True if the given HttpRequest has permission to view
        *at least one* page in the admin site.
        

## AdminSite.admin_view {doc}

        Decorator to create an admin view attached to this ``AdminSite``. This
        wraps the view and provides permission checking by calling
        ``self.has_permission``.

        You'll want to use this from within ``AdminSite.get_urls()``:

            class MyAdminSite(AdminSite):

                def get_urls(self):
                    from django.urls import path

                    urls = super().get_urls()
                    urls += [
                        path('my_view/', self.admin_view(some_view))
                    ]
                    return urls

        By default, admin_views are marked non-cacheable using the
        ``never_cache`` decorator. If the view can be safely cached, set
        cacheable=True.
        

## AdminSite.admin_view.inner#if:not self.has_permission(request)/import:django.contrib.auth.views {lead}
Inner import to prevent django.contrib.admin (app) from
importing django.contrib.auth.models.User (unrelated model).

## AdminSite.admin_view#if:not getattr(view, 'csrf_exempt', False) {lead}
We add csrf_protect here so this function can be used as a utility
function for any view, without having to repeat 'csrf_protect'.

## AdminSite.get_urls#import:django.contrib.contenttypes {lead}
Since this module gets imported in the application's root package,
it cannot import models from other applications at the module level,
and django.contrib.contenttypes.views imports ContentType.

## AdminSite.get_urls#assign:urlpatterns {lead}
Admin-site-wide views.

## AdminSite.get_urls#assign:valid_app_labels {lead}
Add in each model's views, and create a list of valid URLS for the
app_index

## AdminSite.get_urls#if:valid_app_labels {lead}
If there were ModelAdmins registered, we should have a list of app
labels for which we need to allow access to the app_index view,

## AdminSite.each_context {doc}

        Return a dictionary of variables to put in the template context for
        *every* page in the admin site.

        For sites running on a subpath, use the SCRIPT_NAME value if site_url
        hasn't been customized.
        

## AdminSite.password_change {doc}

        Handle the "change password" task -- both form display and validation.
        

## AdminSite.password_change_done {doc}

        Display the "success" page after a password change.
        

## AdminSite.i18n_javascript {doc}

        Display the i18n JavaScript that the Django admin requires.

        `extra_context` is unused but present for consistency with the other
        admin views.
        

## AdminSite.logout {doc}

        Log out the user for the given HttpRequest.

        This should *not* assume the user is already logged in.
        

## AdminSite.logout#assign:defaults/key:extra_context/key:has_permission {lead}
Since the user isn't logged out at this point, the value of
has_permission must be overridden.

## AdminSite.login {doc}

        Display the login form for the given HttpRequest.
        

## AdminSite.login#if:request.method == 'GET' and self.has_permission(request)/assign:index_path {lead}
Already logged-in, redirect to admin index

## AdminSite.login#import:django.contrib.admin.forms {lead}
Since this module gets imported in the application's root package,
it cannot import models from other applications at the module level,
and django.contrib.admin.forms eventually imports User.

## AdminSite._build_app_dict {doc}

        Build the app dictionary. The optional `label` parameter filters models
        of a specific app.
        

## AdminSite._build_app_dict#for:model, model_admin in models.items()/if:True not in perms.values() {lead}
Check whether user has any perm for this module.
If so, add the module to the model_list.

## AdminSite.get_app_list {doc}

        Return a sorted list of all the installed apps that have been
        registered in this site.
        

## AdminSite.get_app_list#assign:app_list {lead}
Sort the apps alphabetically.

## AdminSite.get_app_list#for:app in app_list {lead}
Sort the models alphabetically within each app.

## AdminSite.index {doc}

        Display the main admin index page, which lists all of the installed
        apps that have been registered in this site.
        

## AdminSite.app_index#call:app_dict['models'].sort {lead}
Sort the models alphabetically within each app.

## site {lead}
This global object represents the default admin site, for the common case.
You can provide your own AdminSite using the (Simple)AdminConfig.default_site
attribute. You can also instantiate AdminSite in your own code to create a
custom admin site.
