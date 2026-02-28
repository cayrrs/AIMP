import AIMP

# direct path install
AIMP.installdependencies("C:\Users\example\Documents\exampleaimp.py")

# or via filepicker!
file_path = AIMP.fileselector()
AIMP.installdependencies(file_path)
