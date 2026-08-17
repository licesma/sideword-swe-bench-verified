

import xmlrpc.client as xmlrpc

from ..utils.exceptions import AstropyUserWarning


__all__ = ['SAMPWarning', 'SAMPHubError', 'SAMPClientError', 'SAMPProxyError']


class SAMPWarning(AstropyUserWarning):
    pass


class SAMPHubError(Exception):
    pass


class SAMPClientError(Exception):
    pass


class SAMPProxyError(xmlrpc.Fault):
    pass
