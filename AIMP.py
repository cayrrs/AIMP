import ast
import sys
import subprocess
import importlib.util
import tkinter as tk
from tkinter import filedialog
import os



stdlib = sys.stdlib_module_names

modules = set()

name_map = {   # dumbass packages that use different import names than package names (this isn't a full list so if there are anymore they will fail)
    "cv2":          "opencv-python",
    "PIL":          "Pillow",
    "sklearn":      "scikit-learn",
    "skimage":      "scikit-image",
    "yaml":         "pyyaml",
    "bs4":          "beautifulsoup4",
    "dateutil":     "python-dateutil",
    "dotenv":       "python-dotenv",
    "multipart":    "python-multipart",
    "serial":       "pyserial",
    "usb":          "pyusb",
    "OpenSSL":      "pyOpenSSL",
    "torch":        "torch",  
    "google":       "google-auth",
    "ffmpeg":       "python-ffmpeg",
    "pkg_resources":"setuptools",
    "debug_toolbar":"django-debug-toolbar",
}

root = tk.Tk()
root.withdraw()  # i dont even know what this one does but wtv

def fileselector():
    print("opening file selector")
    file_path = filedialog.askopenfilename(filetypes=[("Python files", "*.py")])
    if file_path == "":
        print("no file given, exiting")
        sys.exit() # fuckass nuitka wouldn't exit without sys
    return file_path

    

def installdependencies(file_path):
    file = os.path.basename(file_path) # throw away everything but the file name 
    with open(file_path, "r", encoding="utf-8") as f:
        source = f.read()

    tree = ast.parse(source)


    for node in ast.walk(tree):
        if isinstance(node, ast.Import): # import placeholder
            for alias in node.names:
                if alias.name not in stdlib:
                    modules.add(alias.name)
        elif isinstance(node, ast.ImportFrom): # from placeholder import placeholder
            if node.module not in stdlib:
                modules.add(node.module)

    for module in modules:
        if importlib.util.find_spec(module) is not None: # if its already installed, dont reinstall it
            print(f"{module} is already installed, skipping")
            continue
        module_name = name_map.get(module, module)
        moduleinstall = subprocess.run(["pip", "install", module_name], capture_output=True) # i hate subprocess i hate subprocess
        if moduleinstall.returncode == 0:
            print(f"installed {module_name}")
        else:
            print(f"failed to install {module_name}")

    print(f"finished installing dependencies for {file}")

       
    
        
if __name__ == "__main__":
    file_path = fileselector()
    installdependencies(file_path)
    