---
style: plain
---

## MODEL_METHODS_EXCLUDE {lead}
Exclude methods starting with these strings from documentation

## BaseAdminDocsView {doc}

    Base view for admindocs views.
    

## BaseAdminDocsView.template_name {lead}
Display an error message for people without docutils

## TemplateTagIndexView.get_context_data#try/except:ImproperlyConfigured/pass {lead}
Non-trivial TEMPLATES settings aren't supported (#24125).

## TemplateFilterIndexView.get_context_data#try/except:ImproperlyConfigured/pass {lead}
Non-trivial TEMPLATES settings aren't supported (#24125).

## ViewDetailView._get_view_func#if:get_resolver(urlconf)._is_callback(view)/try/return {lead}
Separate the module and function, e.g.
'mymodule.views.myview' -> 'mymodule.views', 'myview').

## ViewDetailView._get_view_func#if:get_resolver(urlconf)._is_callback(view)/try/except:ImportError/assign:mod, klass {lead}
Import may fail because view contains a class name, e.g.
'mymodule.views.ViewContainer.my_view', so mod takes the form
'mymodule.views.ViewContainer'. Parse it again to separate
the module and class.

## ModelDetailView.get_context_data#try~1 {lead}
Get the model class.

## ModelDetailView.get_context_data#assign:fields {lead}
Gather fields/field descriptions.

## ModelDetailView.get_context_data#for:field in opts.fields/if:isinstance(field, models.ForeignKey) {lead}
ForeignKey is a special case since the field will actually be a
descriptor that returns the other object

## ModelDetailView.get_context_data#for:field in opts.many_to_many {lead}
Gather many-to-many fields.

## ModelDetailView.get_context_data#for:func_name, func in model.__dict__.items() {lead}
Gather model methods.

## ModelDetailView.get_context_data#for:func_name, func in model.__dict__.items()/if:inspect.isfunction(func) or isinstance(func, (cached_property, property))/if:isinstance(func, (cached_property, property)) {lead}
Show properties, cached_properties, and methods without
arguments as fields. Otherwise, show as a 'method with
arguments'.

## ModelDetailView.get_context_data#for:func_name, func in model.__dict__.items()/if:inspect.isfunction(func) or isinstance(func, (cached_property, property))/if:isinstance(func, (cached_property, property))/else/assign:print_arguments {lead}
Join arguments with ', ' and in case of default value,
join it with '='. Use repr() so that strings will be
correctly displayed.

## ModelDetailView.get_context_data#for:rel in opts.related_objects {lead}
Gather related objects

## TemplateDetailView.get_context_data#try/except:ImproperlyConfigured/pass {lead}
Non-trivial TEMPLATES settings aren't supported (#24125).

## TemplateDetailView.get_context_data#try/else/for:index, directory in enumerate(default_engine.dirs) {lead}
This doesn't account for template loaders (#24128).

## get_return_data_type {lead}
\###################
Helper functions #
\###################

## get_return_data_type {doc}
Return a somewhat-helpful data type given a function name

## get_readable_field_data_type {doc}

    Return the description for a given field type, if it exists. Fields'
    descriptions can contain format strings, which will be interpolated with
    the values of field.__dict__ before being output.
    

## extract_views_from_urlpatterns {doc}

    Return a list of views from a list of urlpatterns.

    Each object in the returned list is a two-tuple: (view_func, regex)
    

## simplify_regex {doc}

    Clean up urlpattern regexes into something more readable by humans. For
    example, turn "^(?P<sport_slug>\w+)/athletes/(?P<athlete_slug>\w+)/$"
    into "/<sport_slug>/athletes/<athlete_slug>/".
    

## simplify_regex#assign:pattern~3 {lead}
clean up any outstanding regex-y characters.
