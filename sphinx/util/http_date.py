
import time
from email.utils import formatdate, parsedate


def epoch_to_rfc1123(epoch: float) -> str:
    return formatdate(epoch, usegmt=True)


def rfc1123_to_epoch(rfc1123: str) -> float:
    t = parsedate(rfc1123)
    if t:
        return time.mktime(t)
    raise ValueError
