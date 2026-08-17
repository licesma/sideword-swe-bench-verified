---
style: plain
---

## DEBUG_ENGINE {lead}
Minimal Django templates engine to render the error templates
regardless of the project's TEMPLATES setting.

## CallableSettingWrapper {doc}
 Object to wrap callable appearing in settings

    * Not to call in the debug page (#21345).
    * Not to break the debug page if the callable forbidding to set attributes (#23070).
    

## cleanse_setting {doc}
Cleanse an individual setting key/value of sensitive content.

    If the value is a dictionary, recursively cleanse the keys in
    that dictionary.
    

## cleanse_setting#try/except:TypeError/assign:cleansed {lead}
If the key isn't regex-able, just return as-is.

## cleanse_setting#if:callable(cleansed)/assign:cleansed {lead}
For fixing #21345 and #23070

## get_safe_settings {doc}
Returns a dictionary of the settings module, with sensitive settings blurred out.

## technical_500_response {doc}

    Create a technical server error response. The last three arguments are
    the values returned from sys.exc_info() and friends.
    

## get_default_exception_reporter_filter#return {lead}
Instantiate the default filter for the first time and cache it.

## ExceptionReporterFilter {doc}

    Base for all exception reporter filter classes. All overridable hooks
    contain lenient default behaviors.
    

## SafeExceptionReporterFilter {doc}

    Use annotations made by the sensitive_post_parameters and
    sensitive_variables decorators to filter out sensitive information.
    

## SafeExceptionReporterFilter.is_active {doc}

        This filter is to add safety in production environments (i.e. DEBUG
        is False). If DEBUG is True then your site is not safe anyway.
        This hook is provided as a convenience to easily activate or
        deactivate the filter on a per request basis.
        

## SafeExceptionReporterFilter.get_cleansed_multivaluedict {doc}

        Replaces the keys in a MultiValueDict marked as sensitive with stars.
        This mitigates leaking sensitive POST parameters if something like
        request.POST['nonexistent_key'] throws an exception (#21098).
        

## SafeExceptionReporterFilter.get_post_parameters {doc}

        Replaces the values of POST parameters marked as sensitive with
        stars (*********).
        

## SafeExceptionReporterFilter.get_post_parameters#if:request is None/else/if:self.is_active(request) and sensitive_post_parameters/if:sensitive_post_parameters == '__ALL__'/for:k, v in cleansed.items() {lead}
Cleanse all parameters.

## SafeExceptionReporterFilter.get_post_parameters#if:request is None/else/if:self.is_active(request) and sensitive_post_parameters/if:sensitive_post_parameters == '__ALL__'/else/for:param in sensitive_post_parameters {lead}
Cleanse only the specified parameters.

## SafeExceptionReporterFilter.cleanse_special_types#try/assign:is_multivalue_dict {lead}
If value is lazy or a complex object of another kind, this check
might raise an exception. isinstance checks that lazy
MultiValueDicts will have a return value.

## SafeExceptionReporterFilter.cleanse_special_types#if:is_multivalue_dict/assign:value {lead}
Cleanse MultiValueDicts (request.POST is the one we usually care about)

## SafeExceptionReporterFilter.get_traceback_frame_variables {doc}

        Replaces the values of variables marked as sensitive with
        stars (*********).
        

## SafeExceptionReporterFilter.get_traceback_frame_variables#assign:current_frame {lead}
Loop through the frame's callers to see if the sensitive_variables
decorator was used.

## SafeExceptionReporterFilter.get_traceback_frame_variables#while:current_frame is not None/if:current_frame.f_code.co_name == 'sensitive_variables_wrapper' and 'sensitive_variables_wrapper' in current_frame.f_locals/assign:wrapper {lead}
The sensitive_variables decorator was used, so we take note
of the sensitive variables' names.

## SafeExceptionReporterFilter.get_traceback_frame_variables#if:self.is_active(request) and sensitive_variables/if:sensitive_variables == '__ALL__'/for:name, value in tb_frame.f_locals.items() {lead}
Cleanse all variables

## SafeExceptionReporterFilter.get_traceback_frame_variables#if:self.is_active(request) and sensitive_variables/if:sensitive_variables == '__ALL__'/else/for:name, value in tb_frame.f_locals.items() {lead}
Cleanse specified variables

## SafeExceptionReporterFilter.get_traceback_frame_variables#if:self.is_active(request) and sensitive_variables/else/for:name, value in tb_frame.f_locals.items() {lead}
Potentially cleanse the request and any MultiValueDicts if they
are one of the frame variables.

## SafeExceptionReporterFilter.get_traceback_frame_variables#if:tb_frame.f_code.co_name == 'sensitive_variables_wrapper' and 'sensitive_variables_wrapper' in tb_frame.f_locals/assign:cleansed['func_args'] {lead}
For good measure, obfuscate the decorated function's arguments in
the sensitive_variables decorator's frame, in case the variables
associated with those arguments were meant to be obfuscated from
the decorated function's frame.

## ExceptionReporter {doc}

    A class to organize and coordinate reporting on exceptions.
    

## ExceptionReporter.__init__#if:isinstance(self.exc_type, six.string_types) {lead}
Handle deprecated string exceptions

## ExceptionReporter.get_traceback_data {doc}
Return a dictionary containing traceback information.

## ExceptionReporter.get_traceback_data#for:i, frame in enumerate(frames)/if:'vars' in frame/for:k, v in frame['vars']/if:isinstance(v, six.binary_type) {lead}
The force_escape filter assume unicode, make sure that works

## ExceptionReporter.get_traceback_data#for:i, frame in enumerate(frames)/if:'vars' in frame/for:k, v in frame['vars']/if:isinstance(v, six.binary_type)/assign:v/arg:'utf-8' {trail}
don't choke on non-utf-8 input

## ExceptionReporter.get_traceback_data#for:i, frame in enumerate(frames)/if:'vars' in frame/for:k, v in frame['vars']/if:len(v) > 4096 {lead}
Trim large blobs of data

## ExceptionReporter.get_traceback_data#if:self.exc_type {lead}
Check whether exception info is available

## ExceptionReporter.get_traceback_html {doc}
Return HTML version of debug 500 HTTP error page.

## ExceptionReporter.get_traceback_text {doc}
Return plain text version of debug 500 HTTP error page.

## ExceptionReporter._get_lines_from_file {doc}

        Returns context_lines before and after lineno from file.
        Returns (pre_context_lineno, pre_context, context_line, post_context).
        

## ExceptionReporter._get_lines_from_file#if:isinstance(source[0], six.binary_type) {lead}
If we just read the source from a file, or if the loader did not
apply tokenize.detect_encoding to decode the source into a Unicode
string, then we should do that ourselves.

## ExceptionReporter._get_lines_from_file#if:isinstance(source[0], six.binary_type)/for:line in source[:2]/assign:match {lead}
File coding may be specified. Match pattern from PEP-263
(http://www.python.org/dev/peps/pep-0263/)

## ExceptionReporter.get_traceback_frames#assign:exceptions {lead}
Get the exception and all its causes

## ExceptionReporter.get_traceback_frames#if:not exceptions {lead}
No exceptions were supplied to ExceptionReporter

## ExceptionReporter.get_traceback_frames#assign:exc_value~2 {lead}
In case there's just one exception (always in Python 2,
sometimes in Python 3), take the traceback from self.tb (Python 2
doesn't have a __traceback__ attribute on Exception)

## ExceptionReporter.get_traceback_frames#while:tb is not None/if:tb.tb_frame.f_locals.get('__traceback_hide__') {lead}
Support for __traceback_hide__ which is used by a few libraries
to hide internal frames.

## ExceptionReporter.get_traceback_frames#while:tb is not None/if:six.PY2 {lead}
If the traceback for current exception is consumed, try the
other exception.

## ExceptionReporter.format_exception {doc}

        Return the same data as from traceback.format_exception.
        

## technical_404_response {doc}
Create a technical 404 error response. The exception should be the Http404.

## technical_404_response#try~1/except:(IndexError, TypeError, KeyError)/assign:error_url {trail}
Trim leading slash

## technical_404_response#try~2/else {lead~1}
empty URLconf

## technical_404_response#try~2/else {lead~2}
default URLconf

## default_urlconf {doc}
Create an empty URLconf 404 error response.

## TECHNICAL_500_TEMPLATE {lead}

Templates are embedded in the file so that we know the error handler will
always work even if the template loader is broken.

