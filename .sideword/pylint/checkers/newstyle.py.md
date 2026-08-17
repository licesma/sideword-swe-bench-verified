---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## <module> {doc}
Check for new / old style related problems.

## NewStyleConflictChecker {doc}
Checks for usage of new style capabilities on old style classes and
    other new/old styles conflicts problems.

    * use of property, __slots__, super
    * "super" usage
    

## NewStyleConflictChecker.name {lead}
configuration section name

## NewStyleConflictChecker.msgs {lead}
messages

## NewStyleConflictChecker.options {lead}
configuration options

## NewStyleConflictChecker.visit_functiondef {doc}
Check use of super.

## NewStyleConflictChecker.visit_functiondef#if:not node.is_method() {lead}
ignore actual functions or method within a new style class

## NewStyleConflictChecker.visit_functiondef#for:stmt in node.nodes_of_class(nodes.Call)/if:node_frame_class(stmt) != node_frame_class(node)/continue {lead}
Don't look down in other scopes.

## NewStyleConflictChecker.visit_functiondef#for:stmt in node.nodes_of_class(nodes.Call)/if:not ( isinstance(call, nodes.Call) and isinstance(call.func, nodes.Name) and call.func.name == "super" ) {lead}
skip the test if using super

## NewStyleConflictChecker.visit_functiondef#for:stmt in node.nodes_of_class(nodes.Call)/if:klass.newstyle or not has_known_bases(klass) {lead}
super should not be used on an old style class

## NewStyleConflictChecker.visit_functiondef#for:stmt in node.nodes_of_class(nodes.Call)/if:klass.newstyle or not has_known_bases(klass)/if:not call.args {lead}
super first arg should not be the class

## NewStyleConflictChecker.visit_functiondef#for:stmt in node.nodes_of_class(nodes.Call)/if:klass.newstyle or not has_known_bases(klass)/assign:arg0 {lead}
calling super(type(self), self) can lead to recursion loop
in derived classes

## NewStyleConflictChecker.visit_functiondef#for:stmt in node.nodes_of_class(nodes.Call)/if:klass.newstyle or not has_known_bases(klass)/if:len(call.args) >= 2 and isinstance(call.args[1], nodes.Name) and call.args[1].name == "self" and isinstance(arg0, nodes.Attribute) and arg0.attrname == "__class__" {lead}
calling super(self.__class__, self) can lead to recursion loop
in derived classes

## NewStyleConflictChecker.visit_functiondef#for:stmt in node.nodes_of_class(nodes.Call)/if:klass.newstyle or not has_known_bases(klass)/if:klass is not supcls/if:supcls {lead}
if supcls is not Uninferable, then supcls was inferred
and use its name. Otherwise, try to look
for call.args[0].name
