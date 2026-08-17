---
style: plain
---

## <module> {doc}

Settings and configuration for Django.

Values will be read from the module specified by the DJANGO_SETTINGS_MODULE environment
variable, and then from django.conf.global_settings; see the global settings file for
a list of all possible variables.


## LazySettings {doc}

    A lazy proxy for either global Django settings or a custom settings object.
    The user can manually configure settings prior to using them. Otherwise,
    Django uses the settings module pointed to by DJANGO_SETTINGS_MODULE.
    

## LazySettings._setup {doc}

        Load the settings module pointed to by the environment variable. This
        is used the first time we need any settings at all, if the user has not
        previously configured the settings manually.
        

## LazySettings.__repr__#if:self._wrapped is empty {lead}
Hardcode the class name as otherwise it yields 'Settings'.

## LazySettings.configure {doc}

        Called to manually configure the settings. The 'default_settings'
        parameter sets where to retrieve any unspecified values from (its
        argument must support attribute access (__getattr__)).
        

## LazySettings.configured {doc}

        Returns True if the settings have already been configured.
        

## BaseSettings {doc}

    Common logic for settings whether set by a module or by the user.
    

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
        
