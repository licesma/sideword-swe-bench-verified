---
style: plain
---

## ContentTypeManager._cache {lead}
Cache shared by all the get_for_* methods to speed up
ContentType retrieval.

## ContentTypeManager.get_for_model {doc}

        Returns the ContentType object for a given model, creating the
        ContentType if necessary. Lookups are cached so that subsequent lookups
        for the same model don't hit the database.
        

## ContentTypeManager.get_for_model#try~2 {lead}
The ContentType entry was not found in the cache, therefore we
proceed to load or create it.

## ContentTypeManager.get_for_model#try~2/assign:ct {lead}
Start with get() and not get_or_create() in order to use
the db_for_read (see #20401).

## ContentTypeManager.get_for_model#try~2/except:self.model.DoesNotExist/assign:ct, created {lead}
Not found in the database; we proceed to create it. This time
use get_or_create to take care of any race conditions.

## ContentTypeManager.get_for_models {doc}

        Given *models, returns a dictionary mapping {model: content_type}.
        

## ContentTypeManager.get_for_models#assign:results {lead}
Final results

## ContentTypeManager.get_for_models#assign:needed_app_labels {lead}
models that aren't already in the cache

## ContentTypeManager.get_for_models#for:opts in needed_opts/assign:ct {lead}
These weren't in the cache, or the DB, create them.

## ContentTypeManager.get_for_id {doc}

        Lookup a ContentType by ID. Uses the same shared cache as get_for_model
        (though ContentTypes are obviously not created on-the-fly by get_by_id).
        

## ContentTypeManager.get_for_id#try/except:KeyError/assign:ct {lead}
This could raise a DoesNotExist; that's correct behavior and will
make sure that only correct ctypes get stored in the cache dict.

## ContentTypeManager.clear_cache {doc}

        Clear out the content-type cache.
        

## ContentTypeManager._add_to_cache {doc}
Insert a ContentType into the cache.

## ContentTypeManager._add_to_cache#assign:key {lead}
Note it's possible for ContentType objects to be stale; model_class() will return None.
Hence, there is no reliance on model._meta.app_label here, just using the model fields instead.

## ContentType.model_class {doc}
Returns the Python model class for this type of content.

## ContentType.get_object_for_this_type {doc}

        Returns an object of this type for the keyword arguments given.
        Basically, this is a proxy around this object_type's get_object() model
        method. The ObjectNotExist exception, if thrown, will not be caught,
        so code that calls this method should catch it.
        

## ContentType.get_all_objects_for_this_type {doc}

        Returns all objects of this type for the keyword arguments given.
        
