## Todo GUI

### Dependency
Tk is the GUI toolkit that `tkinter` and `FreeSimpleGUI` depend on. 
Homebrew sells it as a separate package. 
Without it, the `import _tkinter` line inside FreeSimpleGUI fails with that "Unsupported platform" error.
Install `tk`
```
$ brew install python-tk@3.15
```