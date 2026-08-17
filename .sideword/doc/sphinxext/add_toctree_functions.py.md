---
style: numpy
---

## <module> {doc}
Inspired by https://github.com/pandas-dev/pydata-sphinx-theme

BSD 3-Clause License

Copyright (c) 2018, pandas
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

* Redistributions of source code must retain the above copyright notice, this
  list of conditions and the following disclaimer.

* Redistributions in binary form must reproduce the above copyright notice,
  this list of conditions and the following disclaimer in the documentation
  and/or other materials provided with the distribution.

* Neither the name of the copyright holder nor the names of its
  contributors may be used to endorse or promote products derived from
  this software without specific prior written permission.

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS"
AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE
IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE
DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE
FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL
DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR
SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER
CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY,
OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE
OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.


## add_toctree_functions {doc}
Add functions so Jinja templates can add toctree objects.

    This converts the docutils nodes into a nested dictionary that Jinja can
    use in our templating.
    

## add_toctree_functions.get_nav_object {doc}
Return a list of nav links that can be accessed from Jinja.

        Parameters
        ----------
        maxdepth: int
            How many layers of TocTree will be returned
        collapse: bool
            Whether to only include sub-pages of the currently-active page,
            instead of sub-pages of all top-level pages of the site.
        numbered: bool
            Whether to add section number to title
        kwargs: key/val pairs
            Passed to the `TocTree.get_toctree_for` Sphinx method
        

## add_toctree_functions.get_nav_object#assign:toctree {lead}
The TocTree will contain the full site TocTree including sub-pages.
"collapse=True" collapses sub-pages of non-active TOC pages.
maxdepth controls how many TOC levels are returned

## add_toctree_functions.get_nav_object#if:toctree is None {lead}
If no toctree is defined (AKA a single-page site), skip this

## add_toctree_functions.get_nav_object#assign:toc_items {lead}
toctree has this structure
  <caption>
  <bullet_list>
      <list_item classes="toctree-l1">
      <list_item classes="toctree-l1">
`list_item`s are the actual TOC links and are the only thing we want

## add_toctree_functions.get_nav_object#assign:nav {lead}
Now convert our docutils nodes into dicts that Jinja can use

## docutils_node_to_jinja {doc}
Convert a docutils node to a structure that can be read by Jinja.

    Parameters
    ----------
    list_item : docutils list_item node
        A parent item, potentially with children, corresponding to the level
        of a TocTree.
    only_pages : bool
        Only include items for full pages in the output dictionary. Exclude
        anchor links (TOC items with a URL that starts with #)
    numbered: bool
        Whether to add section number to title

    Returns
    -------
    nav : dict
        The TocTree, converted into a dictionary with key/values that work
        within Jinja.
    

## docutils_node_to_jinja#assign:reference {lead}
We assume this structure of a list item:
<list_item>
    <compact_paragraph >
        <reference> <-- the thing we want

## docutils_node_to_jinja#if:only_pages and "#" in url {lead}
If we've got an anchor link, skip it if we wish

## docutils_node_to_jinja#assign:nav {lead}
Converting the docutils attributes into jinja-friendly objects

## docutils_node_to_jinja#assign:nav["children"] {lead}
Recursively convert children as well
If there are sub-pages for this list_item, there should be two children:
a paragraph, and a bullet_list.

## docutils_node_to_jinja#if:len(list_item.children) > 1/assign:subpage_list {lead}
The `.children` of the bullet_list has the nodes of the sub-pages.
