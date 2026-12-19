import time
import FreeSimpleGUI as Gui
import backend

Gui.theme("Dark")
backend.init_todos()

clock = Gui.Text('', key='clock')
# todos = backend.todos
label = Gui.Text("Type in a todo")
input_box = Gui.InputText(tooltip="Enter todo", key="todo")
add_button = Gui.Button("Add")
# add_button = Gui.Button(size=1, image_source="add.png", mouseover_colors="LightBlue2",
#                         tooltip="Add Todo", key="Add")
list_box = Gui.Listbox(values=backend.todos, key="todos",
                       enable_events=True, size=(45, 10))
update_button = Gui.Button("Update")
complete_button = Gui.Button("Complete")
exit_button = Gui.Button("Exit")

window = Gui.Window("My Todo App",
                    layout=[[clock],
                            [label],
                            [input_box, add_button],
                            [list_box, update_button, complete_button],
                            [exit_button]],
                    font=('Helvetica', 20))

while True:
    event, values = window.read(timeout=1000) # returns a turple(event, values)
    window['clock'].update(value=time.strftime("%b %d, %Y %H:%M:%S"))
    print(event, values)
    match event:
        case "Add":
            backend.add_todo(values['todo'])
            window['todos'].update(values=backend.todos)
            window['todo'].update(value='')
        case "Update":
            try:
                selected_todo = values['todos'][0]
                updated_todo = values['todo']
                backend.update_todo(selected_todo, updated_todo)
                window['todos'].update(values=backend.todos)
                window['todo'].update(value='')
            except IndexError:
                Gui.popup("Please select an item first", font=('Helvetica', 20))
        case "Complete":
            try:
                selected_todo = values['todos'][0]
                backend.delete_todo(selected_todo)
                window['todos'].update(values=backend.todos)
                window['todo'].update(value='')
            except IndexError:
                Gui.popup("Please select an item first", font=('Helvetica', 20))
        case "todos":
            selected_todo = values['todos'][0]
            window['todo'].update(value=selected_todo)
        case Gui.WIN_CLOSED | "Exit":
            backend.persist_todos()
            break

window.close()