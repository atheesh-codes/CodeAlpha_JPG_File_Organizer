
import os
import shutil

# Folder containing the JPG images
source_folder = "Images"

# Folder where JPG images will be moved
destination_folder = "JPG_Images"

# Check whether the Images folder exists
if not os.path.exists(source_folder):
    print("Images folder not found!")
else:

    # Create destination folder if it does not exist
    if not os.path.exists(destination_folder):
        os.makedirs(destination_folder)

    moved_count = 0

    # Find all JPG files
    for filename in os.listdir(source_folder):

        if filename.lower().endswith(".jpg"):

            source_path = os.path.join(source_folder, filename)
            destination_path = os.path.join(destination_folder, filename)

            # Move the JPG file
            if os.path.isfile(source_path):
                shutil.move(source_path, destination_path)

                print("Moved:", filename)
                moved_count += 1

    print("\nJPG File Organizer completed!")
    print("Total JPG files moved:", moved_count)
