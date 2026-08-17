from ctypes import c_void_p, string_at

from django.contrib.gis.gdal.error import (
    GDALException, SRSException, check_err,
)
from django.contrib.gis.gdal.libgdal import lgdal
from django.utils import six


def arg_byref(args, offset=-1):
    return args[offset]._obj.value


def ptr_byref(args, offset=-1):
    return args[offset]._obj


def check_const_string(result, func, cargs, offset=None, cpl=False):
    if offset:
        check_err(result, cpl=cpl)
        ptr = ptr_byref(cargs, offset)
        return ptr.value
    else:
        return result


def check_string(result, func, cargs, offset=-1, str_result=False):
    if str_result:
        ptr = result
        if not ptr:
            s = None
        else:
            s = string_at(result)
    else:
        check_err(result)
        ptr = ptr_byref(cargs, offset)
        s = ptr.value
    if ptr:
        lgdal.VSIFree(ptr)
    return s



def check_envelope(result, func, cargs, offset=-1):
    env = ptr_byref(cargs, offset)
    return env


def check_geom(result, func, cargs):
    if isinstance(result, six.integer_types):
        result = c_void_p(result)
    if not result:
        raise GDALException('Invalid geometry pointer returned from "%s".' % func.__name__)
    return result


def check_geom_offset(result, func, cargs, offset=-1):
    check_err(result)
    geom = ptr_byref(cargs, offset=offset)
    return check_geom(geom, func, cargs)


def check_srs(result, func, cargs):
    if isinstance(result, six.integer_types):
        result = c_void_p(result)
    if not result:
        raise SRSException('Invalid spatial reference pointer returned from "%s".' % func.__name__)
    return result


def check_arg_errcode(result, func, cargs, cpl=False):
    check_err(arg_byref(cargs), cpl=cpl)
    return result


def check_errcode(result, func, cargs, cpl=False):
    check_err(result, cpl=cpl)


def check_pointer(result, func, cargs):
    if isinstance(result, six.integer_types):
        result = c_void_p(result)
    if result:
        return result
    else:
        raise GDALException('Invalid pointer returned from "%s"' % func.__name__)


def check_str_arg(result, func, cargs):
    dbl = result
    ptr = cargs[-1]._obj
    return dbl, ptr.value.decode()
