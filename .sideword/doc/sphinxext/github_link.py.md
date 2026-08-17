---
style: plain
---

## _linkcode_resolve#assign:obj~2 {lead}
Unwrap the object to get the correct source
file in case that is wrapped by a decorator

## make_linkcode_resolve {doc}
Returns a linkcode_resolve function for the given URL format

    revision is a git commit reference (hash or name)

    package is the name of the root module of the package

    url_fmt is along the lines of ('https://github.com/USER/PROJECT/'
                                   'blob/{revision}/{package}/'
                                   '{path}#L{lineno}')
    
