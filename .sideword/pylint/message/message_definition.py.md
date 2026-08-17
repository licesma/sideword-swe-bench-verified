---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## MessageDefinition.may_be_emitted {doc}
Return True if message may be emitted using the current interpreter.

## MessageDefinition.format_help {doc}
Return the help string for the given message id.

## MessageDefinition.check_message_definition {doc}
Check MessageDefinition for possible errors.

## MessageDefinition.check_message_definition#if:self.msgid[0] not in _SCOPE_EXEMPT/if:self.scope == WarningScope.LINE {lead}
Fatal messages and reports are special, the node/scope distinction
does not apply to them.

## MessageDefinition.check_message_definition#if:self.msgid[0] not in _SCOPE_EXEMPT/if:self.scope == WarningScope.LINE/elif:self.scope == WarningScope.NODE/if:node is None {lead}
Node-based warnings may provide an override line.
