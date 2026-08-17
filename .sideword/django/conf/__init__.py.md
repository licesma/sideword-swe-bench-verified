---
style: plain
---

## <module> {doc}

Settings and configuration for Django.

Read values from the module specified by the DJANGO_SETTINGS_MODULE environment
variable, and then from django.conf.global_settings; see the global_settings.py
for a list of all possible variables.


## USE_DEPRECATED_PYTZ_DEPRECATED_MSG {lead}
RemovedInDjango50Warning

## SettingsReference {doc}

    String subclass which references a current settings value. It's treated as
    the value in memory but serializes to a settings.NAME attribute reference.
    

## LazySettings {doc}

    A lazy proxy for either global Django settings or a custom settings object.
    The user can manually configure settings prior to using them. Otherwise,
    Django uses the settings module pointed to by DJANGO_SETTINGS_MODULE.
    

## LazySettings._setup {doc}

        Load the settings module pointed to by the environment variable. This
        is used the first time settings are needed, if the user hasn't
        configured settings manually.
        

## LazySettings.__repr__#if:self._wrapped is empty {lead}
Hardcode the class name as otherwise it yields 'Settings'.

## LazySettings.__getattr__ {doc}
Return the value of a setting and cache it in self.__dict__.

## LazySettings.__getattr__#if:name in {'MEDIA_URL', 'STATIC_URL'} and val is not None {lead}
Special case some settings which require further modification.
This is done here for performance reasons so the modified value is cached.

## LazySettings.__setattr__ {doc}

        Set the value of setting. Clear all cached values if _wrapped changes
        (@override_settings does this) or clear single values when set.
        

## LazySettings.__delattr__ {doc}
Delete a setting and clear it from cache if needed.

## LazySettings.configure {doc}

        Called to manually configure the settings. The 'default_settings'
        parameter sets where to retrieve any unspecified values from (its
        argument must support attribute access (__getattr__)).
        

## LazySettings._add_script_prefix {doc}

        Add SCRIPT_NAME prefix to relative paths.

        Useful when the app is being served at a subpath and manually prefixing
        subpath to STATIC_URL and MEDIA_URL in settings is inconvenient.
        

## LazySettings._add_script_prefix#if:value.startswith(('http://', 'https://', '/')) {lead}
Don't apply prefix to absolute paths and URLs.

## LazySettings.configured {doc}
Return True if the settings have already been configured.

## LazySettings.USE_L10N#assign:filename, _, _, _ {lead}
Show a warning if the setting is used outside of Django.
Stack index: -1 this line, -2 the caller.

## LazySettings._USE_L10N_INTERNAL#decorator:property {lead}
RemovedInDjango50Warning.

## LazySettings._USE_L10N_INTERNAL#return {lead}
Special hook to avoid checking a traceback in internal use on hot
paths.

## Settings.__init__#for:setting in dir(global_settings) {lead}
update this dict from global settings (but only for ALL_CAPS settings)

## Settings.SETTINGS_MODULE {lead}
store the settings module in case someone later cares

## Settings.__init__#if:hasattr(time, 'tzset') and self.TIME_ZONE/assign:zoneinfo_root {lead}
When we can, attempt to validate the timezone. If we can't find
this file, no check happens and it's harmless.

## Settings.__init__#if:hasattr(time, 'tzset') and self.TIME_ZONE/assign:os.environ['TZ'] {lead}
Move the time zone info into os.environ. See ticket #2315 for why
we don't do this unconditionally (breaks Windows).

## UserSettingsHolder {doc}
Holder for user configured settings.

## UserSettingsHolder.SETTINGS_MODULE {lead}
SETTINGS_MODULE doesn't make much sense in the manually configured
(standalone) case.

## UserSettingsHolder.__init__ {doc}

        Requests for configuration variables not in this class are satisfied
        from the module specified in default_settings (if possible).
        
