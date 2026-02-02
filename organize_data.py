import shutil
import os

# Define paths for extracted dataset and destination folders
extracted_folder = r"C:\Users\ISHA\OneDrive\Documents\violence\Capstone-Project\Real Life Violence Dataset"  # Use absolute path
destination_folders = {
    "train": "Capstone-Project/train",
    "valid": "Capstone-Project/valid",
    "test": "Capstone-Project/test",
}

# Make sure the destination folders exist
for folder in destination_folders.values():
    if not os.path.exists(folder):
        os.makedirs(folder)

# Check the subfolders inside the dataset (Violence, NonViolence)
categories = os.listdir(extracted_folder)  # Get all subfolders inside the dataset folder

# Loop through each category folder to move files to train, valid, and test
for category in categories:
    category_folder = os.path.join(extracted_folder, category)
    
    if os.path.isdir(category_folder):  # Check if it's a directory
        print(f"Processing category: {category_folder}")
        
        # Get the list of files in the category folder
        files = os.listdir(category_folder)
        
        # Check if files exist in the category folder
        if len(files) == 0:
            print(f"No files found in {category_folder}.")
            continue
        
        print(f"Found {len(files)} files in {category_folder}.")
        
        # Split the files into train, valid, and test (e.g., 70% train, 15% valid, 15% test)
        num_files = len(files)
        train_files = files[:int(0.7 * num_files)]
        valid_files = files[int(0.7 * num_files):int(0.85 * num_files)]
        test_files = files[int(0.85 * num_files):]

        # Ensure the category folder exists in the destination directories
        for dest_folder in destination_folders.values():
            category_dest_folder = os.path.join(dest_folder, category)
            if not os.path.exists(category_dest_folder):
                os.makedirs(category_dest_folder)
        
        # Move the files to the respective folders
        for f in train_files:
            src_path = os.path.join(category_folder, f)
            dest_path = os.path.join(destination_folders['train'], category, f)
            try:
                shutil.move(src_path, dest_path)
                print(f"Moved {f} to {dest_path}")
            except Exception as e:
                print(f"Error moving {src_path} to {dest_path}: {e}")
                
        for f in valid_files:
            src_path = os.path.join(category_folder, f)
            dest_path = os.path.join(destination_folders['valid'], category, f)
            try:
                shutil.move(src_path, dest_path)
                print(f"Moved {f} to {dest_path}")
            except Exception as e:
                print(f"Error moving {src_path} to {dest_path}: {e}")
                
        for f in test_files:
            src_path = os.path.join(category_folder, f)
            dest_path = os.path.join(destination_folders['test'], category, f)
            try:
                shutil.move(src_path, dest_path)
                print(f"Moved {f} to {dest_path}")
            except Exception as e:
                print(f"Error moving {src_path} to {dest_path}: {e}")
    else:
        print(f"Skipping non-directory item: {category_folder}")

print("File moving process complete.")
