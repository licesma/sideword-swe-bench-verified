

from astropy.utils.data import get_pkg_data_filename

__all__ = [
    "SAMP_STATUS_OK",
    "SAMP_STATUS_WARNING",
    "SAMP_STATUS_ERROR",
    "SAFE_MTYPES",
    "SAMP_ICON",
]

__profile_version__ = "1.3"

SAMP_STATUS_OK = "samp.ok"
SAMP_STATUS_WARNING = "samp.warning"
SAMP_STATUS_ERROR = "samp.error"

SAFE_MTYPES = [
    "samp.app.*",
    "samp.msg.progress",
    "table.*",
    "image.*",
    "coord.*",
    "spectrum.*",
    "bibcode.*",
    "voresource.*",
]

with open(get_pkg_data_filename("data/astropy_icon.png"), "rb") as f:
    SAMP_ICON = f.read()
