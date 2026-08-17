---
style: plain
---

## add_domain#if:url.startswith('//')/assign:url {lead}
Support network-path reference (see #16753) - RSS requires a protocol

## Feed.__call__#if:hasattr(self, 'item_pubdate') or hasattr(self, 'item_updateddate')/assign:response.headers['Last-Modified'] {lead}
if item_pubdate or item_updateddate is defined for the feed, set
header so as ConditionalGetMiddleware is able to send 304 NOT MODIFIED

## Feed.item_title#return {lead}
Titles should be double escaped by default (see #6533)

## Feed._get_dynamic_attr#if:callable(attr)/try {lead}
Check co_argcount rather than try/excepting the function and
catching the TypeError, because something inside the function
may raise the TypeError. This technique is more accurate.

## Feed._get_dynamic_attr#if:callable(attr)/if:code.co_argcount == 2 {trail}
one argument is 'self'

## Feed.feed_extra_kwargs {doc}

        Return an extra keyword arguments dictionary that is used when
        initializing the feed generator.
        

## Feed.item_extra_kwargs {doc}

        Return an extra keyword arguments dictionary that is used with
        the `add_item` call of the feed generator.
        

## Feed.get_context_data {doc}

        Return a dictionary to use as extra context if either
        ``self.description_template`` or ``self.item_template`` are used.

        Default implementation preserves the old behavior
        of using {'obj': item, 'site': current_site} as the context.
        

## Feed.get_feed {doc}

        Return a feedgenerator.DefaultFeed object, fully populated, for
        this feed. Raise FeedDoesNotExist for invalid parameters.
        
