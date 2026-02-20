import os
import shutil

def copy_files_recursive(source_dir_path, dest_dir_path):
    # 1. Create the destination directory if it doesn't exist
    if not os.path.exists(dest_dir_path):
        os.makedirs(dest_dir_path)

    # 2. Get all items in the source_dir_path using os.listdir()
    items = os.listdir(source_dir_path)

    # 3. Loop through those items:
    for item in items:
        # - Create full paths for source and destination using os.path.join()
        source_item = os.path.join(source_dir_path, item)
        dest_item = os.path.join(dest_dir_path, item)

        # - If the item is a file (os.path.isfile()):
        if os.path.isfile(source_item):
            # shutil.copy() it
            shutil.copy(source_item, dest_item)
        # - Else (it's a directory):
        elif os.path.isdir(source_item):
            # Recursive call to copy the subdirectory
            copy_files_recursive(source_item, dest_item)

# Example Usage:
# copy_files_recursive('source_folder', 'destination_folder')
