---
style: plain
---

## check_password {doc}

    Authenticates against Django's auth database

    mod_wsgi docs specify None, True, False as return value depending
    on whether the user exists and authenticates.
    

## check_password#call:db.reset_queries {lead}
db connection state is managed similarly to the wsgi handler
as mod_wsgi may call these functions outside of a request/response cycle

## groups_for_user {doc}

    Authorizes a user based on groups
    
