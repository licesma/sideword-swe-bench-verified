---
style: plain
---

## flatpage {lead}
This view is called from FlatpageFallbackMiddleware.process_response
when a 404 is raised, which often means CsrfViewMiddleware.process_view
has not been called even if CsrfViewMiddleware is installed. So we need
to use @csrf_protect, in case the template needs {% csrf_token %}.
However, we can't just wrap this view; if no matching flatpage exists,
or a redirect is required for authentication, the 404 needs to be returned
without any CSRF checks. Therefore, we only
CSRF protect the internal implementation.

## flatpage {doc}

    Public interface to the flat page view.

    Models: `flatpages.flatpages`
    Templates: Uses the template defined by the ``template_name`` field,
        or :template:`flatpages/default.html` if template_name is not defined.
    Context:
        flatpage
            `flatpages.flatpages` object
    

## render_flatpage {doc}

    Internal interface to the flat page view.
    

## render_flatpage#if:f.registration_required and not request.user.is_authenticated {lead}
If registration is required for accessing this page, and the user isn't
logged in, redirect to the login page.

## render_flatpage#assign:f.title {lead}
To avoid having to always use the "|safe" filter in flatpage templates,
mark the title and content as already safe (since they are raw HTML
content in the first place).
