---
style: plain
---

## <module> {doc}

Script to autogenerate pyplot wrappers.

When this script is run, the current contents of pyplot are
split into generatable and non-generatable content (via the magic header
:attr:`PYPLOT_MAGIC_HEADER`) and the generatable content is overwritten.
Hence, the non-generatable content should be edited in the pyplot.py file
itself, whereas the generatable content must be edited via templates in
this file.


## <module>#import:inspect~1 {lead}
Although it is possible to dynamically generate the pyplot functions at
runtime with the proper signatures, a static pyplot.py is simpler for static
analysis tools to parse.

## <module>#import:numpy {lead}
This line imports the installed copy of matplotlib, and not the local copy.

## PYPLOT_MAGIC_HEADER {lead}
This is the magic line that must exist in pyplot, after which the boilerplate
content will be appended.

## CMAP_TEMPLATE {lead}
Used for colormap functions

## boilerplate_gen {doc}
Generator of lines for the automated part of pyplot.

## boilerplate_gen#assign:_commands {lead}
These methods are all simple wrappers of Axes methods by the same name.

## boilerplate_gen#assign:_commands/item:'sci:_sci' {lead}
pyplot name : real name

## boilerplate_gen.value_formatter {doc}

        Format function default values as needed for inspect.formatargspec.
        The interesting part is a hard-coded list of functions used
        as defaults in pyplot methods.
        

## boilerplate_gen#for:spec in _commands/if:func in cmappable {lead}
For some commands, an additional line is needed to set the color map.

## boilerplate_gen#for:spec in _commands/assign:sig~1 {lead}
Get signature of wrapped function.

## boilerplate_gen#for:spec in _commands/assign:params {lead}
Replace self argument.

## boilerplate_gen#for:spec in _commands/if:len('def ' + func + sig) >= 80/assign:sig {lead}
Move opening parenthesis before newline.

## boilerplate_gen#for:spec in _commands/assign:call {lead~1}
How to call the wrapped function.

## boilerplate_gen#for:spec in _commands/assign:call {lead~2}
Pass "intended-as-positional" parameters positionally to avoid
forcing third-party subclasses to reproduce the parameter names.

## boilerplate_gen#for:spec in _commands/assign:call {lead~3}
Only pass the data kwarg if it is actually set, to avoid forcing
third-party subclasses to support it.

## boilerplate_gen#for:spec in _commands/assign:call {lead~4}
Intentionally crash for Parameter.POSITIONAL_ONLY.

## boilerplate_gen#for:spec in _commands/assign:MAX_CALL_PREFIX {trail}
len('    __ret = gca().')

## boilerplate_gen#for:spec in _commands/for:reserved in ('gca', 'gci', '__ret') {lead}
Bail out in case of name collision.

## boilerplate_gen#for:name in cmaps {lead}
add all the colormaps (autumn, hsv, ....)

## <module>#if:__name__ == '__main__'/call:build_pyplot {lead}
Write the matplotlib.pyplot file.
