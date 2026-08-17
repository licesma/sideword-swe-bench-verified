from django.utils import six
from django.utils.six.moves import html_parser as _html_parser

try:
    HTMLParseError = _html_parser.HTMLParseError
except AttributeError:
    class HTMLParseError(Exception):
        pass

if six.PY3:
    class HTMLParser(_html_parser.HTMLParser):
        def __init__(self, convert_charrefs=False, **kwargs):
            _html_parser.HTMLParser.__init__(self, convert_charrefs=convert_charrefs, **kwargs)
else:
    HTMLParser = _html_parser.HTMLParser
