---
style: plain
---

## TodoDirective.has_content {lead}
this enables content in the directive

## process_todo_nodes#assign:env {lead}
Replace all todolist nodes with a list of the collected todos.
Augment each todo with a backlink to the original location.

## process_todo_nodes#for:node in doctree.traverse(todolist)/for:todo_info in env.todo_all_todos/assign:newnode {lead}
Create a reference

## process_todo_nodes#for:node in doctree.traverse(todolist)/for:todo_info in env.todo_all_todos/call:content.append~1 {lead}
Insert into the todolist
