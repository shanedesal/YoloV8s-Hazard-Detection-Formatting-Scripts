import os

# Paths provided by the user
photos_path = r"C:\Users\shane\Desktop\potholes-dataset-for-annotation"
annotations_path = r"C:\Users\shane\Downloads\archive-potholes-main\annotations"

# Get the base names of the photo files (without extension)
try:
    photo_files = os.listdir(photos_path)
    photo_basenames = {os.path.splitext(f)[0] for f in photo_files}
    print(f"Found {len(photo_basenames)} photos.")
except FileNotFoundError:
    print(f"Error: The photos path was not found: {photos_path}")
    exit()


# Get the annotation files
try:
    annotation_files = os.listdir(annotations_path)
    print(f"Found {len(annotation_files)} annotations to check.")
except FileNotFoundError:
    print(f"Error: The annotations path was not found: {annotations_path}")
    exit()


# Loop through annotation files and delete if no matching photo
deleted_count = 0
for ann_file in annotation_files:
    ann_basename, ann_ext = os.path.splitext(ann_file)
    if ann_basename not in photo_basenames:
        file_to_delete = os.path.join(annotations_path, ann_file)
        try:
            os.remove(file_to_delete)
            print(f"Deleted: {file_to_delete}")
            deleted_count += 1
        except OSError as e:
            print(f"Error deleting file {file_to_delete}: {e}")

print(f"\nDone. Deleted {deleted_count} annotation files.")
