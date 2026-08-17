
import warnings

from ...utils.exceptions import AstropyDeprecationWarning, NoValue

__all__ = ['fnpickle', 'fnunpickle']


def fnunpickle(fileorname, number=0, usecPickle=NoValue):

    if usecPickle is not NoValue:
        warnings.warn('The "usecPickle" keyword is now deprecated.',
                      AstropyDeprecationWarning)

    import pickle

    if isinstance(fileorname, str):
        f = open(fileorname, 'rb')
        close = True
    else:
        f = fileorname
        close = False

    try:
        if number > 0:
            res = []
            for i in range(number):
                res.append(pickle.load(f))
        elif number < 0:
            res = []
            eof = False
            while not eof:
                try:
                    res.append(pickle.load(f))
                except EOFError:
                    eof = True
        else:
            res = pickle.load(f)
    finally:
        if close:
            f.close()

    return res


def fnpickle(object, fileorname, usecPickle=NoValue, protocol=None,
             append=False):

    if usecPickle is not NoValue:
        warnings.warn('The "usecPickle" keyword is now deprecated.',
                      AstropyDeprecationWarning)

    import pickle

    if protocol is None:
        protocol = pickle.HIGHEST_PROTOCOL

    if isinstance(fileorname, str):
        f = open(fileorname, 'ab' if append else 'wb')
        close = True
    else:
        f = fileorname
        close = False

    try:
        pickle.dump(object, f, protocol=protocol)
    finally:
        if close:
            f.close()
