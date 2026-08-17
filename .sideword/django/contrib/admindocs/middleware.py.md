---
style: plain
---

## XViewMiddleware {doc}

    Adds an X-View header to internal HEAD requests -- used by the documentation system.
    

## XViewMiddleware.process_view {doc}

        If the request method is HEAD and either the IP is internal or the
        user is a logged-in staff member, quickly return with an x-header
        indicating the view function.  This is used by the documentation module
        to lookup the view function for an arbitrary page.
        
