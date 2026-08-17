
import sys
import inspect
import os
import subprocess
from datetime import datetime

sys.path.insert(0, os.path.abspath('../..'))

import sympy

sys.path = ['ext'] + sys.path


extensions = ['sphinx.ext.autodoc', 'sphinx.ext.linkcode', 'sphinx_math_dollar',
              'sphinx.ext.mathjax', 'numpydoc', 'sympylive', 'sphinx_reredirects',
              'sphinx.ext.graphviz', 'matplotlib.sphinxext.plot_directive',
              'myst_parser'
              ]

redirects = {
    "install.rst": "guides/getting_started/install.html",
    "documentation-style-guide.rst": "guides/contributing/documentation-style-guide.html",
    "gotchas.rst": "explanation/gotchas.html",
    "special_topics/classification.rst": "explanation/classification.html",
    "special_topics/finite_diff_derivatives.rst": "explanation/finite_diff_derivatives.html",
    "special_topics/intro.rst": "explanation/index.html",
    "special_topics/index.rst": "explanation/index.html",
    "modules/index.rst": "reference/public/index.html",
    "modules/physics/index.rst": "reference/physics/index.html",
}


nitpicky = True

nitpick_ignore = [
    ('py:class', 'sympy.logic.boolalg.Boolean')
]

autodoc_inherit_docstrings = False

mathjax3_config = {
  "tex": {
    "inlineMath": [['\\(', '\\)']],
    "displayMath": [["\\[", "\\]"]],
  }
}

myst_enable_extensions = ["dollarmath", "linkify"]
myst_heading_anchors = 2

templates_path = ['_templates']

source_suffix = '.rst'

master_doc = 'index'

suppress_warnings = ['ref.citation', 'ref.footnote']

project = 'SymPy'
copyright = '{} SymPy Development Team'.format(datetime.utcnow().year)

version = sympy.__version__
release = version

today_fmt = '%B %d, %Y'





pygments_style = 'sphinx'

plot_html_show_source_link = False


html_style = 'default.css'

html_static_path = ['_static']

html_last_updated_fmt = '%b %d, %Y'

html_theme = "classic"

html_logo = '_static/sympylogo.png'
html_favicon = '../_build/logo/sympy-notailtext-favicon.ico'






html_domain_indices = ['py-modindex']


htmlhelp_basename = 'SymPydoc'





latex_documents = [('index', 'sympy-%s.tex' % release, 'SymPy Documentation',
                    'SymPy Development Team', 'manual', True)]

latex_elements = {
    'babel':     '',
    'fontenc': r'''
% Define version of \LaTeX that is usable in math mode
\let\OldLaTeX\LaTeX
\renewcommand{\LaTeX}{\text{\OldLaTeX}}

\usepackage{bm}
\usepackage{amssymb}
\usepackage{fontspec}
\usepackage[english]{babel}
\defaultfontfeatures{Mapping=tex-text}
\setmainfont{DejaVu Serif}
\setsansfont{DejaVu Sans}
\setmonofont{DejaVu Sans Mono}
''',
    'fontpkg':   '',
    'inputenc':  '',
    'utf8extra': '',
    'preamble':  r'''
'''
}

html_logo = '_static/sympylogo.png'
latex_logo = '_static/sympylogo_big.png'


latex_show_pagerefs = True

latex_use_modindex = False

default_role = 'math'
pngmath_divpng_args = ['-gamma 1.5', '-D 110']
pngmath_latex_preamble = '\\usepackage{amsmath}\n' \
    '\\usepackage{bm}\n' \
    '\\usepackage{amsfonts}\n' \
    '\\usepackage{amssymb}\n' \
    '\\setlength{\\parindent}{0pt}\n'

texinfo_documents = [
    (master_doc, 'sympy', 'SymPy Documentation', 'SymPy Development Team',
   'SymPy', 'Computer algebra system (CAS) in Python', 'Programming', 1),
]

graphviz_output_format = 'svg'


commit_hash_filepath = '../commit_hash.txt'
commit_hash = None
if os.path.isfile(commit_hash_filepath):
    with open(commit_hash_filepath) as f:
        commit_hash = f.readline()

if not commit_hash:
    try:
        commit_hash = subprocess.check_output(['git', 'rev-parse', 'HEAD'])
        commit_hash = commit_hash.decode('ascii')
        commit_hash = commit_hash.rstrip()
    except:
        import warnings
        warnings.warn(
            "Failed to get the git commit hash as the command " \
            "'git rev-parse HEAD' is not working. The commit hash will be " \
            "assumed as the SymPy master, but the lines may be misleading " \
            "or nonexistent as it is not the correct branch the doc is " \
            "built with. Check your installation of 'git' if you want to " \
            "resolve this warning.")
        commit_hash = 'master'

fork = 'sympy'
blobpath = \
    "https://github.com/{}/sympy/blob/{}/sympy/".format(fork, commit_hash)


def linkcode_resolve(domain, info):
    if domain != 'py':
        return

    modname = info['module']
    fullname = info['fullname']

    submod = sys.modules.get(modname)
    if submod is None:
        return

    obj = submod
    for part in fullname.split('.'):
        try:
            obj = getattr(obj, part)
        except Exception:
            return

    try:
        unwrap = inspect.unwrap
    except AttributeError:
        pass
    else:
        obj = unwrap(obj)

    try:
        fn = inspect.getsourcefile(obj)
    except Exception:
        fn = None
    if not fn:
        return

    try:
        source, lineno = inspect.getsourcelines(obj)
    except Exception:
        lineno = None

    if lineno:
        linespec = "#L%d-L%d" % (lineno, lineno + len(source) - 1)
    else:
        linespec = ""

    fn = os.path.relpath(fn, start=os.path.dirname(sympy.__file__))
    return blobpath + fn + linespec
