# AIMP

a tool to install all dependencies from a python script automatically

# usage 

> **Warning!**
> The built exe will get flagged as a virus. Its because I used nuitka to compile the python script to an exe. (if you think its a virus, check the source code!)

run the exe (or .py) and select the .py file you want to install dependencies from.

you can also import this as a library

Example:

```python
import AIMP

# direct path install
AIMP.installdependencies("C:\Users\example\Documents\exampleaimp.py")

# or via filepicker!
file_path = AIMP.fileselector()
AIMP.installdependencies(file_path)
```

# building
you need nuitka installed for this: pip install nuitka

to build the .py to an exe, run: nuitka --onefile --enable-plugin=tk-inter AIMP.py in the directory the script is in.


