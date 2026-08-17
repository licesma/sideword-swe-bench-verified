---
style: sphinx
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## <module> {doc}
Arguments provider class used to expose options.

## UnsupportedAction {doc}
Raised by set_option when it doesn't know what to do for an action.

## UnsupportedAction.__init__#call:warnings.warn {lead}
TODO: 3.0: Remove deprecated exception

## _ArgumentsProvider {doc}
Base class for classes that provide arguments.

## _ArgumentsProvider.level~1#call:warnings.warn {lead}
TODO: 3.0: Remove deprecated attribute

## _ArgumentsProvider.level~2#call:warnings.warn {lead}
TODO: 3.0: Remove deprecated attribute

## _ArgumentsProvider.config#call:warnings.warn {lead}
TODO: 3.0: Remove deprecated attribute

## _ArgumentsProvider.load_defaults {doc}
DEPRECATED: Initialize the provider using default values.

## _ArgumentsProvider.load_defaults#for:opt, optdict in self.options/if:action != "callback"/if:optdict is None {lead}
callback action have no default

## _ArgumentsProvider.option_attrname {doc}
DEPRECATED: Get the config attribute corresponding to opt.

## _ArgumentsProvider.option_value {doc}
DEPRECATED: Get the current value for the given option.

## _ArgumentsProvider.set_option {doc}
DEPRECATED: Method called to set an option (registered in the options list).

## _ArgumentsProvider.set_option#call:warnings.warn {lead}
TODO: 3.0: Remove deprecated method.

## _ArgumentsProvider.get_option_def {doc}
DEPRECATED: Return the dictionary defining an option given its name.

        :raises OptionError: If the option isn't found.
        

## _ArgumentsProvider.options_by_section {doc}
DEPRECATED: Return an iterator on options grouped by section.

        (section, [list of (optname, optdict, optvalue)])
        

## _ArgumentsProvider.options_and_values {doc}
DEPRECATED.
