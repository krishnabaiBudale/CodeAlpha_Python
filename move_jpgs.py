import os
import shutil

# 1. Define the source and destination folders
source_folder = "my_photos"
destination_folder = "jpg_only_folder"

# 2. Create the destination folder if it doesn't exist
if not os.path.exists(destination_folder):
    os.makedirs(destination_folder)
    print(f"Created new folder: {destination_folder}")

# 3. Loop through all files in the source folder
# (We check if the source folder exists to prevent errors)
if os.path.exists(source_folder):
    for filename in os.listdir(source_folder):
        
        # 4. Check if the file ends with .jpg or .jpeg (case-insensitive)
        if filename.lower().endswith((".jpg", ".jpeg")):
            
            # 5. Create the full file paths
            source_path = os.path.join(source_folder, filename)
            destination_path = os.path.join(destination_folder, filename)
            
            # 6. Move the file
            shutil.move(source_path, destination_path)
            print(f"Moved: {filename}")
else:
    print(f"Error: The folder '{source_folder}' does not exist.")