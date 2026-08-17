
from __future__ import annotations

import re
import sys

from docutils.parsers.rst.states import Body

field_list_item_re = re.compile(Body.patterns['field_marker'])


def separate_metadata(s: str) -> tuple[str, dict[str, str]]:
    in_other_element = False
    metadata: dict[str, str] = {}
    lines = []

    if not s:
        return s, metadata

    for line in prepare_docstring(s):
        if line.strip() == '':
            in_other_element = False
            lines.append(line)
        else:
            matched = field_list_item_re.match(line)
            if matched and not in_other_element:
                field_name = matched.group()[1:].split(':', 1)[0]
                if field_name.startswith('meta '):
                    name = field_name[5:].strip()
                    metadata[name] = line[matched.end():].strip()
                else:
                    lines.append(line)
            else:
                in_other_element = True
                lines.append(line)

    return '\n'.join(lines), metadata


def prepare_docstring(s: str, tabsize: int = 8) -> list[str]:
    lines = s.expandtabs(tabsize).splitlines()
    margin = sys.maxsize
    for line in lines[1:]:
        content = len(line.lstrip())
        if content:
            indent = len(line) - content
            margin = min(margin, indent)
    if len(lines):
        lines[0] = lines[0].lstrip()
    if margin < sys.maxsize:
        for i in range(1, len(lines)):
            lines[i] = lines[i][margin:]
    while lines and not lines[0]:
        lines.pop(0)
    if lines and lines[-1]:
        lines.append('')
    return lines


def prepare_commentdoc(s: str) -> list[str]:
    result = []
    lines = [line.strip() for line in s.expandtabs().splitlines()]
    for line in lines:
        if line.startswith('#:'):
            line = line[2:]
            if line and line[0] == ' ':
                line = line[1:]
            result.append(line)
    if result and result[-1]:
        result.append('')
    return result
