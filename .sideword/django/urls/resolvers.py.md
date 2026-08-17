---
style: plain
---

## <module> {doc}

This module converts requested URLs to callback view functions.

RegexURLResolver is the main class here. Its resolve() method takes a URL (as
a string) and returns a ResolverMatch object which provides access to all
attributes of the resolved URL match.


## ResolverMatch.app_names {lead}
If a URLRegexResolver doesn't have a namespace or app_name, it passes
in an empty value.

## ResolverMatch._func_path {lead}
A class-based view

## ResolverMatch.__init__#if:not hasattr(func, '__name__')/else/assign:self._func_path {lead}
A function-based view

## get_ns_resolver#assign:ns_resolver {lead}
Build a namespaced resolver for the given parent URLconf pattern.
This makes it possible to have captured parameters in the parent
URLconf pattern.

## LocaleRegexProvider {doc}

    A mixin to provide a default regex property which can vary by active
    language.
    

## LocaleRegexProvider._regex {lead}
regex is either a string representing a regular expression, or a
translatable string (using ugettext_lazy) representing a regular
expression.

## LocaleRegexProvider.regex {doc}

        Return a compiled regular expression based on the activate language.
        

## LocaleRegexProvider.describe {doc}

        Format the URL pattern for display in warning messages.
        

## LocaleRegexProvider._check_pattern_startswith_slash {doc}

        Check that the pattern does not begin with a forward slash.
        

## LocaleRegexProvider._check_pattern_startswith_slash#if:not settings.APPEND_SLASH/return {lead}
Skip check as it can be useful to start a URL pattern with a slash
when APPEND_SLASH=False.

## RegexURLPattern.callback {trail}
the view

## RegexURLPattern._check_pattern_name {doc}

        Check that the pattern name does not contain a colon.
        

## RegexURLPattern.resolve#if:match/assign:kwargs {lead}
If there are any named groups, use those as kwargs, ignoring
non-named groups. Otherwise, pass all non-named arguments as
positional arguments.

## RegexURLPattern.resolve#if:match/call:kwargs.update {lead}
In both cases, pass any extra_kwargs as **kwargs.

## RegexURLPattern.lookup_str {doc}

        A string that identifies the view (e.g. 'path.to.view_function' or
        'path.to.ClassBasedView').
        

## RegexURLPattern.lookup_str#while:isinstance(callback, functools.partial) {lead}
Python 3.5 collapses nested partials, so can change "while" to "if"
when it's the minimum supported version.

## RegexURLPattern.lookup_str#if:not hasattr(callback, '__name__')/else/return {lead}
PY2 does not support __qualname__

## RegexURLResolver.urlconf_name {lead}
urlconf_name is the dotted Python path to the module defining
urlpatterns. It may also be an object with an urlpatterns attribute
or urlpatterns itself.

## RegexURLResolver._callback_strs {lead}
set of dotted paths to all functions and classes that are used in
urlpatterns

## RegexURLResolver.__repr__#if:isinstance(self.urlconf_name, list) and len(self.urlconf_name)/assign:urlconf_repr {lead}
Don't bother to output the whole list, it can be huge

## RegexURLResolver._check_include_trailing_dollar {doc}

        Check that include is not used with a regex ending with a dollar.
        

## RegexURLResolver._populate#if:getattr(self._local, 'populating', False) {lead}
Short-circuit if called recursively in this thread to prevent
infinite recursion. Concurrent threads may call this at the same
time and will need to continue, so set 'populating' on a
thread-local variable.

## RegexURLResolver.resolve#assign:path/arg:path {trail}
path may be a reverse_lazy object

## RegexURLResolver.resolve#if:match/for:pattern in self.url_patterns/try/else/if:sub_match/assign:sub_match_dict {lead}
Merge captured arguments in match with submatch

## RegexURLResolver.resolve#if:match/for:pattern in self.url_patterns/try/else/if:sub_match/assign:sub_match_args {lead}
If there are *any* named groups, ignore all non-named groups.
Otherwise, pass all non-named arguments as positional arguments.

## RegexURLResolver.url_patterns#assign:patterns {lead}
urlconf_module might be a valid set of patterns, so we default to it

## RegexURLResolver.resolve_error_handler#if:not callback/import:django.conf {lead}
No handler specified in file; use lazy import, since
django.conf.urls imports this file.

## RegexURLResolver._reverse_with_prefix#for:possibility, pattern, defaults in possibilities/for:result, params in possibility/assign:candidate_pat {lead}
WSGI provides decoded URLs, without %xx escapes, and the URL
resolver operates on such URLs. First substitute arguments
without quoting to build a decoded URL and look for a match.
Then, if we have a match, redo the substitution with quoted
arguments in order to return a properly encoded URL.

## RegexURLResolver._reverse_with_prefix#for:possibility, pattern, defaults in possibilities/for:result, params in possibility/if:re.search('^%s%s' % (re.escape(_prefix), pattern), candidate_pat % candidate_subs, re.UNICODE)/assign:url {lead}
safe characters from `pchar` definition of RFC 3986

## RegexURLResolver._reverse_with_prefix#for:possibility, pattern, defaults in possibilities/for:result, params in possibility/if:re.search('^%s%s' % (re.escape(_prefix), pattern), candidate_pat % candidate_subs, re.UNICODE)/if:url.startswith('//') {lead}
Don't allow construction of scheme relative urls.

## RegexURLResolver._reverse_with_prefix#assign:m {lead}
lookup_view can be URL name or callable, but callables are not
friendly in error messages.

## LocaleRegexURLResolver {doc}

    A URL resolver that always matches the active language code as URL prefix.

    Rather than taking a regex argument, we just override the ``regex``
    function to always return the active language-code as regex.
    
