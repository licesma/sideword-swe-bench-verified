

import os
import sys
from datetime import datetime

from pylint import __version__

sys.path.append(os.path.abspath("exts"))



extensions = [
    "pylint_features",
    "pylint_extensions",
    "pylint_messages",
    "pylint_options",
    "sphinx.ext.autosectionlabel",
    "sphinx.ext.intersphinx",
]

templates_path = ["_templates"]

source_suffix = ".rst"


master_doc = "index"

project = "Pylint"
current_year = datetime.utcnow().year
copyright = f"2003-{current_year}, Logilab, PyCQA and contributors"  # pylint: disable=redefined-builtin

release = __version__



exclude_patterns = ["_build", "data/**"]





pygments_style = "sphinx"




html_theme = "furo"








html_last_updated_fmt = "%b %d, %Y"

smartquotes = False






html_show_sourcelink = True





htmlhelp_basename = "Pylintdoc"





latex_documents = [
    (
        "index",
        "Pylint.tex",
        "Pylint Documentation",
        "Logilab, PyCQA and contributors",
        "manual",
    )
]










man_pages = [
    ("index", "pylint", "Pylint Documentation", ["Logilab, PyCQA and contributors"], 1)
]

# pylint: disable-next=consider-using-namedtuple-or-dataclass
intersphinx_mapping = {
    "astroid": ("https://pylint.pycqa.org/projects/astroid/en/latest/", None),
    "python": ("https://docs.python.org/3", None),
}

autosectionlabel_prefix_document = True

linkcheck_ignore = ["https://github.com/PyCQA/pylint/blob/main/pylint/extensions/.*"]
