---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## FileState {doc}
Hold internal state specific to the currently analyzed file.

## FileState.collect_block_lines {doc}
Walk the AST to collect block level options line numbers.

## FileState._collect_block_lines {doc}
Recursively walk (depth first) AST to collect block level options
        line numbers.
        

## FileState._collect_block_lines#if:isinstance(node, (nodes.Module, nodes.ClassDef, nodes.FunctionDef)) and node.body {lead~1}
first child line number used to distinguish between disable
which are the first child of scoped node with those defined later.
For instance in the code below:

1.   def meth8(self):
2.        """test late disabling"""

## FileState._collect_block_lines#if:isinstance(node, (nodes.Module, nodes.ClassDef, nodes.FunctionDef)) and node.body {lead~2}
4.        print(self.blip)

## FileState._collect_block_lines#if:isinstance(node, (nodes.Module, nodes.ClassDef, nodes.FunctionDef)) and node.body {lead~3}
6.        print(self.bla)

E1102 should be disabled from line 1 to 6 while E1101 from line 5 to 6

this is necessary to disable locally messages applying to class /
function using their fromlineno

## FileState._set_message_state_in_block {doc}
Set the state of a message in a block of lines.

## FileState._set_message_state_in_block#for:lineno, state in list(lines.items())/if:msg.scope == WarningScope.NODE {lead}
Set state for all lines for this block, if the
warning is applied to nodes.

## FileState._set_message_state_in_block#for:lineno, state in list(lines.items())/for:line in range(first_, last_ + 1)/if:line in self._module_msgs_state.get(msg.msgid, ()) {lead}
do not override existing entries

## FileState._set_message_state_in_block#for:lineno, state in list(lines.items())/for:line in range(first_, last_ + 1)/if:line in lines {trail}
state change in the same block

## FileState.set_msg_status {doc}
Set status (enabled/disable) for a given message at a given line.

## FileState.handle_ignored_message {doc}
Report an ignored message.

        state_scope is either MSG_STATE_SCOPE_MODULE or MSG_STATE_SCOPE_CONFIG,
        depending on whether the message was disabled locally in the module,
        or globally.
        

## FileState.handle_ignored_message#if:state_scope == MSG_STATE_SCOPE_MODULE/assert:isinstance(line, int) {trail}
should always be int inside module scope

## FileState.iter_spurious_suppression_messages#for:(warning, from_), ignored_lines in list(self._ignored_msgs.items()) {lead}
don't use iteritems here, _ignored_msgs may be modified by add_message
