---
style: plain
---

## <module> {doc}

    sphinx.environment.adapters.toctree
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

    Toctree adapter for sphinx.environment.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## <module>#if:False/import:sphinx.builders {lead}
For type annotation

## TocTree.note {doc}
Note a TOC tree directive in a document and gather information about
        file relations from it.
        

## TocTree.note#for:includefile in includefiles/call:self.env.files_to_rebuild.setdefault(includefile, set()).add {lead}
note that if the included file is rebuilt, this one must be
too (since the TOC of the included file could have changed)

## TocTree.resolve {doc}
Resolve a *toctree* node into individual bullet lists with titles
        as items, returning None (if no containing titles are found) or
        a new node.

        If *prune* is True, the tree is pruned to *maxdepth*, or if that is 0,
        to the value of the *maxdepth* option on the *toctree* node.
        If *titles_only* is True, only toplevel document titles will be in the
        resulting tree.
        If *collapse* is True, all branches not containing docname will
        be collapsed.
        

## TocTree.resolve#assign:toctree_ancestors {lead}
For reading the following two helper function, it is useful to keep
in mind the node structure of a toctree (using HTML-like node names
for brevity):

<ul>
  <li>
    <p><a></p>
    <p><a></p>
    ...
    <ul>
      ...
    </ul>
  </li>
</ul>

The transformation is made in two passes in order to avoid
interactions between marking and pruning the tree (see bug #1046).

## TocTree.resolve._toctree_add_classes {doc}
Add 'toctree-l%d' and 'current' classes to the toctree.

## TocTree.resolve._toctree_add_classes#for:subnode in node.children/if:isinstance(subnode, (addnodes.compact_paragraph, nodes.list_item))/call:subnode['classes'].append {lead}
for <p> and <li>, indicate the depth level and recurse

## TocTree.resolve._toctree_add_classes#for:subnode in node.children/if:isinstance(subnode, (addnodes.compact_paragraph, nodes.list_item))/elif:isinstance(subnode, nodes.bullet_list)/call:_toctree_add_classes {lead}
for <ul>, just recurse

## TocTree.resolve._toctree_add_classes#for:subnode in node.children/if:isinstance(subnode, (addnodes.compact_paragraph, nodes.list_item))/elif:isinstance(subnode, nodes.reference)/if:subnode['refuri'] == docname {lead}
for <a>, identify which entries point to the current
document and therefore may not be collapsed

## TocTree.resolve._toctree_add_classes#for:subnode in node.children/if:isinstance(subnode, (addnodes.compact_paragraph, nodes.list_item))/elif:isinstance(subnode, nodes.reference)/if:subnode['refuri'] == docname/if:not subnode['anchorname']/assign:branchnode {lead}
give the whole branch a 'current' class
(useful for styling it differently)

## TocTree.resolve._toctree_add_classes#for:subnode in node.children/if:isinstance(subnode, (addnodes.compact_paragraph, nodes.list_item))/elif:isinstance(subnode, nodes.reference)/if:subnode['refuri'] == docname/if:subnode.parent.parent.get('iscurrent') {lead}
mark the list_item as "on current page"

## TocTree.resolve._toctree_add_classes#for:subnode in node.children/if:isinstance(subnode, (addnodes.compact_paragraph, nodes.list_item))/elif:isinstance(subnode, nodes.reference)/if:subnode['refuri'] == docname/if:subnode.parent.parent.get('iscurrent')/return {lead}
but only if it's not already done

## TocTree.resolve._entries_from_toctree {doc}
Return TOC entries for a toctree node.

## TocTree.resolve._entries_from_toctree#for:(title, ref) in refs/try/if:url_re.match(ref)/elif:ref == 'self'/assign:ref {lead}
'self' refers to the document from which this
toctree originates

## TocTree.resolve._entries_from_toctree#for:(title, ref) in refs/try/if:url_re.match(ref)/elif:ref == 'self'/assign:toc {lead}
don't show subitems

## TocTree.resolve._entries_from_toctree#for:(title, ref) in refs/try/if:not toc.children/call:logger.warning {lead}
empty toc means: no titles will show up in the toctree

## TocTree.resolve._entries_from_toctree#for:(title, ref) in refs/try/except:KeyError/if:excluded(self.env.doc2path(ref, None)) {lead}
this is raised if the included file does not exist

## TocTree.resolve._entries_from_toctree#for:(title, ref) in refs/try/else/if:titles_only {lead}
if titles_only is given, only keep the main title and
sub-toctrees

## TocTree.resolve._entries_from_toctree#for:(title, ref) in refs/try/else/if:titles_only/assign:children {lead}
children of toc are:
- list_item + compact_paragraph + (reference and subtoc)
- only + subtoc
- toctree

## TocTree.resolve._entries_from_toctree#for:(title, ref) in refs/try/else/if:titles_only/for:toplevel in children {lead}
delete everything but the toplevel title(s)
and toctrees

## TocTree.resolve._entries_from_toctree#for:(title, ref) in refs/try/else/if:titles_only/for:toplevel in children/if:len(toplevel) > 1 {lead}
nodes with length 1 don't have any children anyway

## TocTree.resolve._entries_from_toctree#for:(title, ref) in refs/try/else/for:subtocnode in toc.traverse(addnodes.toctree) {lead}
resolve all sub-toctrees

## TocTree.resolve#assign:tocentries {lead}
NOTE: previously, this was separate=True, but that leads to artificial
separation when two or more toctree entries form a logical unit, so
separating mode is no longer used -- it's kept here for history's sake

## TocTree.resolve#if:caption/if:hasattr(toctree, 'uid')/assign:caption_node.uid {lead}
move uid to caption_node to translate it

## TocTree.resolve#call:_toctree_add_classes {lead}
prune the tree to maxdepth, also set toc depth and current classes

## TocTree.resolve#if:isinstance(newnode[-1], nodes.Element) and len(newnode[-1]) == 0 {trail}
No titles found

## TocTree.resolve#for:refnode in newnode.traverse(nodes.reference) {lead}
set the target paths in the toctrees (they are not known at TOC
generation time)

## TocTree._toctree_prune {doc}
Utility: Cut a TOC at a specified depth.

## TocTree._toctree_prune#for:subnode in node.children[:]/if:isinstance(subnode, (addnodes.compact_paragraph, nodes.list_item))/call:self._toctree_prune {lead}
for <p> and <li>, just recurse

## TocTree._toctree_prune#for:subnode in node.children[:]/if:isinstance(subnode, (addnodes.compact_paragraph, nodes.list_item))/elif:isinstance(subnode, nodes.bullet_list)/if:maxdepth > 0 and depth > maxdepth {lead}
for <ul>, determine if the depth is too large or if the
entry is to be collapsed

## TocTree._toctree_prune#for:subnode in node.children[:]/if:isinstance(subnode, (addnodes.compact_paragraph, nodes.list_item))/elif:isinstance(subnode, nodes.bullet_list)/if:maxdepth > 0 and depth > maxdepth/else/if:collapse and depth > 1 and 'iscurrent' not in subnode.parent {lead}
cull sub-entries whose parents aren't 'current'

## TocTree._toctree_prune#for:subnode in node.children[:]/if:isinstance(subnode, (addnodes.compact_paragraph, nodes.list_item))/elif:isinstance(subnode, nodes.bullet_list)/if:maxdepth > 0 and depth > maxdepth/else/if:collapse and depth > 1 and 'iscurrent' not in subnode.parent/else/call:self._toctree_prune {lead}
recurse on visible children

## TocTree.get_toc_for {doc}
Return a TOC nodetree -- for use on the same page only!

## TocTree.get_toc_for#try/except:KeyError/return {lead}
the document does not exist anymore: return a dummy node that
renders to nothing

## TocTree.get_toctree_for {doc}
Return the global TOC nodetree.
