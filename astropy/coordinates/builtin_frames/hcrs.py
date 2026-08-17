
from astropy.coordinates.attributes import TimeAttribute
from astropy.coordinates.baseframe import base_doc
from astropy.utils.decorators import format_doc

from .baseradec import BaseRADecFrame, doc_components
from .utils import DEFAULT_OBSTIME

__all__ = ["HCRS"]


doc_footer = """
    Other parameters
    ----------------
    obstime : `~astropy.time.Time`
        The time at which the observation is taken.  Used for determining the
        position of the Sun.
"""


@format_doc(base_doc, components=doc_components, footer=doc_footer)
class HCRS(BaseRADecFrame):

    obstime = TimeAttribute(default=DEFAULT_OBSTIME)


