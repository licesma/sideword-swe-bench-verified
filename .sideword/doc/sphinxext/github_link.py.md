---
style: plain
---

## _linkcode_resolve#if:type(class_name) != str/assign:class_name {lead}
Python 2 only

## make_linkcode_resolve {doc}
Returns a linkcode_resolve function for the given URL format

    revision is a git commit reference (hash or name)

    package is the name of the root module of the package

    url_fmt is along the lines of ('https://github.com/USER/PROJECT/'
                                   'blob/{revision}/{package}/'
                                   '{path}#L{lineno}')
    
