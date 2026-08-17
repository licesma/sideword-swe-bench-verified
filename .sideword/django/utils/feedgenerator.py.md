---
style: plain
---

## rfc2822_date#assign:months {lead}
We can't use strftime() because it produces locale-dependent results, so
we have to map english month and day names manually

## rfc2822_date#assign:date {lead}
Support datetime objects older than 1900

## rfc2822_date#assign:dow {lead}
We do this ourselves to be timezone aware, email.Utils is not tz aware.

## rfc2822_date#if:six.PY2 {trail}
strftime returns a byte string in Python 2

## rfc2822_date#if:offset is None {lead}
Historically, this function assumes that naive datetimes are in UTC.

## rfc3339_date#assign:date {lead}
Support datetime objects older than 1900

## rfc3339_date#if:six.PY2 {trail}
strftime returns a byte string in Python 2

## rfc3339_date#if:offset is None {lead}
Historically, this function assumes that naive datetimes are in UTC.

## get_tag_uri {doc}

    Creates a TagURI.

    See http://web.archive.org/web/20110514113830/http://diveintomark.org/archives/2004/05/28/howto-atom-id
    

## SyndicationFeed {doc}
Base class for all syndication feeds. Subclasses should provide write()

## SyndicationFeed.__init__#if:ttl is not None/assign:ttl {lead}
Force ints to unicode

## SyndicationFeed.add_item {doc}

        Adds an item to the feed. All args are expected to be Python Unicode
        objects except pubdate and updateddate, which are datetime.datetime
        objects, and enclosures, which is an iterable of instances of the
        Enclosure class.
        

## SyndicationFeed.add_item#if:ttl is not None/assign:ttl {lead}
Force ints to unicode

## SyndicationFeed.root_attributes {doc}

        Return extra attributes to place on the root (i.e. feed/channel) element.
        Called from write().
        

## SyndicationFeed.add_root_elements {doc}

        Add elements in the root (i.e. feed/channel) element. Called
        from write().
        

## SyndicationFeed.item_attributes {doc}

        Return extra attributes to place on each item (i.e. item/entry) element.
        

## SyndicationFeed.add_item_elements {doc}

        Add elements on each item (i.e. item/entry) element.
        

## SyndicationFeed.write {doc}

        Outputs the feed in the given encoding to outfile, which is a file-like
        object. Subclasses should override this.
        

## SyndicationFeed.writeString {doc}

        Returns the feed in the given encoding as a string.
        

## SyndicationFeed.latest_post_date {doc}

        Returns the latest item's pubdate or updateddate. If no items
        have either of these attributes this returns the current UTC date/time.
        

## SyndicationFeed.latest_post_date#return {lead}
datetime.now(tz=utc) is slower, as documented in django.utils.timezone.now

## Enclosure {doc}
Represents an RSS enclosure

## Enclosure.__init__ {doc}
All args are expected to be Python Unicode objects

## Rss201rev2Feed._version {lead}
Spec: http://blogs.law.harvard.edu/tech/rss

## Rss201rev2Feed.add_item_elements#if:item["author_name"] and item["author_email"] {lead}
Author information.

## Rss201rev2Feed.add_item_elements#if:item['enclosures'] {lead}
Enclosure.

## Rss201rev2Feed.add_item_elements#for:cat in item['categories'] {lead}
Categories.

## Atom1Feed.content_type {lead}
Spec: https://tools.ietf.org/html/rfc4287

## Atom1Feed.add_item_elements#if:item['author_name'] is not None {lead}
Author information.

## Atom1Feed.add_item_elements#if:item['unique_id'] is not None {lead}
Unique ID.

## Atom1Feed.add_item_elements#if:item['description'] is not None {lead}
Summary.

## Atom1Feed.add_item_elements#for:enclosure in item['enclosures'] {lead}
Enclosures.

## Atom1Feed.add_item_elements#for:cat in item['categories'] {lead}
Categories.

## Atom1Feed.add_item_elements#if:item['item_copyright'] is not None {lead}
Rights.

## DefaultFeed {lead}
This isolates the decision of what the system default is, so calling code can
do "feedgenerator.DefaultFeed" instead of "feedgenerator.Rss201rev2Feed".
