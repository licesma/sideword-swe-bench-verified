---
style: plain
---

## <module> {doc}

termcolors.py


## colorize {doc}

    Returns your text, enclosed in ANSI graphics codes.

    Depends on the keyword arguments 'fg' and 'bg', and the contents of
    the opts tuple/list.

    Returns the RESET code if no parameters are given.

    Valid colors:
        'black', 'red', 'green', 'yellow', 'blue', 'magenta', 'cyan', 'white'

    Valid options:
        'bold'
        'underscore'
        'blink'
        'reverse'
        'conceal'
        'noreset' - string will not be auto-terminated with the RESET code

    Examples:
        colorize('hello', fg='red', bg='blue', opts=('blink',))
        colorize()
        colorize('goodbye', opts=('underscore',))
        print(colorize('first line', fg='red', opts=('noreset',)))
        print('this should be red too')
        print(colorize('and so should this'))
        print('this should not be red')
    

## make_style {doc}

    Returns a function with default parameters for colorize()

    Example:
        bold_red = make_style(opts=('bold',), fg='red')
        print(bold_red('hello'))
        KEYWORD = make_style(fg='yellow')
        COMMENT = make_style(fg='blue', opts=('bold',))
    

## parse_color_setting {doc}
Parse a DJANGO_COLORS environment variable to produce the system palette

    The general form of a palette definition is:

        "palette;role=fg;role=fg/bg;role=fg,option,option;role=fg/bg,option,option"

    where:
        palette is a named palette; one of 'light', 'dark', or 'nocolor'.
        role is a named style used by Django
        fg is a background color.
        bg is a background color.
        option is a display options.

    Specifying a named palette is the same as manually specifying the individual
    definitions for each role. Any individual definitions following the palette
    definition will augment the base palette definition.

    Valid roles:
        'error', 'success', 'warning', 'notice', 'sql_field', 'sql_coltype',
        'sql_keyword', 'sql_table', 'http_info', 'http_success',
        'http_redirect', 'http_not_modified', 'http_bad_request',
        'http_not_found', 'http_server_error', 'migrate_heading',
        'migrate_label'

    Valid colors:
        'black', 'red', 'green', 'yellow', 'blue', 'magenta', 'cyan', 'white'

    Valid options:
        'bold', 'underscore', 'blink', 'reverse', 'conceal', 'noreset'
    

## parse_color_setting#assign:parts {lead}
Split the color configuration into parts

## parse_color_setting#for:part in parts/if:part in PALETTES/call:palette.update {lead}
A default palette has been specified

## parse_color_setting#for:part in parts/if:part in PALETTES/elif:'=' in part/assign:definition {lead}
Process a palette defining string

## parse_color_setting#for:part in parts/if:part in PALETTES/elif:'=' in part/assign:role, instructions {lead}
Break the definition into the role,
plus the list of specific instructions.
The role must be in upper case

## parse_color_setting#for:part in parts/if:part in PALETTES/elif:'=' in part/assign:colors {lead}
The first instruction can contain a slash
to break apart fg/bg.

## parse_color_setting#for:part in parts/if:part in PALETTES/elif:'=' in part/assign:opts {lead}
All remaining instructions are options

## parse_color_setting#for:part in parts/if:part in PALETTES/elif:'=' in part/if:role in PALETTES[NOCOLOR_PALETTE] and definition {lead}
The nocolor palette has all available roles.
Use that palette as the basis for determining
if the role is valid.

## parse_color_setting#if:palette == PALETTES[NOCOLOR_PALETTE] {lead}
If there are no colors specified, return the empty palette.
