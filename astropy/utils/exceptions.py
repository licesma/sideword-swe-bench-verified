

class AstropyWarning(Warning):
    pass


class AstropyUserWarning(UserWarning, AstropyWarning):
    pass


class AstropyDeprecationWarning(AstropyWarning):
    pass


class AstropyPendingDeprecationWarning(PendingDeprecationWarning, AstropyWarning):
    pass


class AstropyBackwardsIncompatibleChangeWarning(AstropyWarning):
    pass

class _NoValue:
    def __repr__(self):
        return 'astropy.utils.exceptions.NoValue'


NoValue = _NoValue()
