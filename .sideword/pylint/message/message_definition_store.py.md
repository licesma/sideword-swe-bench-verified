---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## MessageDefinitionStore {doc}
The messages store knows information about every possible message definition but has
    no particular state during analysis.
    

## MessageDefinitionStore._messages_definitions {lead}
Primary registry for all active messages definitions.
It contains the 1:1 mapping from msgid to MessageDefinition.
Keys are msgid, values are MessageDefinition

## MessageDefinitionStore._msgs_by_category {lead}
MessageDefinition kept by category

## MessageDefinitionStore.messages {doc}
The list of all active messages.

## MessageDefinitionStore.register_messages_from_checker {doc}
Register all messages definitions from a checker.

## MessageDefinitionStore.register_message {doc}
Register a MessageDefinition with consistency in mind.

## MessageDefinitionStore.get_message_definitions#decorator:functools.lru_cache {lead}
Since MessageDefinitionStore is only initialized once
and the arguments are relatively small in size we do not run the
risk of creating a large memory leak.
See discussion in: https://github.com/PyCQA/pylint/pull/5673

## MessageDefinitionStore.get_message_definitions {doc}
Returns the Message definition for either a numeric or symbolic id.

        The cache has no limit as its size will likely stay minimal. For each message we store
        about 1000 characters, so even if we would have 1000 messages the cache would only
        take up ~= 1 Mb.
        

## MessageDefinitionStore.get_msg_display_string {doc}
Generates a user-consumable representation of a message.

## MessageDefinitionStore.help_message {doc}
Display help messages for the given message identifiers.

## MessageDefinitionStore.list_messages {doc}
Output full messages list documentation in ReST format.

## MessageDefinitionStore.find_emittable_messages {doc}
Finds all emittable and non-emittable messages.
