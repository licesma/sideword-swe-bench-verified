from functools import wraps


def no_append_slash(view_func):
    def wrapped_view(*args, **kwargs):
        return view_func(*args, **kwargs)
    wrapped_view.should_append_slash = False
    return wraps(view_func)(wrapped_view)
