---
style: plain
---

## get_tag_uri {doc}

    Create a TagURI.

    See https://web.archive.org/web/20110514113830/http://diveintomark.org/archives/2004/05/28/howto-atom-id
    

## SyndicationFeed {doc}
Base class for all syndication feeds. Subclasses should provide write()

## SyndicationFeed.add_item {doc}

        Add an item to the feed. All args are expected to be strings except
        pubdate and updateddate, which are datetime.datetime objects, and
        enclosures, which is an iterable of instances of the Enclosure class.
        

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

        Output the feed in the given encoding to outfile, which is a file-like
        object. Subclasses should override this.
        

## SyndicationFeed.writeString {doc}

        Return the feed in the given encoding as a string.
        

## SyndicationFeed.latest_post_date {doc}

        Return the latest item's pubdate or updateddate. If no items
        have either of these attributes this return the current UTC date/time.
        

## Enclosure {doc}
An RSS enclosure

## Enclosure.__init__ {doc}
All args are expected to be strings

## Rss201rev2Feed._version {lead}
Spec: https://cyber.harvard.edu/rss/rss.html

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
