
from .constants import *
from .errors import *
from .utils import *
from .hub import *
from .client import *
from .integrated_client import *
from .hub_proxy import *


from astropy import config as _config


class Conf(_config.ConfigNamespace):

    use_internet = _config.ConfigItem(
        True,
        "Whether to allow `astropy.samp` to use "
        "the internet, if available.",
        aliases=['astropy.samp.utils.use_internet'])

    n_retries = _config.ConfigItem(10,
        "How many times to retry communications when they fail")


conf = Conf()
