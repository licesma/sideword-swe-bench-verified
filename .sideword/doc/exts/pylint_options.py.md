---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## <module> {doc}
Script used to generate the options page.

## _register_all_checkers_and_extensions {doc}
Registers all checkers and extensions found in the default folders.

## _get_all_options {doc}
Get all options registered to a linter and return the data.

## _create_checker_section#for:option in sorted(options, key=lambda x: x.name)/if:option.optdict.get("hide_from_config_file") {lead}
Start adding the option to the toml example

## _create_checker_section#for:option in sorted(options, key=lambda x: x.name)/assign:value {lead}
Get current value of option

## _create_checker_section#for:option in sorted(options, key=lambda x: x.name)/if:value is None {lead}
Create a comment if the option has no value

## _create_checker_section#for:option in sorted(options, key=lambda x: x.name)/if:isinstance(value, re.Pattern) {lead}
Tomlkit doesn't support regular expressions

## _create_checker_section#for:option in sorted(options, key=lambda x: x.name)/call:checker_table.add~1 {lead}
Add to table

## _write_options_page {doc}
Create or overwrite the options page.

## build_options_page {doc}
Overwrite messages files by printing the documentation to a stream.

    Documentation is written in ReST format.
    

## build_options_page#assign:linter {lead}
Create linter, register all checkers and extensions and get all options

## build_options_page#call:_write_options_page {lead}
Write options page

## setup {doc}
Connects the extension to the Sphinx process.

## setup#call:app.connect {lead}
Register callback at the builder-inited Sphinx event
See https://www.sphinx-doc.org/en/master/extdev/appapi.html

## <module>#if:__name__ == "__main__"/pass {post}
Uncomment to allow running this script by your local python interpreter
build_options_page(None)
