---
style: plain
---

## SessionMiddleware.process_response {doc}

        If request.session was modified, or if the configuration is to save the
        session every time, save the changes and set a session cookie or delete
        the session cookie if the session has been emptied.
        

## SessionMiddleware.process_response#try/else/if:settings.SESSION_COOKIE_NAME in request.COOKIES and empty {lead}
First check if we need to delete this cookie.
The session should be deleted only if the session is entirely empty

## SessionMiddleware.process_response#try/else/if:settings.SESSION_COOKIE_NAME in request.COOKIES and empty/else/if:(modified or settings.SESSION_SAVE_EVERY_REQUEST) and not empty/if:response.status_code != 500 {lead}
Save the session data and refresh the client cookie.
Skip session save for 500 responses, refs #3881.
