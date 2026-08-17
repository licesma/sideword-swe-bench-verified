---
style: plain
---

## page_not_found#decorator:requires_csrf_token {lead}
These views can be called when CsrfViewMiddleware.process_view() not run,
therefore need @requires_csrf_token in case the template needs
{% csrf_token %}.

## page_not_found {doc}

    Default 404 handler.

    Templates: :template:`404.html`
    Context:
        request_path
            The path of the requested URL (e.g., '/app/pages/bad_page/'). It's
            quoted to prevent a content injection attack.
        exception
            The message from the exception which triggered the 404 (if one was
            supplied), or the exception class name
    

## page_not_found#try~1 {lead}
Try to get an "interesting" exception message, if any (and not the ugly
Resolver404 dictionary)

## page_not_found#try~2/assign:content_type {trail}
Django will use 'text/html'.

## page_not_found#try~2/except:TemplateDoesNotExist/if:template_name != ERROR_404_TEMPLATE_NAME/raise {lead}
Reraise if it's a missing custom template.

## page_not_found#try~2/except:TemplateDoesNotExist/assign:template {lead}
Render template (even though there are no substitutions) to allow
inspecting the context in tests.

## server_error {doc}

    500 error handler.

    Templates: :template:`500.html`
    Context: None
    

## server_error#try/except:TemplateDoesNotExist/if:template_name != ERROR_500_TEMPLATE_NAME/raise {lead}
Reraise if it's a missing custom template.

## bad_request {doc}

    400 error handler.

    Templates: :template:`400.html`
    Context: None
    

## bad_request#try/except:TemplateDoesNotExist/if:template_name != ERROR_400_TEMPLATE_NAME/raise {lead}
Reraise if it's a missing custom template.

## bad_request#return {lead}
No exception content is passed to the template, to not disclose any sensitive information.

## permission_denied {doc}

    Permission denied (403) handler.

    Templates: :template:`403.html`
    Context:
        exception
            The message from the exception which triggered the 403 (if one was
            supplied).

    If the template does not exist, an Http403 response containing the text
    "403 Forbidden" (as per RFC 7231) will be returned.
    

## permission_denied#try/except:TemplateDoesNotExist/if:template_name != ERROR_403_TEMPLATE_NAME/raise {lead}
Reraise if it's a missing custom template.
