---
style: plain
---

## <module> {doc}

Default Django settings. Override these with settings in the module pointed to
by the DJANGO_SETTINGS_MODULE environment variable.


## gettext_noop {lead}
This is defined here as a do-nothing function because we can't import
django.utils.translation -- that module depends on the settings.

## DEBUG {lead}
\###################
CORE             #
\###################

## DEBUG_PROPAGATE_EXCEPTIONS {lead}
Whether the framework should propagate raw exceptions rather than catching
them. This is useful under some testing situations and should never be used
on a live site.

## ADMINS {lead}
People who get code error notifications.
In the format [('Full Name', 'email@example.com'), ('Full Name', 'anotheremail@example.com')]

## INTERNAL_IPS {lead}
List of IP addresses, as strings, that:
  * See debug comments, when DEBUG is true
  * Receive x-headers

## ALLOWED_HOSTS {lead}
Hosts/domain names that are valid for this site.
"*" matches anything, ".example.com" matches example.com and all subdomains

## TIME_ZONE {lead}
Local time zone for this installation. All choices can be found here:
https://en.wikipedia.org/wiki/List_of_tz_zones_by_name (although not all
systems may support all possibilities). When USE_TZ is True, this is
interpreted as the default user time zone.

## USE_TZ {lead}
If you set this to True, Django will use timezone-aware datetimes.

## USE_DEPRECATED_PYTZ {lead}
RemovedInDjango50Warning: It's a transitional setting helpful in migrating
from pytz tzinfo to ZoneInfo(). Set True to continue using pytz tzinfo
objects during the Django 4.x release cycle.

## LANGUAGE_CODE {lead}
Language code for this installation. All choices can be found here:
http://www.i18nguy.com/unicode/language-identifiers.html

## LANGUAGES {lead}
Languages we provide translations for, out of the box.

## LANGUAGES_BIDI {lead}
Languages using BiDi (right-to-left) layout

## USE_I18N {lead}
If you set this to False, Django will make some optimizations so as not
to load the internationalization machinery.

## LANGUAGE_COOKIE_NAME {lead}
Settings for language cookie

## USE_L10N {lead}
If you set this to True, Django will format dates, numbers and calendars
according to user current locale.

## MANAGERS {lead}
Not-necessarily-technical managers of the site. They get broken link
notifications and other various emails.

## DEFAULT_CHARSET {lead}
Default charset to use for all HttpResponse objects, if a MIME type isn't
manually specified. It's used to construct the Content-Type header.

## SERVER_EMAIL {lead}
Email address that error messages come from.

## DATABASES {lead}
Database connection info. If left empty, will default to the dummy backend.

## DATABASE_ROUTERS {lead}
Classes used to implement DB routing behavior.

## EMAIL_BACKEND {lead}
The email backend to use. For possible shortcuts see django.core.mail.
The default is to use the SMTP backend.
Third-party backends can be specified by providing a Python path
to a module that defines an EmailBackend class.

## EMAIL_HOST {lead}
Host for sending email.

## EMAIL_PORT {lead}
Port for sending email.

## EMAIL_USE_LOCALTIME {lead}
Whether to send SMTP 'Date' header in the local time zone or in UTC.

## EMAIL_HOST_USER {lead}
Optional SMTP authentication information for EMAIL_HOST.

## INSTALLED_APPS {lead}
List of strings representing installed apps.

## FORM_RENDERER {lead}
Default form rendering class.

## DEFAULT_FROM_EMAIL {lead}
Default email address to use for various automated correspondence from
the site managers.

## EMAIL_SUBJECT_PREFIX {lead}
Subject-line prefix for email messages send with django.core.mail.mail_admins
or ...mail_managers.  Make sure to include the trailing space.

## APPEND_SLASH {lead}
Whether to append trailing slashes to URLs.

## PREPEND_WWW {lead}
Whether to prepend the "www." subdomain to URLs that don't have it.

## FORCE_SCRIPT_NAME {lead}
Override the server-derived value of SCRIPT_NAME

## DISALLOWED_USER_AGENTS {lead}
List of compiled regular expression objects representing User-Agent strings
that are not allowed to visit any page, systemwide. Use this for bad
robots/crawlers. Here are a few examples:
    import re
    DISALLOWED_USER_AGENTS = [
        re.compile(r'^NaverBot.*'),
        re.compile(r'^EmailSiphon.*'),
        re.compile(r'^SiteSucker.*'),
        re.compile(r'^sohu-search'),
    ]

## IGNORABLE_404_URLS {lead}
List of compiled regular expression objects representing URLs that need not
be reported by BrokenLinkEmailsMiddleware. Here are a few examples:
   import re
   IGNORABLE_404_URLS = [
       re.compile(r'^/apple-touch-icon.*\.png$'),
       re.compile(r'^/favicon.ico$'),
       re.compile(r'^/robots.txt$'),
       re.compile(r'^/phpmyadmin/'),
       re.compile(r'\.(cgi|php|pl)$'),
   ]

## SECRET_KEY {lead}
A secret key for this particular Django installation. Used in secret-key
hashing algorithms. Set this in your settings, or Django will complain
loudly.

## DEFAULT_FILE_STORAGE {lead}
Default file storage mechanism that holds media.

## MEDIA_ROOT {lead}
Absolute filesystem path to the directory that will hold user-uploaded files.
Example: "/var/www/example.com/media/"

## MEDIA_URL {lead}
URL that handles the media served from MEDIA_ROOT.
Examples: "http://example.com/media/", "http://media.example.com/"

## STATIC_ROOT {lead}
Absolute path to the directory static files should be collected to.
Example: "/var/www/example.com/static/"

## STATIC_URL {lead}
URL that handles the static files served from STATIC_ROOT.
Example: "http://example.com/static/", "http://static.example.com/"

## FILE_UPLOAD_HANDLERS {lead}
List of upload handler classes to be applied in order.

## FILE_UPLOAD_MAX_MEMORY_SIZE {lead}
Maximum size, in bytes, of a request before it will be streamed to the
file system instead of into memory.

## FILE_UPLOAD_MAX_MEMORY_SIZE {trail}
i.e. 2.5 MB

## DATA_UPLOAD_MAX_MEMORY_SIZE {lead}
Maximum size in bytes of request data (excluding file uploads) that will be
read before a SuspiciousOperation (RequestDataTooBig) is raised.

## DATA_UPLOAD_MAX_MEMORY_SIZE {trail}
i.e. 2.5 MB

## DATA_UPLOAD_MAX_NUMBER_FIELDS {lead}
Maximum number of GET/POST parameters that will be read before a
SuspiciousOperation (TooManyFieldsSent) is raised.

## FILE_UPLOAD_TEMP_DIR {lead}
Directory in which upload streamed files will be temporarily saved. A value of
`None` will make Django use the operating system's default temporary directory
(i.e. "/tmp" on *nix systems).

## FILE_UPLOAD_PERMISSIONS {lead}
The numeric mode to set newly-uploaded files to. The value should be a mode
you'd pass directly to os.chmod; see https://docs.python.org/library/os.html#files-and-directories.

## FILE_UPLOAD_DIRECTORY_PERMISSIONS {lead}
The numeric mode to assign to newly-created directories, when uploading files.
The value should be a mode as you'd pass to os.chmod;
see https://docs.python.org/library/os.html#files-and-directories.

## FORMAT_MODULE_PATH {lead}
Python module path where user will place custom format definition.
The directory where this setting is pointing should contain subdirectories
named as the locales, containing a formats.py file
(i.e. "myproject.locale" for myproject/locale/en/formats.py etc. use)

## DATE_FORMAT {lead}
Default formatting for date objects. See all available format strings here:
https://docs.djangoproject.com/en/dev/ref/templates/builtins/#date

## DATETIME_FORMAT {lead}
Default formatting for datetime objects. See all available format strings here:
https://docs.djangoproject.com/en/dev/ref/templates/builtins/#date

## TIME_FORMAT {lead}
Default formatting for time objects. See all available format strings here:
https://docs.djangoproject.com/en/dev/ref/templates/builtins/#date

## YEAR_MONTH_FORMAT {lead}
Default formatting for date objects when only the year and month are relevant.
See all available format strings here:
https://docs.djangoproject.com/en/dev/ref/templates/builtins/#date

## MONTH_DAY_FORMAT {lead}
Default formatting for date objects when only the month and day are relevant.
See all available format strings here:
https://docs.djangoproject.com/en/dev/ref/templates/builtins/#date

## SHORT_DATE_FORMAT {lead}
Default short formatting for date objects. See all available format strings here:
https://docs.djangoproject.com/en/dev/ref/templates/builtins/#date

## SHORT_DATETIME_FORMAT {lead}
Default short formatting for datetime objects.
See all available format strings here:
https://docs.djangoproject.com/en/dev/ref/templates/builtins/#date

## DATE_INPUT_FORMATS {lead}
Default formats to be used when parsing dates from input boxes, in order
See all available format string here:
https://docs.python.org/library/datetime.html#strftime-behavior
* Note that these format strings are different from the ones to display dates

## DATE_INPUT_FORMATS#item:'%Y-%m-%d' {trail}
'2006-10-25', '10/25/2006', '10/25/06'

## DATE_INPUT_FORMATS#item:'%b %d %Y' {trail}
'Oct 25 2006', 'Oct 25, 2006'

## DATE_INPUT_FORMATS#item:'%d %b %Y' {trail}
'25 Oct 2006', '25 Oct, 2006'

## DATE_INPUT_FORMATS#item:'%B %d %Y' {trail}
'October 25 2006', 'October 25, 2006'

## DATE_INPUT_FORMATS#item:'%d %B %Y' {trail}
'25 October 2006', '25 October, 2006'

## TIME_INPUT_FORMATS {lead}
Default formats to be used when parsing times from input boxes, in order
See all available format string here:
https://docs.python.org/library/datetime.html#strftime-behavior
* Note that these format strings are different from the ones to display dates

## TIME_INPUT_FORMATS#item:'%H:%M:%S' {trail}
'14:30:59'

## TIME_INPUT_FORMATS#item:'%H:%M:%S.%f' {trail}
'14:30:59.000200'

## TIME_INPUT_FORMATS#item:'%H:%M' {trail}
'14:30'

## DATETIME_INPUT_FORMATS {lead}
Default formats to be used when parsing dates and times from input boxes,
in order
See all available format string here:
https://docs.python.org/library/datetime.html#strftime-behavior
* Note that these format strings are different from the ones to display dates

## DATETIME_INPUT_FORMATS#item:'%Y-%m-%d %H:%M:%S' {trail}
'2006-10-25 14:30:59'

## DATETIME_INPUT_FORMATS#item:'%Y-%m-%d %H:%M:%S.%f' {trail}
'2006-10-25 14:30:59.000200'

## DATETIME_INPUT_FORMATS#item:'%Y-%m-%d %H:%M' {trail}
'2006-10-25 14:30'

## DATETIME_INPUT_FORMATS#item:'%m/%d/%Y %H:%M:%S' {trail}
'10/25/2006 14:30:59'

## DATETIME_INPUT_FORMATS#item:'%m/%d/%Y %H:%M:%S.%f' {trail}
'10/25/2006 14:30:59.000200'

## DATETIME_INPUT_FORMATS#item:'%m/%d/%Y %H:%M' {trail}
'10/25/2006 14:30'

## DATETIME_INPUT_FORMATS#item:'%m/%d/%y %H:%M:%S' {trail}
'10/25/06 14:30:59'

## DATETIME_INPUT_FORMATS#item:'%m/%d/%y %H:%M:%S.%f' {trail}
'10/25/06 14:30:59.000200'

## DATETIME_INPUT_FORMATS#item:'%m/%d/%y %H:%M' {trail}
'10/25/06 14:30'

## FIRST_DAY_OF_WEEK {lead}
First day of week, to be used on calendars
0 means Sunday, 1 means Monday...

## DECIMAL_SEPARATOR {lead}
Decimal separator symbol

## USE_THOUSAND_SEPARATOR {lead}
Boolean that sets whether to add thousand separator when formatting numbers

## NUMBER_GROUPING {lead}
Number of digits that will be together, when splitting them by
THOUSAND_SEPARATOR. 0 means no grouping, 3 means splitting by thousands...

## THOUSAND_SEPARATOR {lead}
Thousand separator symbol

## DEFAULT_TABLESPACE {lead}
The tablespaces to use for each model when not specified otherwise.

## DEFAULT_AUTO_FIELD {lead}
Default primary key field type.

## X_FRAME_OPTIONS {lead}
Default X-Frame-Options header value

## WSGI_APPLICATION {lead}
The Python dotted path to the WSGI application that Django's internal server
(runserver) will use. If `None`, the return value of
'django.core.wsgi.get_wsgi_application' is used, thus preserving the same
behavior as previous versions of Django. Otherwise this should point to an
actual WSGI application object.

## SECURE_PROXY_SSL_HEADER {lead}
If your Django app is behind a proxy that sets a header to specify secure
connections, AND that proxy ensures that user-submitted headers with the
same name are ignored (so that people can't spoof it), set this value to
a tuple of (header_name, header_value). For any requests that come in with
that header/value, request.is_secure() will return True.
WARNING! Only set this if you fully understand what you're doing. Otherwise,
you may be opening yourself up to a security risk.

## MIDDLEWARE {lead~1}
\#############
MIDDLEWARE #
\#############

## MIDDLEWARE {lead~2}
List of middleware to use. Order is important; in the request phase, these
middleware will be applied in the order given, and in the response
phase the middleware will be applied in reverse order.

## SESSION_CACHE_ALIAS {lead~1}
\###########
SESSIONS #
\###########

## SESSION_CACHE_ALIAS {lead~2}
Cache to store session data if using the cache session backend.

## SESSION_COOKIE_NAME {lead}
Cookie name. This can be whatever you want.

## SESSION_COOKIE_AGE {lead}
Age of cookie, in seconds (default: 2 weeks).

## SESSION_COOKIE_DOMAIN {lead}
A string like "example.com", or None for standard domain cookie.

## SESSION_COOKIE_SECURE {lead}
Whether the session cookie should be secure (https:// only).

## SESSION_COOKIE_PATH {lead}
The path of the session cookie.

## SESSION_COOKIE_HTTPONLY {lead}
Whether to use the HttpOnly flag.

## SESSION_COOKIE_SAMESITE {lead}
Whether to set the flag restricting cookie leaks on cross-site requests.
This can be 'Lax', 'Strict', 'None', or False to disable the flag.

## SESSION_SAVE_EVERY_REQUEST {lead}
Whether to save the session data on every request.

## SESSION_EXPIRE_AT_BROWSER_CLOSE {lead}
Whether a user's session cookie expires when the web browser is closed.

## SESSION_ENGINE {lead}
The module to store session data

## SESSION_FILE_PATH {lead}
Directory to store session files if using the file session module. If None,
the backend will use a sensible default.

## SESSION_SERIALIZER {lead}
class to serialize session data

## CACHES {lead~1}
\########
CACHE #
\########

## CACHES {lead~2}
The cache backends to use.

## AUTH_USER_MODEL {lead}
\#################
AUTHENTICATION #
\#################

## PASSWORD_RESET_TIMEOUT {lead}
The number of seconds a password reset link is valid for (default: 3 days).

## PASSWORD_HASHERS {lead}
the first hasher in this list is the preferred algorithm.  any
password using different algorithms will be converted automatically
upon login

## SIGNING_BACKEND {lead}
\##########
SIGNING #
\##########

## CSRF_FAILURE_VIEW {lead~1}
\#######
CSRF #
\#######

## CSRF_FAILURE_VIEW {lead~2}
Dotted path to callable to be used as view when a request is
rejected by the CSRF middleware.

## CSRF_COOKIE_NAME {lead}
Settings for CSRF cookie.

## MESSAGE_STORAGE {lead~1}
\###########
MESSAGES #
\###########

## MESSAGE_STORAGE {lead~2}
Class to use as messages backend

## LOGGING_CONFIG {lead~1}
Default values of MESSAGE_LEVEL and MESSAGE_TAGS are defined within
django.contrib.messages to avoid imports in this settings file.

## LOGGING_CONFIG {lead~2}
\##########
LOGGING #
\##########

## LOGGING_CONFIG {lead~3}
The callable to use to configure logging

## LOGGING {lead}
Custom logging configuration.

## DEFAULT_EXCEPTION_REPORTER {lead}
Default exception reporter class used in case none has been
specifically assigned to the HttpRequest instance.

## DEFAULT_EXCEPTION_REPORTER_FILTER {lead}
Default exception reporter filter class used in case none has been
specifically assigned to the HttpRequest instance.

## TEST_RUNNER {lead~1}
\##########
TESTING #
\##########

## TEST_RUNNER {lead~2}
The name of the class to use to run the test suite

## TEST_NON_SERIALIZED_APPS {lead}
Apps that don't need to be serialized at test database creation time
(only apps with migrations are to start with)

## FIXTURE_DIRS {lead~1}
\###########
FIXTURES #
\###########

## FIXTURE_DIRS {lead~2}
The list of directories to search for fixtures

## STATICFILES_DIRS {lead~1}
\##############
STATICFILES #
\##############

## STATICFILES_DIRS {lead~2}
A list of locations of additional static files

## STATICFILES_STORAGE {lead}
The default file storage backend used during the build process

## STATICFILES_FINDERS {lead~1}
List of finder classes that know how to find static files in
various locations.

## STATICFILES_FINDERS {lead~2}
'django.contrib.staticfiles.finders.DefaultStorageFinder',

## MIGRATION_MODULES {lead~1}
\#############
MIGRATIONS #
\#############

## MIGRATION_MODULES {lead~2}
Migration module overrides for apps, by app label.

## SILENCED_SYSTEM_CHECKS {lead~1}
\################
SYSTEM CHECKS #
\################

## SILENCED_SYSTEM_CHECKS {lead~2}
List of all issues generated by system checks that should be silenced. Light
issues like warnings, infos or debugs will not generate a message. Silencing
serious issues like errors and criticals does not result in hiding the
message, but Django will not stop you from e.g. running server.

## SECURE_CONTENT_TYPE_NOSNIFF {lead}
\######################
SECURITY MIDDLEWARE #
\######################
