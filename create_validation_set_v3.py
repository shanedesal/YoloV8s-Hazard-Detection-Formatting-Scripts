import os
import random
import shutil
from collections import defaultdict

# --- Configuration ---
# Base path for the YOLO training data
BASE_PATH = r"C:\Users\shane\yolo-training-haztrack"

# Number of images to move for each class.
# Use 'negative' as the key for images with empty label files.
NUM_FILES_PER_CLASS = {
    0: 242,          # Class 0: garbage
    1: 53,          # Class 1: wires
    2: 132,          # Class 2: potholes
    'negative': 50   # Number of negative samples (empty labels) to move
}

# The class IDs and categories you are targeting
CLASSES = [0, 1, 2, 'negative']
# --- End of Configuration ---


def get_image_extension(image_name, image_dir):
    """Finds the correct file extension for an image (e.g., .jpg, .png)."""
    for ext in ['.jpg', '.jpeg', '.png']:
        if os.path.exists(os.path.join(image_dir, image_name + ext)):
            return ext
    return None


def create_validation_set_v3():
    """
    Creates a validation set by moving a specific number of files for each
    class, including negative samples (images with empty labels).
    """
    # Define directory paths
    train_img_dir = os.path.join(BASE_PATH, "images", "train")
    train_lbl_dir = os.path.join(BASE_PATH, "labels", "train")
    val_img_dir = os.path.join(BASE_PATH, "images", "val")
    val_lbl_dir = os.path.join(BASE_PATH, "labels", "val")

    # --- 1. Ensure validation directories exist ---
    for path in [val_img_dir, val_lbl_dir]:
        os.makedirs(path, exist_ok=True)
    print(f"Validation directories are ready at:\n- {val_img_dir}\n- {val_lbl_dir}")

    # --- 2. Catalog all training labels by class (and negatives) ---
    if not os.path.isdir(train_lbl_dir):
        print(f"\nError: Training labels directory not found at '{train_lbl_dir}'")
        return

    files_by_class = defaultdict(list)
    print("\nAnalyzing label files to find classes and negative samples...")
    for label_file in os.listdir(train_lbl_dir):
        if not label_file.endswith('.txt'):
            continue
        
        file_path = os.path.join(train_lbl_dir, label_file)
        basename = os.path.splitext(label_file)[0]
        
        try:
            # Read the file and strip whitespace to check if it's effectively empty
            with open(file_path, 'r') as f:
                content = f.read().strip()

            # If content is empty, it's a negative sample
            if not content:
                if 'negative' in CLASSES:
                    files_by_class['negative'].append(basename)
                continue

            # If not empty, process for regular classes from the content we already read
            lines = content.splitlines()
            found_classes = {int(line.split()[0]) for line in lines if line.strip()}
            
            for cid in found_classes:
                if cid in CLASSES:
                    files_by_class[cid].append(basename)
        except Exception as e:
            print(f"Warning: Could not parse {label_file}. Skipping. Error: {e}")

    for cid in sorted(files_by_class.keys(), key=lambda x: str(x)):
        print(f"Found {len(files_by_class[cid])} files for class '{cid}'.")

    # --- 3. Select a set of files for each class ---
    selected_files = set()
    print("\nSelecting files for validation set...")
    for class_id in CLASSES:
        num_to_select = NUM_FILES_PER_CLASS.get(class_id, 0)
        if num_to_select == 0:
            continue

        # Get candidate files that have not already been selected
        candidates = [f for f in files_by_class[class_id] if f not in selected_files]
        random.shuffle(candidates)

        # Check if there are enough files
        if len(candidates) < num_to_select:
            print(f"Warning: Not enough unique files for class '{class_id}'. "
                  f"Found {len(candidates)}, but need {num_to_select}. Selecting all available.")
            num_to_select = len(candidates)
        
        new_selections = candidates[:num_to_select]
        selected_files.update(new_selections)
        print(f"Selected {len(new_selections)} new files for class '{class_id}'.")

    print(f"\nTotal unique files selected to move: {len(selected_files)}")

    # --- 4. Move the selected files ---
    moved_count = 0
    files_to_move = list(selected_files)
    for basename in files_to_move:
        img_ext = get_image_extension(basename, train_img_dir)
        if not img_ext:
            print(f"Warning: Could not find image file for '{basename}'. Skipping.")
            continue

        # Define source and destination paths
        src_img = os.path.join(train_img_dir, basename + img_ext)
        dst_img = os.path.join(val_img_dir, basename + img_ext)
        src_lbl = os.path.join(train_lbl_dir, basename + ".txt")
        dst_lbl = os.path.join(val_lbl_dir, basename + ".txt")

        # Move the files
        try:
            if os.path.exists(src_img) and os.path.exists(src_lbl):
                shutil.move(src_img, dst_img)
                shutil.move(src_lbl, dst_lbl)
                moved_count += 1
            else:
                if not os.path.exists(src_img):
                    print(f"Warning: Source image not found: {src_img}")
                if not os.path.exists(src_lbl):
                    print(f"Warning: Source label not found: {src_lbl}")
        except Exception as e:
            print(f"Error moving file {basename}: {e}")

    print(f"\nSuccessfully moved {moved_count} image/label pairs to the validation directories.")


if __name__ == "__main__":
    create_validation_set_v3()
