import FreeSimpleGUI as Gui

label = Gui.Text("Type in a todo")
input_box = Gui.InputText(tooltip="Enter todo")
add_button = Gui.Button("Add")

window = Gui.Window("My Todo App", layout=[[label], [input_box, add_button]])
window.read()
window.close()