# -*- coding: utf-8 -*-

import sys
import sympy



extensions = ['sphinx.ext.autodoc']

templates_path = ['.templates']

source_suffix = '.rst'

master_doc = 'index'

project = 'SymPy'
copyright = '2015, SymPy Development Team'

version = sympy.__version__
release = version

today_fmt = '%B %d, %Y'





pygments_style = 'sphinx'



html_style = 'default.css'

html_static_path = ['.static']

html_last_updated_fmt = '%b %d, %Y'







htmlhelp_basename = 'SymPydoc'





latex_documents = [('index', 'sympy.tex', 'SymPy Documentation',
                    'SymPy Development Team', 'manual')]



