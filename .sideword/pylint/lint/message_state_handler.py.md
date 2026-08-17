---
style: sphinx
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## _MessageStateHandler {doc}
Class that handles message disabling & enabling and processing of inline pragma's.

## _MessageStateHandler._set_one_msg_status {doc}
Set the status of an individual message.

## _MessageStateHandler._set_one_msg_status#if:scope == "module"/assert:isinstance(line, int) {trail}
should always be int inside module scope

## _MessageStateHandler._get_messages_to_set {doc}
Do some tests and find the actual messages of which the status should be set.

## _MessageStateHandler._get_messages_to_set#assign:category_id {lead}
msgid is a category?

## _MessageStateHandler._get_messages_to_set#if:msgid.lower() in self.linter._checkers {lead}
msgid is a checker name?

## _MessageStateHandler._get_messages_to_set#if:msgid.lower().startswith("rp") {lead}
msgid is report id?

## _MessageStateHandler._get_messages_to_set#try/assign:message_definitions {lead}
msgid is a symbolic or numeric msgid.

## _MessageStateHandler._set_msg_status {doc}
Do some tests and then iterate over message definitions to set state.

## _MessageStateHandler._set_msg_status#assign:self.linter.config.enable {lead}
sync configuration object

## _MessageStateHandler._register_by_id_managed_msg {doc}
If the msgid is a numeric one, then register it to inform the user
        it could furnish instead a symbolic msgid.
        

## _MessageStateHandler.disable {doc}
Disable a message for a scope.

## _MessageStateHandler.disable_next {doc}
Disable a message for the next line.

## _MessageStateHandler.enable {doc}
Enable a message for a scope.

## _MessageStateHandler.disable_noerror_messages#for:msgcat, msgids in self.linter.msgs_store._msgs_by_category.items()/if:msgcat in {"E", "F"} {lead}
enable only messages with 'error' severity and above ('fatal')

## _MessageStateHandler._get_message_state_scope {doc}
Returns the scope at which a message was enabled/disabled.

## _MessageStateHandler._is_one_message_enabled {doc}
Checks state of a single message for the current file.

        This function can't be cached as it depends on self.file_state which can
        change.
        

## _MessageStateHandler._is_one_message_enabled#try/except:KeyError/assign:max_line_number {lead}
Check if the message's line is after the maximum line existing in ast tree.
This line won't appear in the ast tree and won't be referred in
self.file_state._module_msgs_state
This happens for example with a commented line at the end of a module.

## _MessageStateHandler._is_one_message_enabled#try/except:KeyError/if:max_line_number and line > max_line_number/assign:closest_lines {lead}
Doesn't consider scopes, as a 'disable' can be in a
different scope than that of the current line.

## _MessageStateHandler.is_message_enabled {doc}
Return whether this message is enabled for the current file, line and confidence level.

        This function can't be cached right now as the line is the line of
        the currently analysed file (self.file_state), if it changes, then the
        result for the same msg_descr/line might need to change.

        :param msg_descr: Either the msgid or the symbol for a MessageDefinition
        :param line: The line of the currently analysed file
        :param confidence: The confidence of the message
        

## _MessageStateHandler.is_message_enabled#try/except:exceptions.UnknownMessageError/assign:msgids {lead}
The linter checks for messages that are not registered
due to version mismatch, just treat them as message IDs
for now.

## _MessageStateHandler.process_tokens {doc}
Process tokens from the current module to search for module/block level
        options.

        See func_block_disable_msg.py test case for expected behaviour.
        

## _MessageStateHandler.process_tokens#for:(tok_type, content, start, _, _) in tokens/try/for:pragma_repr in parse_pragma(match.group(2))/try/except:KeyError/call:self.linter.add_message {lead}
found a "(dis|en)able-msg" pragma deprecated suppression

## _MessageStateHandler.process_tokens#for:(tok_type, content, start, _, _) in tokens/try/for:pragma_repr in parse_pragma(match.group(2))/for:msgid in pragma_repr.messages/if:pragma_repr.action in control_pragmas {lead}
Add the line where a control pragma was encountered.

## _MessageStateHandler.process_tokens#for:(tok_type, content, start, _, _) in tokens/try/for:pragma_repr in parse_pragma(match.group(2))/for:msgid in pragma_repr.messages/if:(pragma_repr.action, msgid) == ("disable", "all")/return {post}
If we did not see a newline between the previous line and now,
we saw a backslash so treat the two lines as one.
