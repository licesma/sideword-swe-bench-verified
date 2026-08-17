
from __future__ import annotations

import os
import urllib.parse
from typing import Any

import sphinx
from sphinx.application import Sphinx
from sphinx.environment import BuildEnvironment


def _get_domain_from_url(url: str) -> str:
    return url and urllib.parse.urlparse(url).hostname or ''


def create_nojekyll_and_cname(app: Sphinx, env: BuildEnvironment) -> None:
    if app.builder.format != 'html':
        return

    open(os.path.join(app.builder.outdir, '.nojekyll'), 'wb').close()
    cname_path = os.path.join(app.builder.outdir, 'CNAME')

    domain = _get_domain_from_url(app.config.html_baseurl)
    if domain and not domain.endswith(".github.io"):
        with open(cname_path, 'w', encoding="utf-8") as f:
            f.write(domain)
    else:
        try:
            os.unlink(cname_path)
        except FileNotFoundError:
            pass


def setup(app: Sphinx) -> dict[str, Any]:
    app.connect('env-updated', create_nojekyll_and_cname)
    return {'version': sphinx.__display_version__, 'parallel_read_safe': True}
