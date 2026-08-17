---
style: plain
---

## AccessMixin {doc}

    Abstract CBV mixin that gives access mixins the same customizable
    functionality.
    

## AccessMixin.get_login_url {doc}

        Override this method to override the login_url attribute.
        

## AccessMixin.get_permission_denied_message {doc}

        Override this method to override the permission_denied_message attribute.
        

## AccessMixin.get_redirect_field_name {doc}

        Override this method to override the redirect_field_name attribute.
        

## LoginRequiredMixin {doc}

    CBV mixin which verifies that the current user is authenticated.
    

## PermissionRequiredMixin {doc}

    CBV mixin which verifies that the current user has all specified
    permissions.
    

## PermissionRequiredMixin.get_permission_required {doc}

        Override this method to override the permission_required attribute.
        Must return an iterable.
        

## PermissionRequiredMixin.has_permission {doc}

        Override this method to customize the way permissions are checked.
        

## UserPassesTestMixin {doc}

    CBV Mixin that allows you to define a test function which must return True
    if the current user can access the view.
    

## UserPassesTestMixin.get_test_func {doc}

        Override this method to use a different test_func method.
        
