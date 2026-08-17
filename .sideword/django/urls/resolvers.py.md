---
style: plain
---

## <module> {doc}

This module converts requested URLs to callback view functions.

URLResolver is the main class here. Its resolve() method takes a URL (as
a string) and returns a ResolverMatch object which provides access to all
attributes of the resolved URL match.


## ResolverMatch.app_names {lead}
If a URLRegexResolver doesn't have a namespace or app_name, it passes
in an empty value.

## ResolverMatch._func_path {lead}
A class-based view

## ResolverMatch.__init__#if:not hasattr(func, '__name__')/else/assign:self._func_path {lead}
A function-based view

## get_ns_resolver#assign:pattern {lead}
Build a namespaced resolver for the given parent URLconf pattern.
This makes it possible to have captured parameters in the parent
URLconf pattern.

## LocaleRegexDescriptor.__get__ {doc}

        Return a compiled regular expression based on the active language.
        

## LocaleRegexDescriptor.__get__#assign:pattern {lead}
As a performance optimization, if the given regex string is a regular
string (not a lazily-translated string proxy), compile it once and
avoid per-language compilation.

## CheckURLMixin.describe {doc}

        Format the URL pattern for display in warning messages.
        

## CheckURLMixin._check_pattern_startswith_slash {doc}

        Check that the pattern does not begin with a forward slash.
        

## CheckURLMixin._check_pattern_startswith_slash#if:not settings.APPEND_SLASH/return {lead}
Skip check as it can be useful to start a URL pattern with a slash
when APPEND_SLASH=False.

## RegexPattern.match#if:match/assign:kwargs~1 {lead}
If there are any named groups, use those as kwargs, ignoring
non-named groups. Otherwise, pass all non-named arguments as
positional arguments.

## RegexPattern._compile {doc}
Compile and return the given regular expression.

## _route_to_regex {doc}

    Convert a path pattern into a regular expression. Return the regular
    expression and a dictionary mapping the capture names to the converters.
    For example, 'foo/<int:pk>' returns '^foo\\/(?P<pk>[0-9]+)'
    and {'pk': <django.urls.converters.IntConverter>}.
    

## _route_to_regex#while:True/if:raw_converter is None/assign:raw_converter {lead}
If a converter isn't specified, the default is `str`.

## RoutePattern.match#if:match/assign:kwargs {lead}
RoutePattern doesn't allow non-named groups so args are ignored.

## LocalePrefixPattern.regex#return {lead}
This is only used by reverse() and cached in _reverse_dict.

## URLPattern.callback {trail}
the view

## URLPattern._check_pattern_name {doc}

        Check that the pattern name does not contain a colon.
        

## URLPattern.resolve#if:match/call:kwargs.update {lead}
Pass any extra_kwargs as **kwargs.

## URLPattern.lookup_str {doc}

        A string that identifies the view (e.g. 'path.to.view_function' or
        'path.to.ClassBasedView').
        

## URLResolver.urlconf_name {lead}
urlconf_name is the dotted Python path to the module defining
urlpatterns. It may also be an object with an urlpatterns attribute
or urlpatterns itself.

## URLResolver._callback_strs {lead}
set of dotted paths to all functions and classes that are used in
urlpatterns

## URLResolver.__repr__#if:isinstance(self.urlconf_name, list) and self.urlconf_name/assign:urlconf_repr {lead}
Don't bother to output the whole list, it can be huge

## URLResolver._check_custom_error_handlers#for:status_code, num_parameters in [(400, 2), (403, 2), (404, 2), (500, 1)] {lead}
All handlers take (request, exception) arguments except handler500
which takes (request).

## URLResolver._populate#if:getattr(self._local, 'populating', False) {lead}
Short-circuit if called recursively in this thread to prevent
infinite recursion. Concurrent threads may call this at the same
time and will need to continue, so set 'populating' on a
thread-local variable.

## URLResolver._populate#try/for:url_pattern in reversed(self.url_patterns)/if:isinstance(url_pattern, URLPattern)/else {trail}
url_pattern is a URLResolver.

## URLResolver._join_route {doc}
Join two routes, without the starting ^ in the second route.

## URLResolver.resolve#assign:path/arg:path {trail}
path may be a reverse_lazy object

## URLResolver.resolve#if:match/for:pattern in self.url_patterns/try/else/if:sub_match/assign:sub_match_dict {lead}
Merge captured arguments in match with submatch

## URLResolver.resolve#if:match/for:pattern in self.url_patterns/try/else/if:sub_match/call:sub_match_dict.update {lead}
Update the sub_match_dict with the kwargs from the sub_match.

## URLResolver.resolve#if:match/for:pattern in self.url_patterns/try/else/if:sub_match/assign:sub_match_args {lead}
If there are *any* named groups, ignore all non-named groups.
Otherwise, pass all non-named arguments as positional arguments.

## URLResolver.url_patterns#assign:patterns {lead}
urlconf_module might be a valid set of patterns, so we default to it

## URLResolver.resolve_error_handler#if:not callback/import:django.conf {lead}
No handler specified in file; use lazy import, since
django.conf.urls imports this file.

## URLResolver._reverse_with_prefix#for:possibility, pattern, defaults, converters in possibilities/for:result, params in possibility/assign:text_candidate_subs {lead}
Convert the candidate subs to text using Converter.to_url().

## URLResolver._reverse_with_prefix#for:possibility, pattern, defaults, converters in possibilities/for:result, params in possibility/assign:candidate_pat {lead}
WSGI provides decoded URLs, without %xx escapes, and the URL
resolver operates on such URLs. First substitute arguments
without quoting to build a decoded URL and look for a match.
Then, if we have a match, redo the substitution with quoted
arguments in order to return a properly encoded URL.

## URLResolver._reverse_with_prefix#for:possibility, pattern, defaults, converters in possibilities/for:result, params in possibility/if:re.search('^%s%s' % (re.escape(_prefix), pattern), candidate_pat % text_candidate_subs)/assign:url {lead}
safe characters from `pchar` definition of RFC 3986

## URLResolver._reverse_with_prefix#for:possibility, pattern, defaults, converters in possibilities/for:result, params in possibility/if:re.search('^%s%s' % (re.escape(_prefix), pattern), candidate_pat % text_candidate_subs)/return {lead}
Don't allow construction of scheme relative urls.

## URLResolver._reverse_with_prefix#assign:m {lead}
lookup_view can be URL name or callable, but callables are not
friendly in error messages.
