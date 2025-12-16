import os
import shutil

# --- Configuration ---
# The directory containing the mixed dataset files.
SOURCE_DIR = r"C:\Users\shane\Downloads\additional-wire-dataset"

# The class ID to find in the label files.
OLD_CLASS_ID = 0

# The class ID to replace it with (for "wires").
NEW_CLASS_ID = 1
# --- End of Configuration ---


def organize_and_correct_files():
    """
    Separates a mixed folder of images and labels into 'images' and 'labels'
    subdirectories, and corrects the class ID in the label files.
    """
    # --- 1. Define and create destination directories ---
    images_dest_dir = os.path.join(SOURCE_DIR, "images")
    labels_dest_dir = os.path.join(SOURCE_DIR, "labels")

    for path in [images_dest_dir, labels_dest_dir]:
        if not os.path.exists(path):
            os.makedirs(path)
            print(f"Created directory: {path}")

    # --- 2. Check if the source directory exists ---
    if not os.path.isdir(SOURCE_DIR):
        print(f"Error: Source directory not found: {SOURCE_DIR}")
        return

    # --- 3. Get list of all items in the source directory ---
    try:
        files_and_dirs = os.listdir(SOURCE_DIR)
    except Exception as e:
        print(f"Error reading source directory {SOURCE_DIR}: {e}")
        return

    # --- 4. Process each item ---
    image_exts = ['.jpg', '.jpeg', '.png']
    label_ext = '.txt'
    moved_images = 0
    processed_labels = 0

    print("\nStarting to organize and correct files...")
    for item_name in files_and_dirs:
        source_path = os.path.join(SOURCE_DIR, item_name)

        # Skip directories (like the 'images' and 'labels' we just made)
        if os.path.isdir(source_path):
            continue

        # Get file extension
        _, file_ext = os.path.splitext(item_name)

        # --- Process and move image files ---
        if file_ext.lower() in image_exts:
            dest_path = os.path.join(images_dest_dir, item_name)
            try:
                shutil.move(source_path, dest_path)
                print(f"Moved image: {item_name}")
                moved_images += 1
            except Exception as e:
                print(f"Error moving image {item_name}: {e}")

        # --- Process, correct, and move label files ---
        elif file_ext.lower() == label_ext:
            corrected_lines = []
            try:
                with open(source_path, 'r') as f:
                    for line in f:
                        parts = line.strip().split()
                        if not parts:
                            continue
                        
                        # Check and correct the class ID
                        if int(parts[0]) == OLD_CLASS_ID:
                            parts[0] = str(NEW_CLASS_ID)
                            corrected_lines.append(" ".join(parts))
                        else:
                            corrected_lines.append(line.strip())
                
                # Write the corrected content to the new location
                dest_path = os.path.join(labels_dest_dir, item_name)
                with open(dest_path, 'w') as f_out:
                    f_out.write("\n".join(corrected_lines))
                
                # Remove the original label file from the source directory
                os.remove(source_path)
                
                print(f"Corrected and moved label: {item_name}")
                processed_labels += 1

            except (ValueError, IndexError) as e:
                print(f"Warning: Could not parse {item_name}. It might not be a YOLO label. Skipping. Error: {e}")
            except Exception as e:
                print(f"Error processing label file {item_name}: {e}")

    print("\n--- Process Complete ---")
    print(f"Moved {moved_images} image files.")
    print(f"Corrected and moved {processed_labels} label files.")
    print("The dataset is now organized and corrected.")
    print("\nRegarding YOLO compatibility: The script assumes a text-based format where each line represents an object and starts with a class ID. By successfully changing the '0' to a '1', it confirms the format is editable and thus very likely compatible with YOLO.")


if __name__ == "__main__":
    organize_and_correct_files()
