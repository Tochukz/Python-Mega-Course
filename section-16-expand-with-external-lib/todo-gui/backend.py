todos = []

def init_todos():
    global todos
    file = open("todos.txt", "r")
    todos = file.readlines()
    file.close()

def add_todo(todo):
    todos.append(todo + "\n")

def get_todos():
    return todos

def update_todo(old_todo, new_todo):
    if "\n" not in new_todo:
        new_todo = new_todo + "\n"

    if old_todo in todos:
        index = todos.index(old_todo)
        todos[index] = new_todo

def delete_todo(todo):
    if todo in todos:
        todos.remove(todo)

def persist_todos():
    with(open("todos.txt", "w")) as file:
        file.writelines(todos)