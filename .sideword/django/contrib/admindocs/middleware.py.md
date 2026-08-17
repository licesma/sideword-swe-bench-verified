---
style: plain
---

## XViewMiddleware {doc}

    Add an X-View header to internal HEAD requests.
    

## XViewMiddleware.process_view {doc}

        If the request method is HEAD and either the IP is internal or the
        user is a logged-in staff member, return a response with an x-view
        header indicating the view function. This is used to lookup the view
        function for an arbitrary page.
        
