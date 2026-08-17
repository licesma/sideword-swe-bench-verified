---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## <module> {doc}
Definition of an Argument class and transformers for various argument types.

An Argument instance represents a pylint option to be handled by an argparse.ArgumentParser


## _confidence_transformer {doc}
Transforms a comma separated string of confidence values.

## _csv_transformer {doc}
Transforms a comma separated string.

## _yn_transformer {doc}
Transforms a yes/no or stringified bool into a bool.

## _non_empty_string_transformer {doc}
Check that a string is not empty and remove quotes.

## _path_transformer {doc}
Expand user and variables in a path.

## _py_version_transformer {doc}
Transforms a version string into a version tuple.

## _regexp_csv_transfomer {doc}
Transforms a comma separated list of regular expressions.

## _regexp_paths_csv_transfomer {doc}
Transforms a comma separated list of regular expressions paths.

## _Argument {doc}
Class representing an argument to be parsed by an argparse.ArgumentsParser.

    This is based on the parameters passed to argparse.ArgumentsParser.add_message.
    See:
    https://docs.python.org/3/library/argparse.html#argparse.ArgumentParser.add_argument
    

## _Argument.help {lead}
argparse uses % formatting on help strings, so a % needs to be escaped

## _BaseStoreArgument {doc}
Base class for store arguments to be parsed by an argparse.ArgumentsParser.

    This is based on the parameters passed to argparse.ArgumentsParser.add_message.
    See:
    https://docs.python.org/3/library/argparse.html#argparse.ArgumentParser.add_argument
    

## _StoreArgument {doc}
Class representing a store argument to be parsed by an argparse.ArgumentsParser.

    This is based on the parameters passed to argparse.ArgumentsParser.add_message.
    See:
    https://docs.python.org/3/library/argparse.html#argparse.ArgumentParser.add_argument
    

## _StoreTrueArgument {doc}
Class representing a 'store_true' argument to be parsed by an argparse.ArgumentsParser.

    This is based on the parameters passed to argparse.ArgumentsParser.add_message.
    See:
    https://docs.python.org/3/library/argparse.html#argparse.ArgumentParser.add_argument
    

## _DeprecationArgument {doc}
Store arguments while also handling deprecation warnings for old and new names.

    This is based on the parameters passed to argparse.ArgumentsParser.add_message.
    See:
    https://docs.python.org/3/library/argparse.html#argparse.ArgumentParser.add_argument
    

## _ExtendArgument {doc}
Class for extend arguments to be parsed by an argparse.ArgumentsParser.

    This is based on the parameters passed to argparse.ArgumentsParser.add_message.
    See:
    https://docs.python.org/3/library/argparse.html#argparse.ArgumentParser.add_argument
    

## _ExtendArgument.__init__#if:PY38_PLUS {lead}
The extend action is included in the stdlib from 3.8+

## _StoreOldNamesArgument {doc}
Store arguments while also handling old names.

    This is based on the parameters passed to argparse.ArgumentsParser.add_message.
    See:
    https://docs.python.org/3/library/argparse.html#argparse.ArgumentParser.add_argument
    

## _StoreNewNamesArgument {doc}
Store arguments while also emitting deprecation warnings.

    This is based on the parameters passed to argparse.ArgumentsParser.add_message.
    See:
    https://docs.python.org/3/library/argparse.html#argparse.ArgumentParser.add_argument
    

## _CallableArgument {doc}
Class representing an callable argument to be parsed by an argparse.ArgumentsParser.

    This is based on the parameters passed to argparse.ArgumentsParser.add_message.
    See:
    https://docs.python.org/3/library/argparse.html#argparse.ArgumentParser.add_argument
    
