import os
import random
import shutil

# --- Configuration ---
# Define the source directories for your images and labels
SOURCE_IMAGES_DIR = r"C:\Users\shane\Downloads\random-img-negative-examples.v1i.yolov8\train\images"
SOURCE_LABELS_DIR = r"C:\Users\shane\Downloads\random-img-negative-examples.v1i.yolov8\train\labels"

# Define the destination directory where the new subset will be created
DESTINATION_DIR = r"C:\Users\shane\Downloads\random-img-negative-examples.v1i.yolov8\results4"

# Number of image/label pairs to move
NUM_FILES_TO_MOVE = 20
# --- End of Configuration ---


def get_image_extension(image_name, image_dir):
    """Finds the correct file extension for an image (e.g., .jpg, .png)."""
    for ext in ['.jpg', '.jpeg', '.png']:
        if os.path.exists(os.path.join(image_dir, image_name + ext)):
            return ext
    return None


def create_subset():
    """
    Finds matching image-label pairs, randomly selects a specified number,
    and moves them to a new directory.
    """
    # --- 1. Validate source directories ---
    if not os.path.isdir(SOURCE_IMAGES_DIR):
        print(f"Error: Source images directory not found at '{SOURCE_IMAGES_DIR}'")
        return
    if not os.path.isdir(SOURCE_LABELS_DIR):
        print(f"Error: Source labels directory not found at '{SOURCE_LABELS_DIR}'")
        return

    print(f"Scanning source directories:\n- Images: {SOURCE_IMAGES_DIR}\n- Labels: {SOURCE_LABELS_DIR}")

    # --- 2. Find all matching image-label pairs ---
    matching_files = []
    for filename in os.listdir(SOURCE_IMAGES_DIR):
        basename, ext = os.path.splitext(filename)
        if ext.lower() in ['.jpg', '.jpeg', '.png']:
            # Check if a corresponding .txt label file exists
            if os.path.exists(os.path.join(SOURCE_LABELS_DIR, basename + '.txt')):
                matching_files.append(basename)

    print(f"\nFound {len(matching_files)} total matching image/label pairs.")

    # --- 3. Check if there are enough files and select a random subset ---
    if len(matching_files) < NUM_FILES_TO_MOVE:
        print(f"\nWarning: Found only {len(matching_files)} pairs, which is less than the requested {NUM_FILES_TO_MOVE}.")
        print("Moving all available matching files instead.")
        files_to_move = matching_files
    else:
        random.shuffle(matching_files)
        files_to_move = matching_files[:NUM_FILES_TO_MOVE]
        print(f"\nRandomly selected {len(files_to_move)} pairs to move.")

    # --- 4. Create destination directories ---
    dest_img_dir = os.path.join(DESTINATION_DIR, "images")
    dest_lbl_dir = os.path.join(DESTINATION_DIR, "labels")
    os.makedirs(dest_img_dir, exist_ok=True)
    os.makedirs(dest_lbl_dir, exist_ok=True)
    print(f"Destination directories are ready at '{DESTINATION_DIR}'")

    # --- 5. Move the selected files ---
    moved_count = 0
    for basename in files_to_move:
        img_ext = get_image_extension(basename, SOURCE_IMAGES_DIR)
        if not img_ext:
            print(f"Warning: Could not find image file for '{basename}'. Skipping.")
            continue

        # Define source and destination paths
        src_img = os.path.join(SOURCE_IMAGES_DIR, basename + img_ext)
        dst_img = os.path.join(dest_img_dir, basename + img_ext)
        src_lbl = os.path.join(SOURCE_LABELS_DIR, basename + ".txt")
        dst_lbl = os.path.join(dest_lbl_dir, basename + ".txt")

        # Move the files
        try:
            shutil.move(src_img, dst_img)
            shutil.move(src_lbl, dst_lbl)
            moved_count += 1
        except Exception as e:
            print(f"Error moving file '{basename}': {e}")

    print(f"\nSuccessfully moved {moved_count} image/label pairs to '{DESTINATION_DIR}'.")


if __name__ == "__main__":
    create_subset()
