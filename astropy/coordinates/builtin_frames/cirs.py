# -*- coding: utf-8 -*-

from ...utils.decorators import format_doc
from ..attributes import TimeAttribute
from ..baseframe import base_doc
from .baseradec import doc_components, BaseRADecFrame
from .utils import DEFAULT_OBSTIME

__all__ = ['CIRS']


doc_footer = """
    Other parameters
    ----------------
    obstime : `~astropy.time.Time`
        The time at which the observation is taken.  Used for determining the
        position of the Earth and its precession.
"""

@format_doc(base_doc, components=doc_components, footer=doc_footer)
class CIRS(BaseRADecFrame):

    obstime = TimeAttribute(default=DEFAULT_OBSTIME)


