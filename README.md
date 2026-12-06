# Python Mega Course on Udemy
__By Ardit Sulce__  


### Python Virtual Environment
Python virtual environment helps isolate your project's dependencies
__To create a virtual environment__  
```bash
cd my-app
python3 -m venv .venv
```
This creates a virtual environment in a folder named .venv in the current directory.  
The result is a self-contained folder containing its own Python interpreter and pip, so packages you install there won't affect your system Python or other projects.  

__To activate the virtual environment__  
```bash
source .venv/bin/activate
pip install boto3
```
This activates the virtual environment in your current shell session.

__For windows__  
```bat
> python -m venv .venv
> .venv\Scripts\activate
> pip install boto3
```

__To deactivate the virtual environment__   
While you are inside the shell of the virtual environment, you can deactivate it
```bash
> deactivate
```

__Freeze your dependencies__  
Freeze your dependencies so others can reproduce the environment:  
```bash
# activate the virtual environment
$ source .venv/bin/activate
$ pip freeze > requirements.txt
```

### Working with uv
`uv` is an extremely fast Python package and project manager
__Install uv__  
To install uv on MacOS
```
$ brew install uv
$ uv --version
```

__Create a project using uv__  
```
$ mkdir my-app
$ cd my-app
$ uv init
```
Alternatively, you can supply the intending app directory as argument
```
$ uv init my-app
```

__Run the project using uv__  
You can use `uv` to run your project
```
$ cd my-app
$ touch main.py
$ uv run main.py
```
When you run your project for the first time, `uv` will create a virtual environment.

### Python Third Party Packages
__The Python Package Index (PyPI)__  
For third party python packages, to to the Python Package Index
[pypi.org](https://pypi.org/).  


__Installing packages__   
To install a third party package using the terminal use pip.  
First make sure your project's  virtual environment is setup and activate before you install the package: 
```
(.venv) > pip install FreeSimpleGUI
```
If you have pip3 instead,
```
(.venv) > pip3 install FreeSimpleGUI
```  

Alternatively, you can use your PyCharm IDE to install the package.  
1. Click on the _Python Packages_ icon on the right bar
2. Search for the Package
3. Click _Install_ to install the package
