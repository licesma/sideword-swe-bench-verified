---
style: plain
---

## <module> {doc}
Turn the examples section of a function docstring into a notebook.

## obj {lead}
Parse the docstring and get the examples section

## pat {lead}
Remove code indentation, the prompt, and mpl return variable

## cell_type {lead}
We always start with at least one line of text

## <module>#if:__name__ == "__main__"/for:line in lines/if:".. plot" in line or ":context:" in line {lead}
Ignore matplotlib plot directive

## <module>#if:__name__ == "__main__"/for:line in lines/if:not line {lead}
Ignore blank lines

## <module>#if:__name__ == "__main__"/for:line in lines/if:line_type(line) != cell_type/call:add_cell {lead}
We are on the first line of the next cell,
so package up the last cell

## <module>#if:__name__ == "__main__"/call:add_cell {lead}
Package the final cell
