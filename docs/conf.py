# -*- coding: utf-8 -*-

import sys, os

sys.path.insert(0, os.path.abspath('..'))
import requests
from requests import __version__



extensions = [
    'sphinx.ext.autodoc',
    'sphinx.ext.intersphinx',
]

templates_path = ['_templates']

source_suffix = '.rst'


master_doc = 'index'

project = u'Requests'
copyright = u'2015. A <a href="http://kennethreitz.com/pages/open-projects.html">Kenneth Reitz</a> Project'

version = __version__
release = version



exclude_patterns = ['_build']





pygments_style = 'flask_theme_support.FlaskyStyle'




html_theme = 'default'








html_static_path = ['_static']



html_sidebars = {
    'index':    ['sidebarintro.html', 'sourcelink.html', 'searchbox.html'],
    '**':       ['sidebarlogo.html', 'localtoc.html', 'relations.html',
                 'sourcelink.html', 'searchbox.html']
}





html_show_sourcelink = False

html_show_sphinx = False




htmlhelp_basename = 'Requestsdoc'





latex_documents = [
  ('index', 'Requests.tex', u'Requests Documentation',
   u'Kenneth Reitz', 'manual'),
]










man_pages = [
    ('index', 'requests', u'Requests Documentation',
     [u'Kenneth Reitz'], 1)
]



texinfo_documents = [
  ('index', 'Requests', u'Requests Documentation', u'Kenneth Reitz',
   'Requests', 'One line description of project.', 'Miscellaneous'),
]

texinfo_appendices = []

sys.path.append(os.path.abspath('_themes'))
html_theme_path = ['_themes']
html_theme = 'kr'

intersphinx_mapping = {'urllib3': ('http://urllib3.readthedocs.org/en/latest', None)}
