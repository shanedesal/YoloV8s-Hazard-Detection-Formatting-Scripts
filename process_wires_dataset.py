import os

# --- Configuration ---
# The directory containing the images to be renamed.
IMAGES_DIR = r"C:\Users\shane\Downloads\Tangled Wires.v3i.yolov8\train\images"

# The directory containing the labels to be corrected and renamed.
LABELS_DIR = r"C:\Users\shane\Downloads\Tangled Wires.v3i.yolov8\train\labels"

# The class ID to look for in the label files.
OLD_CLASS_ID = 3

# The new class ID to replace the old one with.
NEW_CLASS_ID = 1

# The prefix for the new filenames (e.g., "wires").
NEW_FILENAME_PREFIX = "wires"
# --- End of Configuration ---


def find_image_file(basename, directory):
    """
    Finds the full name of an image file, trying common extensions.
    
    Args:
        basename (str): The base name of the file without extension.
        directory (str): The directory to search in.
        
    Returns:
        str or None: The full filename with extension if found, otherwise None.
    """
    for ext in ['.jpg', '.jpeg', '.png']:
        full_path = os.path.join(directory, f"{basename}{ext}")
        if os.path.exists(full_path):
            return f"{basename}{ext}"
    return None


def process_and_rename_files():
    """
    Corrects class IDs in label files and renames both image and label files
    to a simpler, sequential format.
    """
    # --- 1. Check if directories exist ---
    if not os.path.isdir(IMAGES_DIR):
        print(f"Error: Images directory not found: {IMAGES_DIR}")
        return
    if not os.path.isdir(LABELS_DIR):
        print(f"Error: Labels directory not found: {LABELS_DIR}")
        return

    # --- 2. Get the list of label files to process ---
    try:
        label_files = [f for f in os.listdir(LABELS_DIR) if f.endswith('.txt')]
        if not label_files:
            print("No label files (.txt) found to process.")
            return
        print(f"Found {len(label_files)} label files to process.")
    except Exception as e:
        print(f"Error reading labels directory {LABELS_DIR}: {e}")
        return

    # --- 3. Iterate, correct, and rename ---
    file_counter = 1
    processed_count = 0
    for old_label_filename in label_files:
        old_basename = os.path.splitext(old_label_filename)[0]
        old_label_filepath = os.path.join(LABELS_DIR, old_label_filename)

        # --- Find the corresponding original image file ---
        old_image_filename = find_image_file(old_basename, IMAGES_DIR)
        if not old_image_filename:
            print(f"Warning: No matching image found for label '{old_label_filename}'. Skipping.")
            continue
        
        old_image_filepath = os.path.join(IMAGES_DIR, old_image_filename)
        image_extension = os.path.splitext(old_image_filename)[1]

        # --- Read and correct the label file content ---
        corrected_lines = []
        try:
            with open(old_label_filepath, 'r') as f:
                for line in f:
                    parts = line.strip().split()
                    if not parts:
                        continue
                    
                    # Check if the class ID matches the one we want to change
                    if int(parts[0]) == OLD_CLASS_ID:
                        parts[0] = str(NEW_CLASS_ID)
                        corrected_lines.append(" ".join(parts))
                    else:
                        # If the class ID is not the one we're looking for, keep the line as is
                        corrected_lines.append(line.strip())
        except Exception as e:
            print(f"Error processing label file {old_label_filename}: {e}")
            continue

        # --- Define new, simpler filenames ---
        new_basename = f"{NEW_FILENAME_PREFIX}_{file_counter}"
        new_image_filename = f"{new_basename}{image_extension}"
        new_label_filename = f"{new_basename}.txt"
        
        new_image_filepath = os.path.join(IMAGES_DIR, new_image_filename)
        new_label_filepath = os.path.join(LABELS_DIR, new_label_filename)

        try:
            # --- Write the new label file ---
            with open(new_label_filepath, 'w') as f:
                f.write("\n".join(corrected_lines))

            # --- Rename the image file ---
            os.rename(old_image_filepath, new_image_filepath)
            
            # --- Delete the old label file ---
            os.remove(old_label_filepath)

            print(f"Processed: '{old_basename}' -> '{new_basename}'")
            file_counter += 1
            processed_count += 1

        except Exception as e:
            print(f"An error occurred during file rename/creation for base '{old_basename}': {e}")
            # Attempt to clean up if something went wrong mid-process
            if os.path.exists(new_label_filepath):
                os.remove(new_label_filepath)
            if not os.path.exists(old_image_filepath) and os.path.exists(new_image_filepath):
                 os.rename(new_image_filepath, old_image_filepath) # Revert rename
            continue

    print(f"\n--- Processing Complete ---")
    print(f"Successfully processed and renamed {processed_count} image/label pairs.")


if __name__ == "__main__":
    process_and_rename_files()
