import os
import shutil

def copy_files_recursive(source, destination):
    if not os.path.exists(destination):
        os.mkdir(destination)

    if os.path.exists(source):
        for content in os.listdir(source):
            from_path = os.path.join(source, content)
            dest_path = os.path.join(destination, content)
            if os.path.isfile(from_path):
                shutil.copy(from_path, destination)
            else:
                copy_files_recursive(from_path, dest_path)

                
                

