import FreeSimpleGUI as Gui
import backend

backend.init_todos()

label = Gui.Text("Type in a todo")
input_box = Gui.InputText(tooltip="Enter todo", key="todo")
add_button = Gui.Button("Add")
list_box = Gui.Listbox(values=backend.todos, key="todos",
                       enable_events=True, size=(45, 10))
update_button = Gui.Button("Update")
complete_button = Gui.Button("Complete")
exit_button = Gui.Button("Exit")

window = Gui.Window("My Todo App",
                    layout=[[label],
                            [input_box, add_button],
                            [list_box, update_button, complete_button],
                            [exit_button]],
                    font=('Helvetica', 20))

while True:
    event, values = window.read() # returns a turple(event, values)
    print(event, values)
    match event:
        case "Add":
            backend.add_todo(values['todo'])
            window['todos'].update(values=backend.todos)
            window['todo'].update(value='')
        case "Update":
            selected_todo = values['todos'][0]
            updated_todo = values['todo']
            backend.update_todo(selected_todo, updated_todo)
            window['todos'].update(values=backend.todos)
        case "Complete":
            selected_todo = values['todos'][0]
            backend.delete_todo(selected_todo)
            window['todos'].update(values=backend.todos)
            window['todo'].update(value='')
        case "todos":
            selected_todo = values['todos'][0]
            window['todo'].update(value=selected_todo)
        case Gui.WIN_CLOSED | "Exit":
            backend.persist_todos()
            break

window.close()