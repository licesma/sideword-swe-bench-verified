---
style: sphinx
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## <module> {doc}
Plain text reporters:.

:text: the default one grouping messages by module
:colorized: an ANSI colorized text reporter


## MessageStyle {doc}
Styling of a message.

## _get_ansi_code {doc}
Return ANSI escape code corresponding to color and style.

    :param msg_style: the message style

    :raise KeyError: if a nonexistent color or style identifier is given

    :return: the built escape code
    

## colorize_ansi~2#expr:... {lead}
Remove for pylint 3.0

## colorize_ansi~3 {doc}
colorize message by wrapping it with ANSI escape codes

    :param msg: the message string to colorize

    :param msg_style: the message style
        or color (for backwards compatibility): the color of the message style

    :param style: the message's style elements, this will be deprecated

    :param \**kwargs: used to accept `color` parameter while it is being deprecated

    :return: the ANSI escaped string
    

## colorize_ansi~3#if:not isinstance(msg_style, MessageStyle) {lead}
TODO: 3.0: Remove deprecated typing and only accept MessageStyle as parameter

## colorize_ansi~3#if:msg_style.color is None and len(msg_style.style) == 0 {lead}
If both color and style are not defined, then leave the text as is

## colorize_ansi~3#if:escape_code {lead}
If invalid (or unknown) color, don't wrap msg with ANSI codes

## TextReporter {doc}
Reports messages and layouts in plain text.

## TextReporter.on_set_current_module {doc}
Set the format template to be used and check for unrecognized arguments.

## TextReporter.on_set_current_module#if:template == self._template {lead}
Return early if the template is the same as the previous one

## TextReporter.on_set_current_module#assign:self._template {lead}
Set template to the currently selected template

## TextReporter.on_set_current_module#assign:arguments {lead}
Check to see if all parameters in the template are attributes of the Message

## TextReporter.write_message {doc}
Convenience method to write a formatted message with class default template.

## TextReporter.handle_message {doc}
Manage message of different type and in the context of path.

## TextReporter._display {doc}
Launch layouts display.

## ParseableTextReporter {doc}
A reporter very similar to TextReporter, but display messages in a form
    recognized by most text editors :

    <filename>:<linenum>:<msg>
    

## VSTextReporter {doc}
Visual studio text reporter.

## ColorizedTextReporter {doc}
Simple TextReporter that colorizes text output.

## ColorizedTextReporter.COLOR_MAPPING#key:S/arg:("inverse",)/item:"inverse" {trail}
S stands for module Separator

## ColorizedTextReporter.__init__#if:color_mapping and not isinstance( list(color_mapping.values())[0], MessageStyle ) {lead}
TODO: 3.0: Remove deprecated typing and only accept ColorMappingDict as color_mapping parameter

## ColorizedTextReporter._get_decoration {doc}
Returns the message style as defined in self.color_mapping.

## ColorizedTextReporter.handle_message {doc}
Manage message of different types, and colorize output
        using ANSI escape codes.
        
