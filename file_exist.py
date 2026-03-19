import os
if os.path.exists("newfile.txt"):
    os.remove("newfile.txt")
else:
    print("The file does not exist")
    os.ramdir