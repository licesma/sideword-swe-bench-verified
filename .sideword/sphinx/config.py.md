---
style: plain
---

## <module> {doc}

    sphinx.config
    ~~~~~~~~~~~~~

    Build configuration file handling.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## <module>#if:False/import:sphinx.application {lead}
For type annotation

## is_serializable {doc}
Check if object is serializable or not.

## ENUM {doc}
represents the config value should be a one of candidates.

    Example:
        app.add_config_value('latex_show_urls', 'no', None, ENUM('no', 'footnote', 'inline'))
    

## string_classes {lead}
RemovedInSphinx40Warning

## Config {doc}
Configuration file abstraction.

    The config object makes the values of all config values available as
    attributes.

    It is exposed via the :py:attr:`sphinx.application.Application.config` and
    :py:attr:`sphinx.environment.Environment.config` attributes. For example,
    to get the value of :confval:`language`, use either ``app.config.language``
    or ``env.config.language``.
    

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

## Config.convert_overrides#if:not isinstance(value, str)/else/if:self.values[name][2] == Any/elif:type(defvalue) is bool or self.values[name][2] == [bool]/if:value == '0'/return {lead}
given falsy string from command line option

## Config.pre_init_values {doc}

        Initialize some limited config variables before initialize i18n and loading extensions
        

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

## eval_config_file#with:cd(path.dirname(filename))/try {lead}
during executing config file, current dir is changed to ``confdir``.

## eval_config_file#with:cd(path.dirname(filename))/try/except:ConfigError/raise {lead}
pass through ConfigError from conf.py as is.  It will be shown in console.

## convert_source_suffix {doc}
This converts old styled source_suffix to new styled one.

    * old style: str or list
    * new style: a dict which maps from fileext to filetype
    

## convert_source_suffix#if:isinstance(source_suffix, str)/assign:config.source_suffix {lead}
if str, considers as default filetype (None)

The default filetype is determined on later step.
By default, it is considered as restructuredtext.

## convert_source_suffix#if:isinstance(source_suffix, str)/elif:isinstance(source_suffix, (list, tuple))/assign:config.source_suffix {lead}
if list, considers as all of them are default filetype

## convert_source_suffix#if:isinstance(source_suffix, str)/elif:isinstance(source_suffix, dict)/assign:config.source_suffix {lead}
if dict, convert it to OrderedDict

## init_numfig_format {doc}
Initialize :confval:`numfig_format`.

## init_numfig_format#call:numfig_format.update {lead}
override default labels by configuration

## correct_copyright_year {doc}
correct values of copyright year that are not coherent with
    the SOURCE_DATE_EPOCH environment variable (if set)

    See https://reproducible-builds.org/specs/source-date-epoch/
    

## check_confval_types {doc}
check all values for deviation from the default value's type, since
    that can result in TypeErrors all over the place NB.
    

## check_confval_types#for:confval in config/if:hasattr(default, '__call__')/assign:default/arg:config {trail}
evaluate default value

## check_confval_types#for:confval in config/if:default is None and not annotations/continue {trail}
neither inferrable nor expliclitly annotated types

## check_confval_types#for:confval in config/if:annotations is Any/pass {lead}
any type of value is accepted

## check_confval_types#for:confval in config/if:annotations is Any/else/if:common_bases/continue {trail}
at least we share a non-trivial base class

## check_unicode {doc}
check all string values for non-ASCII characters in bytestrings,
    since that can result in UnicodeErrors all over the place
    

## check_master_doc {doc}
Adjust master_doc to 'contents' to support an old project which does not have
    no master_doc setting.
    
