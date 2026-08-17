
from astropy.coordinates.baseframe import base_doc
from astropy.utils.decorators import format_doc

from .baseradec import BaseRADecFrame, doc_components

__all__ = ["ICRS"]


@format_doc(base_doc, components=doc_components, footer="")
class ICRS(BaseRADecFrame):
    pass
