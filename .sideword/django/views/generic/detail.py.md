---
style: plain
---

## SingleObjectMixin {doc}

    Provides the ability to retrieve a single object for further manipulation.
    

## SingleObjectMixin.get_object {doc}

        Returns the object the view is displaying.

        By default this requires `self.queryset` and a `pk` or `slug` argument
        in the URLconf, but subclasses can override this to return any object.
        

## SingleObjectMixin.get_object#if:queryset is None {lead}
Use a custom queryset if provided; this is required for subclasses
like DateDetailView

## SingleObjectMixin.get_object#assign:pk {lead}
Next, try looking up by primary key.

## SingleObjectMixin.get_object#if:slug is not None and (pk is None or self.query_pk_and_slug) {lead}
Next, try looking up by slug.

## SingleObjectMixin.get_object#if:pk is None and slug is None {lead}
If none of those are defined, it's an error.

## SingleObjectMixin.get_object#try/assign:obj {lead}
Get the single item from the filtered queryset

## SingleObjectMixin.get_queryset {doc}

        Return the `QuerySet` that will be used to look up the object.

        Note that this method is called by the default implementation of
        `get_object` and may not be called if `get_object` is overridden.
        

## SingleObjectMixin.get_slug_field {doc}

        Get the name of a slug field to be used to look up by slug.
        

## SingleObjectMixin.get_context_object_name {doc}

        Get the name to use for the object.
        

## SingleObjectMixin.get_context_data {doc}

        Insert the single object into the context dict.
        

## BaseDetailView {doc}

    A base view for displaying a single object
    

## SingleObjectTemplateResponseMixin.get_template_names {doc}

        Return a list of template names to be used for the request. May not be
        called if render_to_response is overridden. Returns the following list:

        * the value of ``template_name`` on the view (if provided)
        * the contents of the ``template_name_field`` field on the
          object instance that the view is operating upon (if available)
        * ``<app_label>/<model_name><template_name_suffix>.html``
        

## SingleObjectTemplateResponseMixin.get_template_names#try/except:ImproperlyConfigured/assign:names {lead}
If template_name isn't specified, it's not a problem --
we just start with an empty list.

## SingleObjectTemplateResponseMixin.get_template_names#try/except:ImproperlyConfigured/if:self.object and self.template_name_field {lead}
If self.template_name_field is set, grab the value of the field
of that name from the object; this is the most specific template
name, if given.

## SingleObjectTemplateResponseMixin.get_template_names#try/except:ImproperlyConfigured/if:isinstance(self.object, models.Model) {lead}
The least-specific option is the default <app>/<model>_detail.html;
only use this if the object in question is a model.

## SingleObjectTemplateResponseMixin.get_template_names#try/except:ImproperlyConfigured/if:not names {lead}
If we still haven't managed to find any template names, we should
re-raise the ImproperlyConfigured to alert the user.

## DetailView {doc}

    Render a "detail" view of an object.

    By default this is a model instance looked up from `self.queryset`, but the
    view will support display of *any* object by overriding `self.get_object()`.
    
