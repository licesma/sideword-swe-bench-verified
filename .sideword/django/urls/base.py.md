---
style: plain
---

## _prefixes {lead}
SCRIPT_NAME prefixes for each thread are stored here. If there's no entry for
the current thread (which is the only one we ever access), it is assumed to
be empty.

## _urlconfs {lead}
Overridden URLconfs for each thread are stored here.

## reverse#if:not isinstance(viewname, str)/else/for:ns in path/try~1 {lead}
Lookup the name to see if it could be an app identifier.

## reverse#if:not isinstance(viewname, str)/else/for:ns in path/try~1/if:current_ns and current_ns in app_list {lead}
Yes! Path part matches an app in the current Resolver.

## reverse#if:not isinstance(viewname, str)/else/for:ns in path/try~1/if:current_ns and current_ns in app_list/assign:ns {lead}
If we are reversing for a particular app, use that
namespace.

## reverse#if:not isinstance(viewname, str)/else/for:ns in path/try~1/if:current_ns and current_ns in app_list/elif:ns not in app_list/assign:ns {lead}
The name isn't shared by one of the instances (i.e.,
the default) so pick the first instance as the default.

## set_script_prefix {doc}

    Set the script prefix for the current thread.
    

## get_script_prefix {doc}

    Return the currently active script prefix. Useful for client code that
    wishes to construct their own URLs manually (although accessing the request
    instance is normally going to be a lot cleaner).
    

## clear_script_prefix {doc}

    Unset the script prefix for the current thread.
    

## set_urlconf {doc}

    Set the URLconf for the current thread (overriding the default one in
    settings). If urlconf_name is None, revert back to the default.
    

## get_urlconf {doc}

    Return the root URLconf to use for the current thread if it has been
    changed from the default one.
    

## is_valid_path {doc}

    Return the ResolverMatch if the given path resolves against the default URL
    resolver, False otherwise. This is a convenience method to make working
    with "is this a match?" cases easier, avoiding try...except blocks.
    

## translate_url {doc}

    Given a URL (absolute or relative), try to get its translated version in
    the `lang_code` language (either by i18n_patterns or by translated regex).
    Return the original URL if no translated version is found.
    

## translate_url#try/assign:match {lead}
URL may be encoded.
