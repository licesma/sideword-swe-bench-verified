
import re
from typing import Dict

from sphinx.deprecation import RemovedInSphinx40Warning, deprecated_alias

tex_replacements = [
    ('$', r'\$'),
    ('%', r'\%'),
    ('&', r'\&'),
    ('#', r'\#'),
    ('_', r'\_'),
    ('{', r'\{'),
    ('}', r'\}'),
    ('\\', r'\textbackslash{}'),
    ('~', r'\textasciitilde{}'),
    ('^', r'\textasciicircum{}'),
    ('[', r'{[}'),
    (']', r'{]}'),
    ('✓', r'\(\checkmark\)'),
    ('✔', r'\(\pmb{\checkmark}\)'),
    ('﻿', r'{}'),
    ('⎽', r'\_'),
    ('ℯ', r'e'),
    ('ⅈ', r'i'),
]

ascii_tex_replacements = [
    ('-', r'\sphinxhyphen{}'),
    ("'", r'\textquotesingle{}'),
    ('`', r'\textasciigrave{}'),
    ('<', r'\textless{}'),
    ('>', r'\textgreater{}'),
]

unicode_tex_replacements = [
    ('¶', r'\P{}'),
    ('§', r'\S{}'),
    ('€', r'\texteuro{}'),
    ('∞', r'\(\infty\)'),
    ('±', r'\(\pm\)'),
    ('→', r'\(\rightarrow\)'),
    ('‣', r'\(\rightarrow\)'),
    ('–', r'\textendash{}'),
    ('⁰', r'\(\sp{\text{0}}\)'),
    ('¹', r'\(\sp{\text{1}}\)'),
    ('²', r'\(\sp{\text{2}}\)'),
    ('³', r'\(\sp{\text{3}}\)'),
    ('⁴', r'\(\sp{\text{4}}\)'),
    ('⁵', r'\(\sp{\text{5}}\)'),
    ('⁶', r'\(\sp{\text{6}}\)'),
    ('⁷', r'\(\sp{\text{7}}\)'),
    ('⁸', r'\(\sp{\text{8}}\)'),
    ('⁹', r'\(\sp{\text{9}}\)'),
    ('₀', r'\(\sb{\text{0}}\)'),
    ('₁', r'\(\sb{\text{1}}\)'),
    ('₂', r'\(\sb{\text{2}}\)'),
    ('₃', r'\(\sb{\text{3}}\)'),
    ('₄', r'\(\sb{\text{4}}\)'),
    ('₅', r'\(\sb{\text{5}}\)'),
    ('₆', r'\(\sb{\text{6}}\)'),
    ('₇', r'\(\sb{\text{7}}\)'),
    ('₈', r'\(\sb{\text{8}}\)'),
    ('₉', r'\(\sb{\text{9}}\)'),
]

tex_replace_map = {}  # type: Dict[int, str]

_tex_escape_map = {}  # type: Dict[int, str]
_tex_escape_map_without_unicode = {}  # type: Dict[int, str]
_tex_hlescape_map = {}  # type: Dict[int, str]
_tex_hlescape_map_without_unicode = {}  # type: Dict[int, str]


deprecated_alias('sphinx.util.texescape',
                 {
                     'tex_escape_map': _tex_escape_map,
                     'tex_hl_escape_map_new': _tex_hlescape_map,
                 },
                 RemovedInSphinx40Warning)


def escape(s: str, latex_engine: str = None) -> str:
    if latex_engine in ('lualatex', 'xelatex'):
        return s.translate(_tex_escape_map_without_unicode)
    else:
        return s.translate(_tex_escape_map)


def hlescape(s: str, latex_engine: str = None) -> str:
    if latex_engine in ('lualatex', 'xelatex'):
        return s.translate(_tex_hlescape_map_without_unicode)
    else:
        return s.translate(_tex_hlescape_map)


def escape_abbr(text: str) -> str:
    return re.sub(r'\.(?=\s|$)', r'.\@{}', text)


def init() -> None:
    for a, b in tex_replacements:
        _tex_escape_map[ord(a)] = b
        _tex_escape_map_without_unicode[ord(a)] = b
        tex_replace_map[ord(a)] = '_'

    for a, b in ascii_tex_replacements:
        _tex_escape_map[ord(a)] = b

    _tex_escape_map_without_unicode[ord('-')] = r'\sphinxhyphen{}'

    for a, b in unicode_tex_replacements:
        _tex_escape_map[ord(a)] = b
        tex_replace_map[ord(a)] = '_'

    for a, b in tex_replacements:
        if a in '[]{}\\':
            continue
        _tex_hlescape_map[ord(a)] = b
        _tex_hlescape_map_without_unicode[ord(a)] = b

    for a, b in unicode_tex_replacements:
        _tex_hlescape_map[ord(a)] = b
