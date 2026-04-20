import os 
import shutil

FOLDER_PATH = os.getcwd()
# file type mapping
FILE_TYPES = {  
    'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp'],
    'Documents': ['.pdf', '.docx', '.txt', '.xlsx'],
    'Audio': ['.mp3', '.wav', '.aac'],
    'Videos': ['.mp4', '.avi', '.mkv'],
    'Archives': ['.zip', '.rar', '.tar', '.gz'],
}

for folder in FILE_TYPES:
    if not os.path.exists(folder):
        os.mkdir(folder)
 
for file in os.listdir(FOLDER_PATH):  # this will list all the files and folders in the current directory
    if os.path.isdir(file):             # this will check if the item is a directory, if it is, it will skip to the next item in the loop
        continue
 
    ext = os.path.splitext(file)[1].lower()  # this will get the file extension and convert it to lowercase for case-insensitive comparison in this [1] will give the extension of the file, and [0] would give the name of the file without the extension

    for folder, extensions in FILE_TYPES.items():
        if ext in extensions:
            shutil.move(file, os.path.join(folder, file))
            break


        #print once after the loop completed 
print("Files have been organized into respective folders.")        