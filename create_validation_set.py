import os
import random
import shutil
from collections import defaultdict

# --- Configuration ---
# Base path for the YOLO training data
BASE_PATH = r"C:\Users\shane\yolo-training-haztrack"

# Number of images to move for each class to create a balanced set
NUM_FILES_PER_CLASS = 30

# Total number of files to move to the validation set
TOTAL_VAL_FILES = 90

# The class IDs you are targeting
CLASSES = [0, 1, 2] 
# --- End of Configuration ---


def get_image_extension(image_name, image_dir):
    """Finds the correct file extension for an image."""
    for ext in ['.jpg', '.jpeg', '.png']:
        if os.path.exists(os.path.join(image_dir, image_name + ext)):
            return ext
    return None


def create_validation_set():
    """
    Creates a balanced validation set by moving files from the training set.
    """
    # Define directory paths
    train_img_dir = os.path.join(BASE_PATH, "images", "train")
    train_lbl_dir = os.path.join(BASE_PATH, "labels", "train")
    val_img_dir = os.path.join(BASE_PATH, "images", "val")
    val_lbl_dir = os.path.join(BASE_PATH, "labels", "val")

    # --- 1. Create validation directories if they don't exist ---
    for path in [val_img_dir, val_lbl_dir]:
        if not os.path.exists(path):
            os.makedirs(path)
            print(f"Created directory: {path}")

    # --- 2. Catalog all training labels by class ---
    if not os.path.isdir(train_lbl_dir):
        print(f"Error: Training labels directory not found at {train_lbl_dir}")
        return

    all_label_files = os.listdir(train_lbl_dir)
    files_by_class = defaultdict(list)
    
    print("Analyzing label files to find classes...")
    for label_file in all_label_files:
        if not label_file.endswith('.txt'):
            continue
        
        file_path = os.path.join(train_lbl_dir, label_file)
        try:
            with open(file_path, 'r') as f:
                # Use a set to only count each class once per file
                found_classes = set()
                for line in f:
                    class_id = int(line.split()[0])
                    found_classes.add(class_id)
                
                # Add the file to the list for each class it contains
                for cid in found_classes:
                    if cid in CLASSES:
                        files_by_class[cid].append(os.path.splitext(label_file)[0])
        except (ValueError, IndexError) as e:
            print(f"Warning: Could not parse {label_file}. Skipping. Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred with {label_file}: {e}")


    for cid in CLASSES:
        print(f"Found {len(files_by_class[cid])} files containing class {cid}.")

    # --- 3. Select a balanced set of files ---
    selected_files = set()

    print(f"\nSelecting {NUM_FILES_PER_CLASS} files for each class...")
    for class_id in CLASSES:
        # Get the list of files for the current class
        candidates = files_by_class[class_id]
        
        # How many more files do we need to pick for this class?
        # We only pick from files not already selected
        needed = NUM_FILES_PER_CLASS
        
        # Filter out already selected files
        unseen_candidates = [f for f in candidates if f not in selected_files]
        
        # Shuffle for randomness
        random.shuffle(unseen_candidates)
        
        # Select files
        new_selections = unseen_candidates[:needed]
        selected_files.update(new_selections)
        print(f"Selected {len(new_selections)} new files for class {class_id}.")

    print(f"\nTotal unique files selected so far: {len(selected_files)}")

    # --- 4. Top up with random files if we are short of the total ---
    if len(selected_files) < TOTAL_VAL_FILES:
        print(f"Selection is short of {TOTAL_VAL_FILES}. Topping up with random files...")
        
        # Get a list of all available file basenames
        all_available_files = {os.path.splitext(f)[0] for f in all_label_files}
        
        # Find which files have not been selected yet
        remaining_files = list(all_available_files - selected_files)
        random.shuffle(remaining_files)
        
        num_to_add = TOTAL_VAL_FILES - len(selected_files)
        
        if num_to_add > len(remaining_files):
            print(f"Warning: Not enough unique files to meet the target of {TOTAL_VAL_FILES}.")
            num_to_add = len(remaining_files)

        selected_files.update(remaining_files[:num_to_add])

    # Final list of files to move
    files_to_move = list(selected_files)
    if len(files_to_move) > TOTAL_VAL_FILES:
        files_to_move = files_to_move[:TOTAL_VAL_FILES]

    print(f"\nFinal count of files to move to validation set: {len(files_to_move)}")

    # --- 5. Move the selected files ---
    moved_count = 0
    for basename in files_to_move:
        # Find the correct image extension (.jpg, .png, etc.)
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
    create_validation_set()
