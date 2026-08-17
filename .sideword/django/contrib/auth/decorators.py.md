---
style: plain
---

## user_passes_test {doc}

    Decorator for views that checks that the user passes the given test,
    redirecting to the log-in page if necessary. The test should be a callable
    that takes the user object and returns True if the user passes.
    

## user_passes_test.decorator._wrapped_view#assign:login_scheme, login_netloc {lead}
If the login url is the same scheme and net location then just
use the path as the "next" url.

## login_required {doc}

    Decorator for views that checks that the user is logged in, redirecting
    to the log-in page if necessary.
    

## permission_required {doc}

    Decorator for views that checks whether a user has a particular permission
    enabled, redirecting to the log-in page if necessary.
    If the raise_exception parameter is given the PermissionDenied exception
    is raised.
    

## permission_required.check_perms#if:user.has_perms(perms) {lead}
First check if the user has the permission (even anon users)

## permission_required.check_perms#if:raise_exception {lead}
In case the 403 handler should be called raise the exception

## permission_required.check_perms#return {lead}
As the last resort, show the login form
