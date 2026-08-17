
import os
import sys

from django.utils import lru_cache, termcolors


def supports_color():
    plat = sys.platform
    supported_platform = plat != 'Pocket PC' and (plat != 'win32' or 'ANSICON' in os.environ)

    is_a_tty = hasattr(sys.stdout, 'isatty') and sys.stdout.isatty()
    if not supported_platform or not is_a_tty:
        return False
    return True


class Style(object):
    pass


def make_style(config_string=''):

    style = Style()

    color_settings = termcolors.parse_color_setting(config_string)

    for role in termcolors.PALETTES[termcolors.NOCOLOR_PALETTE]:
        if color_settings:
            format = color_settings.get(role, {})
            style_func = termcolors.make_style(**format)
        else:
            def style_func(x):
                return x
        setattr(style, role, style_func)

    style.ERROR_OUTPUT = style.ERROR

    return style


@lru_cache.lru_cache(maxsize=None)
def no_style():
    return make_style('nocolor')


def color_style():
    if not supports_color():
        return no_style()
    return make_style(os.environ.get('DJANGO_COLORS', ''))
