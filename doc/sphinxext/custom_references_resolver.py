from contextlib import suppress

from docutils import nodes
from sphinx.transforms.post_transforms import ReferencesResolver


class CustomReferencesResolver(ReferencesResolver):
    def resolve_anyref(self, refdoc, node, contnode):
        stddomain = self.env.get_domain('std')
        target = node['reftarget']

        if "py:class" in node:
            with suppress(KeyError):
                py_domain = self.env.domains['py']
                py_ref = py_domain.resolve_any_xref(
                    self.env, refdoc, self.app.builder, target, node, contnode)
                if py_ref:
                    return self.create_node(py_ref[0])

        term_ref = stddomain.resolve_xref(self.env, refdoc, self.app.builder,
                                          'term', target, node, contnode)
        if term_ref:
            if not isinstance(term_ref[0], nodes.inline):
                inline_node = nodes.inline(rawsource=term_ref[0].rawsource,
                                           classes=term_ref[0].get('classes'))
                if term_ref[0]:
                    inline_node.append(term_ref[0][0])
                term_ref[0] = inline_node
            return self.create_node(("std:term", term_ref))

        std_ref = stddomain.resolve_any_xref(
            self.env, refdoc, self.app.builder, target, node, contnode)
        if std_ref:
            return self.create_node(std_ref[0])

        for domain in self.env.domains.values():
            try:
                ref = domain.resolve_any_xref(
                    self.env, refdoc, self.app.builder, target, node, contnode)
                if ref:
                    return self.create_node(ref[0])
            except NotImplementedError:
                for role in domain.roles:
                    res = domain.resolve_xref(self.env, refdoc,
                                              self.app.builder, role, target,
                                              node, contnode)
                    if res and isinstance(res[0], nodes.Element):
                        result = ('%s:%s' % (domain.name, role), res)
                        return self.create_node(result)

        contnode['classes'] = []
        return contnode

    def create_node(self, result):
        res_role, newnode = result
        res_domain = res_role.split(':')[0]
        if (len(newnode) > 0 and isinstance(newnode[0], nodes.Element)
                and newnode[0].get('classes')):
            newnode[0]['classes'].append(res_domain)
            newnode[0]['classes'].append(res_role.replace(':', '-'))
        return newnode


def setup(app):
    if (hasattr(app.registry, "get_post_transforms")
            and callable(app.registry.get_post_transforms)):
        post_transforms = app.registry.get_post_transforms()
    else:
        post_transforms = app.post_transforms

    for i, transform_class in enumerate(post_transforms):
        if transform_class == ReferencesResolver:
            post_transforms[i] = CustomReferencesResolver
            break
    else:
        raise RuntimeError("ReferencesResolver not found")
