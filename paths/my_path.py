# This is how it works
# Using os.getcwd()

import os

# Get the current working directory

print("Current working directory:", os.getcwd())

# Ensure to check the output

# ABSOLUTE vs. RELATIVE PATHS

# Absolute path example
absolute_path = r"C\Users\ncc78\Desktop\my_path.py"

# Relative path example
relative_path = "my_path.py"

print("Absolute Path:", absolute_path)
print("Relative Path:", relative_path)

# 3. JOING PATHS (THE RIGHT WAY)

import os
folder = "C:/User/ncc78/Desktop"
filename = "my_path.py"

path = os.path.join(folder, filename)
print("Full path:", path)

#This way, Python handles slashes (/ vs \) automatically.


# 4. CHECKING IF A FILE OR FOLDER EXISTS

import os

path = "my_path.py"

if os.path.exists(path):
    print("Yes, the file exists!")
else:
    print("File not found.")

# 5. USING PATHLIB (MODERN WAY)

from pathlib import Path

# Current working directory
print("Current directory:", Path.cwd())

# Create a Path object
file = Path("myfile.txt")

# Check if it exists
print("File exists:", file.exists())

# Combine paths
folder = Path(r"C:\Users\ncc78\Desktop")
folder = Path("C:/Users/ncc78/Desktop")
full_path = folder / "myfile.txt"
print("Full path:", full_path)

# 6. NAVIGATIONG FOLDERS WITH PATHLIB

from pathlib import Path
# Get parent folder of current file
print("Parent folder:", Path.cwd().parent)

# List all files in a directory
for file in Path.cwd().iterdir():
    print(file)

