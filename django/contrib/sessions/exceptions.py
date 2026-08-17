from django.core.exceptions import SuspiciousOperation


class InvalidSessionKey(SuspiciousOperation):
    pass


class SuspiciousSession(SuspiciousOperation):
    pass
