# -*- coding: utf-8 -*-

from __future__ import unicode_literals

import sys
from os.path import abspath, dirname, join

sys.setrecursionlimit(2000)

sys.path.insert(1, dirname(dirname(abspath(__file__))))

sys.path.append(abspath(join(dirname(__file__), "_ext")))


needs_sphinx = '1.3'

extensions = [
    "djangodocs",
    "sphinx.ext.intersphinx",
    "sphinx.ext.viewcode",
    "ticket_role",
    "cve_role",
]

if 'spelling' in sys.argv:
    extensions.append("sphinxcontrib.spelling")

spelling_lang = 'en_US'

spelling_word_list_filename = 'spelling_wordlist'


source_suffix = '.txt'


master_doc = 'contents'

project = 'Django'
copyright = 'Django Software Foundation and contributors'


version = '1.11'
try:
    from django import VERSION, get_version
except ImportError:
    release = version
else:
    def django_release():
        pep440ver = get_version()
        if VERSION[3:5] == ('alpha', 0) and 'dev' not in pep440ver:
            return pep440ver + '.dev'
        return pep440ver

    release = django_release()

django_next_version = '1.11'


locale_dirs = ['locale/']

today_fmt = '%B %d, %Y'

exclude_patterns = ['_build']


add_function_parentheses = True

add_module_names = False

show_authors = False

pygments_style = 'trac'

intersphinx_mapping = {
    'python': ('https://docs.python.org/3/', None),
    'sphinx': ('http://sphinx-doc.org/', None),
    'six': ('https://pythonhosted.org/six/', None),
    'formtools': ('https://django-formtools.readthedocs.io/en/latest/', None),
    'psycopg2': ('http://initd.org/psycopg/docs/', None),
}

intersphinx_cache_limit = 90

suppress_warnings = ['app.add_directive']


html_theme = "djangodocs"


html_theme_path = ["_theme"]






html_last_updated_fmt = '%b %d, %Y'

html_use_smartypants = True

html_translator_class = "djangodocs.DjangoHTMLTranslator"



html_additional_pages = {}









htmlhelp_basename = 'Djangodoc'

modindex_common_prefix = ["django."]

rst_epilog = """
.. |django-users| replace:: :ref:`django-users <django-users-mailing-list>`
.. |django-core-mentorship| replace:: :ref:`django-core-mentorship <django-core-mentorship-mailing-list>`
.. |django-developers| replace:: :ref:`django-developers <django-developers-mailing-list>`
.. |django-announce| replace:: :ref:`django-announce <django-announce-mailing-list>`
.. |django-updates| replace:: :ref:`django-updates <django-updates-mailing-list>`
"""


latex_elements = {
    'preamble': (
        '\\DeclareUnicodeCharacter{2264}{\\ensuremath{\\le}}'
        '\\DeclareUnicodeCharacter{2265}{\\ensuremath{\\ge}}'
        '\\DeclareUnicodeCharacter{2665}{[unicode-heart]}'
        '\\DeclareUnicodeCharacter{2713}{[unicode-checkmark]}'
    ),
}

latex_documents = [
    ('contents', 'django.tex', 'Django Documentation',
     'Django Software Foundation', 'manual'),
]









man_pages = [(
    'ref/django-admin',
    'django-admin',
    'Utility script for the Django Web framework',
    ['Django Software Foundation'],
    1
), ]



texinfo_documents = [(
    master_doc, "django", "", "", "Django",
    "Documentation of the Django framework", "Web development", False
)]



epub_title = project
epub_author = 'Django Software Foundation'
epub_publisher = 'Django Software Foundation'
epub_copyright = copyright


epub_theme = 'djangodocs-epub'





epub_cover = ('', 'epub-cover.html')












cve_url = 'https://web.nvd.nist.gov/view/vuln/detail?vulnId=%s'
ticket_url = 'https://code.djangoproject.com/ticket/%s'
