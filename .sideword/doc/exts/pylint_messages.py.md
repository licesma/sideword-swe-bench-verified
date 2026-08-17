---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## <module> {doc}
Script used to generate the messages files.

## _register_all_checkers_and_extensions {doc}
Registers all checkers and extensions found in the default folders.

## _get_message_data {doc}
Get the message data from the specified path.

## _get_all_messages {doc}
Get all messages registered to a linter and return a dictionary indexed by message
    type.

    Also return a dictionary of old message and the new messages they can be mapped to.
    

## _write_message_page {doc}
Create or overwrite the file for each message.

## _write_messages_list_page {doc}
Create or overwrite the page with the list of all messages.

## _write_messages_list_page#with:open(messages_file, "w", encoding="utf-8")/call:stream.write {lead}
Write header of file

## _write_messages_list_page#with:open(messages_file, "w", encoding="utf-8")/for:category in ( "fatal", "error", "warning", "convention", "refactor", "information", ) {lead}
Iterate over tuple to keep same order

## _write_messages_list_page#with:open(messages_file, "w", encoding="utf-8")/for:category in ( "fatal", "error", "warning", "convention", "refactor", "information", )/call:stream.write {lead}
Write list per category

## _write_redirect_pages {doc}
Create redirect pages for old-messages.

## build_messages_pages {doc}
Overwrite messages files by printing the documentation to a stream.

    Documentation is written in ReST format.
    

## build_messages_pages#assign:linter {lead}
Create linter, register all checkers and extensions and get all messages

## build_messages_pages#call:_write_message_page {lead}
Write message and category pages

## build_messages_pages#call:_write_redirect_pages {lead}
Write redirect pages

## setup {doc}
Connects the extension to the Sphinx process.

## setup#call:app.connect {lead}
Register callback at the builder-inited Sphinx event
See https://www.sphinx-doc.org/en/master/extdev/appapi.html

## <module>#if:__name__ == "__main__"/pass {post}
Uncomment to allow running this script by your local python interpreter
build_messages_pages(None)
