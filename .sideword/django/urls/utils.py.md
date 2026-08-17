---
style: plain
---

## get_callable {doc}

    Return a callable corresponding to lookup_view.
    * If lookup_view is already a callable, return it.
    * If lookup_view is a string import path that can be resolved to a callable,
      import that callable and return it, otherwise raise an exception
      (ImportError or ViewDoesNotExist).
    

## get_callable#if:not func_name {trail}
No '.' in lookup_view

## get_mod_func#try {lead}
Convert 'django.views.news.stories.story_detail' to
['django.views.news.stories', 'story_detail']
