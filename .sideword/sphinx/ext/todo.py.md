---
style: plain
---

## <module> {doc}
Allow todos to be inserted into your documentation.

Inclusion of todos can be switched of by a configuration variable.
The todolist directive collects all todos of your project and lists them along
with a backlink to the original location.


## Todo {doc}

    A todo entry, displayed (if configured) in the form of an admonition.
    

## Todo.run#if:isinstance(todo, nodes.system_message)/else/raise:RuntimeError {trail}
never reached here

## TodoList {doc}

    A list of all todo entries.
    

## TodoList.run#return {lead}
Simply insert an empty todolist node which will be replaced later
when process_todo_nodes is called

## TodoListProcessor.process#for:node in list(doctree.findall(todolist))/for:todo in todos/assign:new_todo {lead}
Create a copy of the todo node

## TodoListProcessor.create_todo_reference#assign:linktext {lead}
Create a reference

## TodoListProcessor.create_todo_reference#try/except:NoUri/pass {lead}
ignore if no URI can be determined, e.g. for LaTeX output

## TodoListProcessor.resolve_reference {doc}
Resolve references in the todo content.

## TodoListProcessor.resolve_reference#assign:self.document {lead}
Note: To resolve references, it is needed to wrap it with document node
