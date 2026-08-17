---
style: plain
---

## <module> {doc}

    sphinx.ext.todo
    ~~~~~~~~~~~~~~~

    Allow todos to be inserted into your documentation.  Inclusion of todos can
    be switched of by a configuration variable.  The todolist directive collects
    all todos of your project and lists them along with a backlink to the
    original location.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## Todo {doc}

    A todo entry, displayed (if configured) in the form of an admonition.
    

## Todo.run#if:isinstance(todo, nodes.system_message)/else/raise:RuntimeError {trail}
never reached here

## process_todos#assign:env {lead}
collect all todos in the environment
this is not done in the directive itself because it some transformations
must have already been run, e.g. substitutions

## TodoList {doc}

    A list of all todo entries.
    

## TodoList.run#return {lead}
Simply insert an empty todolist node which will be replaced later
when process_todo_nodes is called

## TodoListProcessor.process#for:node in doctree.traverse(todolist)/for:todo in todos/assign:new_todo {lead}
Create a copy of the todo node

## TodoListProcessor.process#for:node in doctree.traverse(todolist)/for:todo in todos/assign:document {lead}
(Recursively) resolve references in the todo content

Note: To resolve references, it is needed to wrap it with document node

## TodoListProcessor.create_todo_reference#assign:linktext {lead}
Create a reference

## TodoListProcessor.create_todo_reference#try/except:NoUri/pass {lead}
ignore if no URI can be determined, e.g. for LaTeX output

## process_todo_nodes {doc}
Replace all todolist nodes with a list of the collected todos.
    Augment each todo with a backlink to the original location.
    

## process_todo_nodes#for:node in doctree.traverse(todolist)/for:todo_info in todos/assign:innernode {lead}
Create a reference

## process_todo_nodes#for:node in doctree.traverse(todolist)/for:todo_info in todos/try/except:NoUri/pass {lead}
ignore if no URI can be determined, e.g. for LaTeX output

## process_todo_nodes#for:node in doctree.traverse(todolist)/for:todo_info in todos/call:app.env.resolve_references {lead}
(Recursively) resolve references in the todo content

## process_todo_nodes#for:node in doctree.traverse(todolist)/for:todo_info in todos/call:content.append~1 {lead}
Insert into the todolist
