---
style: plain
---

## LocaleMiddleware {doc}

    Parse a request and decide what translation object to install in the
    current thread context. This allows pages to be dynamically translated to
    the language the user desires (if the language is available).
    

## LocaleMiddleware.process_response#if:response.status_code == 404 and not language_from_path and i18n_patterns_used and prefixed_default_language/assign:language_path {lead}
Maybe the language code is missing in the URL? Try adding the
language prefix and redirecting to that URL.

## LocaleMiddleware.process_response#if:response.status_code == 404 and not language_from_path and i18n_patterns_used and prefixed_default_language/if:path_valid or path_needs_slash/assign:language_url {lead}
Insert language after the script prefix and before the
rest of the URL

## LocaleMiddleware.process_response#if:response.status_code == 404 and not language_from_path and i18n_patterns_used and prefixed_default_language/if:path_valid or path_needs_slash/assign:redirect {lead}
Redirect to the language-specific URL as detected by
get_language_from_request(). HTTP caches may cache this
redirect, so add the Vary header.
