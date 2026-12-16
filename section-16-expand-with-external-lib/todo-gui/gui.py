import FreeSimpleGUI as Gui
import backend

label = Gui.Text("Type in a todo")
input_box = Gui.InputText(tooltip="Enter todo", key="todo")
add_button = Gui.Button("Add")

window = Gui.Window("My Todo App",
                    layout=[[label], [input_box, add_button]],
                    font=('Helvetica', 20))

backend.init_todos()

while True:
    event, values = window.read() # returns a turple(event, values)
    match event:
        case "Add":
            backend.add_todo(values['todo'])
        case Gui.WIN_CLOSED:
            backend.persist_todos()
            break

window.close()