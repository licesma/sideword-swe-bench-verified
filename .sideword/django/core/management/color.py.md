---
style: plain
---

## <module> {doc}

Sets up the terminal color scheme.


## supports_color {doc}

    Return True if the running system's terminal supports color,
    and False otherwise.
    

## supports_color.vt_codes_enabled_in_windows_registry {doc}

        Check the Windows Registry to see if VT code handling has been enabled
        by default, see https://superuser.com/a/1300251/447564.
        

## supports_color.vt_codes_enabled_in_windows_registry#try/import:winreg {lead}
winreg is only available on Windows.

## supports_color#assign:is_a_tty {lead}
isatty is not always implemented, #6223.

## supports_color#return {lead~1}
Windows Terminal supports VT codes.

## supports_color#return {lead~2}
Microsoft Visual Studio Code's built-in terminal supports colors.

## make_style {doc}

    Create a Style object from the given config_string.

    If config_string is empty django.utils.termcolors.DEFAULT_PALETTE is used.
    

## make_style#for:role in termcolors.PALETTES[termcolors.NOCOLOR_PALETTE] {lead}
The nocolor palette has all available roles.
Use that palette as the basis for populating
the palette as defined in the environment.

## make_style#assign:style.ERROR_OUTPUT {lead}
For backwards compatibility,
set style for ERROR_OUTPUT == ERROR

## no_style {doc}

    Return a Style object with no color scheme.
    

## color_style {doc}

    Return a Style object from the Django color scheme.
    
