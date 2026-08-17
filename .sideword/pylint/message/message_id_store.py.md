---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## MessageIdStore {doc}
The MessageIdStore store MessageId and make sure that there is a 1-1 relation between msgid and symbol.

## MessageIdStore.add_msgid_and_symbol {doc}
Add valid message id.

        There is a little duplication with add_legacy_msgid_and_symbol to avoid a function call,
        this is called a lot at initialization.
        

## MessageIdStore.add_legacy_msgid_and_symbol {doc}
Add valid legacy message id.

        There is a little duplication with add_msgid_and_symbol to avoid a function call,
        this is called a lot at initialization.
        

## MessageIdStore.check_msgid_and_symbol#if:existing_symbol is None and existing_msgid is None/return {trail}
both symbol and msgid are usable

## MessageIdStore.check_msgid_and_symbol#if:existing_symbol and existing_symbol != symbol/call:self._raise_duplicate_symbol {lead}
See https://github.com/python/mypy/issues/10559

## MessageIdStore._raise_duplicate_symbol {doc}
Raise an error when a symbol is duplicated.

## MessageIdStore._raise_duplicate_msgid {doc}
Raise an error when a msgid is duplicated.

## MessageIdStore.get_active_msgids {doc}
Return msgids but the input can be a symbol.

        self.__active_msgids is used to implement a primitive cache for this function.
        

## MessageIdStore.get_active_msgids#assign:msgid {lead}
If we don't have a cached value yet we compute it

## MessageIdStore.get_active_msgids#if:msgid_or_symbol[1:].isdigit()/assign:msgid {lead}
Only msgid can have a digit as second letter

## MessageIdStore.get_active_msgids#assign:self.__active_msgids[msgid_or_symbol] {lead}
Add to cache
