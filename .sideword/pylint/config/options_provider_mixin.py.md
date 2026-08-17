---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## UnsupportedAction {doc}
Raised by set_option when it doesn't know what to do for an action.

## OptionsProviderMixIn {doc}
Mixin to provide options to an OptionsManager.

## OptionsProviderMixIn.name {lead}
those attributes should be overridden

## OptionsProviderMixIn.__init__#call:warnings.warn {lead}
TODO: 3.0: Remove deprecated class

## OptionsProviderMixIn.load_defaults {doc}
Initialize the provider using default values.

## OptionsProviderMixIn.load_defaults#for:opt, optdict in self.options/if:action != "callback"/if:optdict is None {lead}
callback action have no default

## OptionsProviderMixIn.option_attrname {doc}
Get the config attribute corresponding to opt.

## OptionsProviderMixIn.option_value {doc}
Get the current value for the given option.

## OptionsProviderMixIn.set_option {doc}
Method called to set an option (registered in the options list).

## OptionsProviderMixIn.get_option_def {doc}
Return the dictionary defining an option given its name.

## OptionsProviderMixIn.options_by_section {doc}
Return an iterator on options grouped by section.

        (section, [list of (optname, optdict, optvalue)])
        
