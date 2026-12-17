import FreeSimpleGUI as gui
import backend

label1 = gui.Text('Select files to compress')
input1 = gui.Input()
button1 = gui.FilesBrowse('Choose', key='files')

label2 = gui.Text('Select destination folder')
input2 = gui.Input()
button2 = gui.FolderBrowse('Choose', key='folder')

compress_button = gui.Button('Compress')
oupt_label = gui.Text(key='output', text_color='yellow')

window = gui.Window('File Compressor',
                    layout=[[label1, input1, button1],
                            [label2, input2, button2],
                            [compress_button, oupt_label]])

while True:
    event, values = window.read()
    files = values['files'].split(';')
    folder = values['folder']
    backend.make_archive(files, folder)
    window['output'].update(value="Compressed completed!")

window.close()