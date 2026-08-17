---
style: sphinx
---

## index {doc}
Show all the posts, most recent first.

## get_post {doc}
Get a post and its author by id.

    Checks that the id exists and optionally that the current user is
    the author.

    :param id: id of post to get
    :param check_author: require the current user to be the author
    :return: the post with author information
    :raise 404: if a post with the given id doesn't exist
    :raise 403: if the current user isn't the author
    

## create {doc}
Create a new post for the current user.

## update {doc}
Update a post if the current user is the author.

## delete {doc}
Delete a post.

    Ensures that the post exists and that the logged in user is the
    author of the post.
    
