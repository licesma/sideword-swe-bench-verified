---
style: plain
---

## <module> {doc}
Build configuration file handling.

## is_serializable {doc}
Check if object is serializable or not.

## ENUM {doc}
Represents the candidates which a config value should be one of.

    Example:
        app.add_config_value('latex_show_urls', 'no', None, ENUM('no', 'footnote', 'inline'))
    

## Config {doc}
Configuration file abstraction.

    The config object makes the values of all config values available as
    attributes.

    It is exposed via the :py:class:`~sphinx.application.Sphinx`\ ``.config``
    and :py:class:`sphinx.environment.BuildEnvironment`\ ``.config`` attributes.
    For example, to get the value of :confval:`language`, use either
    ``app.config.language`` or ``env.config.language``.
    

## Config.config_values {lead~1}
the values are: (default, what needs to be rebuilt if changed)

## Config.config_values {lead~2}
If you add a value here, don't forget to include it in the
quickstart.py file template as well as in the docs!

## Config.config_values#key:project {lead}
general options

## Config.config_values#key:today_fmt {lead}
the real default is locale-dependent

## Config.config_values#key:numfig_format/item:{} {trail}
will be initialized in init_numfig_format()

## Config.read {doc}
Create a Config object from configuration file.

## Config.read#if:namespace.get("language", ...) is None {lead}
Note: Old sphinx projects have been configured as "language = None" because
      sphinx-quickstart previously generated this by default.
      To keep compatibility, they should be fallback to 'en' for a while
      (This conversion should not be removed before 2025-01-01).

## Config.convert_overrides#if:not isinstance(value, str)/else/if:self.values[name][2] == Any/elif:self.values[name][2] == {bool, str}/if:value == '0'/return {lead}
given falsy string from command line option

## Config.convert_overrides#if:not isinstance(value, str)/else/if:self.values[name][2] == Any/elif:type(defvalue) is bool or self.values[name][2] == [bool]/if:value == '0'/return {lead}
given falsy string from command line option

## Config.pre_init_values {doc}

        Initialize some limited config variables before initializing i18n and loading
        extensions.
        

## Config.post_init_values {doc}

        Initialize additional config variables that are added after init_values() called.
        

## Config.__getstate__ {doc}
Obtains serializable data for pickling.

## Config.__getstate__#assign:__dict__ {lead}
remove potentially pickling-problematic values from config

## Config.__getstate__#assign:__dict__['values'] {lead}
create a picklable copy of values list

## Config.__getstate__#for:key, value in self.values.items()/if:not is_serializable(real_value)/assign:real_value {lead}
omit unserializable value

## Config.__getstate__#for:key, value in self.values.items()/assign:__dict__['values'][key] {lead}
types column is also omitted

## eval_config_file {doc}
Evaluate a config file.

## eval_config_file#with:chdir(path.dirname(filename))/try {lead}
during executing config file, current dir is changed to ``confdir``.

## eval_config_file#with:chdir(path.dirname(filename))/try/except:ConfigError/raise {lead}
pass through ConfigError from conf.py as is.  It will be shown in console.

## convert_source_suffix {doc}
Convert old styled source_suffix to new styled one.

    * old style: str or list
    * new style: a dict which maps from fileext to filetype
    

## convert_source_suffix#if:isinstance(source_suffix, str)/assign:config.source_suffix {lead}
if str, considers as default filetype (None)

The default filetype is determined on later step.
By default, it is considered as restructuredtext.

## convert_source_suffix#if:isinstance(source_suffix, str)/elif:isinstance(source_suffix, (list, tuple))/assign:config.source_suffix {lead}
if list, considers as all of them are default filetype

## convert_highlight_options {doc}
Convert old styled highlight_options to new styled one.

    * old style: options
    * new style: a dict which maps from language name to options
    

## convert_highlight_options#if:options and not all(isinstance(v, dict) for v in options.values())/assign:config.highlight_options {lead}
old styled option detected because all values are not dictionary.

## init_numfig_format {doc}
Initialize :confval:`numfig_format`.

## init_numfig_format#call:numfig_format.update {lead}
override default labels by configuration

## correct_copyright_year {doc}
Correct values of copyright year that are not coherent with
    the SOURCE_DATE_EPOCH environment variable (if set)

    See https://reproducible-builds.org/specs/source-date-epoch/
    

## check_confval_types {doc}
Check all values for deviation from the default value's type, since
    that can result in TypeErrors all over the place NB.
    

## check_confval_types#for:confval in config/if:callable(default)/assign:default/arg:config {trail}
evaluate default value

## check_confval_types#for:confval in config/if:default is None and not annotations/continue {trail}
neither inferable nor expliclitly annotated types

## check_confval_types#for:confval in config/if:annotations is Any/pass {lead}
any type of value is accepted

## check_confval_types#for:confval in config/if:annotations is Any/else/if:common_bases/continue {trail}
at least we share a non-trivial base class

## check_root_doc {doc}
Adjust root_doc to 'contents' to support an old project which does not have
    any root_doc setting.
    
