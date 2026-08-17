# -*- coding: utf-8 -*-

import sys
import os
import warnings
import re

sys.path.insert(0, os.path.abspath('sphinxext'))

from github_link import make_linkcode_resolve
import sphinx_gallery


extensions = [
    'sphinx.ext.autodoc', 'sphinx.ext.autosummary',
    'numpydoc',
    'sphinx.ext.linkcode', 'sphinx.ext.doctest',
    'sphinx.ext.intersphinx',
    'sphinx.ext.imgconverter',
    'sphinx_gallery.gen_gallery',
    'sphinx_issues'
]

numpydoc_class_members_toctree = False


if os.environ.get('NO_MATHJAX'):
    extensions.append('sphinx.ext.imgmath')
    imgmath_image_format = 'svg'
else:
    extensions.append('sphinx.ext.mathjax')
    mathjax_path = ('https://cdn.jsdelivr.net/npm/mathjax@3/es5/'
                    'tex-chtml.js')

autodoc_default_options = {
    'members': True,
    'inherited-members': True
}

templates_path = ['templates']

autosummary_generate = True

source_suffix = '.rst'


master_doc = 'contents'

project = 'scikit-learn'
copyright = '2007 - 2019, scikit-learn developers (BSD License)'

import sklearn
version = sklearn.__version__
release = sklearn.__version__



exclude_patterns = ['_build', 'templates', 'includes', 'themes']

default_role = 'literal'

add_function_parentheses = False



pygments_style = 'sphinx'




html_theme = 'scikit-learn-modern'

html_theme_options = {'google_analytics': True,
                      'mathjax_path': mathjax_path}

html_theme_path = ['themes']



html_short_title = 'scikit-learn'

html_logo = 'logos/scikit-learn-logo-small.png'

html_favicon = 'logos/favicon.ico'

html_static_path = ['images']



html_additional_pages = {'index': 'index.html',
                         'documentation': 'documentation.html'}

html_domain_indices = False

html_use_index = False





htmlhelp_basename = 'scikit-learndoc'


latex_elements = {


    'preamble': r"""
        \usepackage{amsmath}\usepackage{amsfonts}\usepackage{bm}
        \usepackage{morefloats}\usepackage{enumitem} \setlistdepth{10}
        """
}

latex_documents = [('contents', 'user_guide.tex', 'scikit-learn user guide',
                    'scikit-learn developers', 'manual'), ]

latex_logo = "logos/scikit-learn-logo.png"


latex_domain_indices = False

trim_doctests_flags = True

intersphinx_mapping = {
    'python': ('https://docs.python.org/{.major}'.format(
        sys.version_info), None),
    'numpy': ('https://docs.scipy.org/doc/numpy/', None),
    'scipy': ('https://docs.scipy.org/doc/scipy/reference', None),
    'matplotlib': ('https://matplotlib.org/', None),
    'pandas': ('https://pandas.pydata.org/pandas-docs/stable/', None),
    'joblib': ('https://joblib.readthedocs.io/en/latest/', None),
}

if 'dev' in version:
    binder_branch = 'master'
else:
    match = re.match(r'^(\d+)\.(\d+)(?:\.\d+)?$', version)
    if match is None:
        raise ValueError(
            'Ill-formed version: {!r}. Expected either '
            "a version containing 'dev' "
            'or a version like X.Y or X.Y.Z.'.format(version))

    major, minor = match.groups()
    binder_branch = '{}.{}.X'.format(major, minor)

sphinx_gallery_conf = {
    'doc_module': 'sklearn',
    'backreferences_dir': os.path.join('modules', 'generated'),
    'show_memory': True,
    'reference_url': {
        'sklearn': None},
    'examples_dirs': ['../examples'],
    'gallery_dirs': ['auto_examples'],
    'binder': {
        'org': 'scikit-learn',
        'repo': 'scikit-learn',
        'binderhub_url': 'https://mybinder.org',
        'branch': binder_branch,
        'dependencies': './binder/requirements.txt',
        'use_jupyter_lab': True
    }
}


carousel_thumbs = {'sphx_glr_plot_classifier_comparison_001.png': 600}


from sklearn.experimental import enable_hist_gradient_boosting  # noqa
from sklearn.experimental import enable_iterative_imputer  # noqa


def make_carousel_thumbs(app, exception):
    if exception is not None:
        return
    print('Preparing carousel images')

    image_dir = os.path.join(app.builder.outdir, '_images')
    for glr_plot, max_width in carousel_thumbs.items():
        image = os.path.join(image_dir, glr_plot)
        if os.path.exists(image):
            c_thumb = os.path.join(image_dir, glr_plot[:-4] + '_carousel.png')
            sphinx_gallery.gen_rst.scale_image(image, c_thumb, max_width, 190)



issues_github_path = 'scikit-learn/scikit-learn'


def setup(app):
    app.connect('build-finished', make_carousel_thumbs)


linkcode_resolve = make_linkcode_resolve('sklearn',
                                         'https://github.com/scikit-learn/'
                                         'scikit-learn/blob/{revision}/'
                                         '{package}/{path}#L{lineno}')

warnings.filterwarnings("ignore", category=UserWarning,
                        message='Matplotlib is currently using agg, which is a'
                                ' non-GUI backend, so cannot show the figure.')

sklearn.set_config(print_changed_only=True)
