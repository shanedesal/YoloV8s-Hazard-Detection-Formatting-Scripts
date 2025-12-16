import os

# --- Configuration ---
# The parent directory of the dataset to process.
DATASET_DIR = r"C:\Users\shane\Downloads\additional-wire-dataset"

# The new base name for the files.
NEW_FILENAME_BASE = "additional-wires"
# --- End of Configuration ---


def main():
    """
    Main function to synchronize and rename the dataset.
    """
    images_dir = os.path.join(DATASET_DIR, "images")
    labels_dir = os.path.join(DATASET_DIR, "labels")

    # --- 1. Check if directories exist ---
    if not os.path.isdir(images_dir) or not os.path.isdir(labels_dir):
        print(f"Error: 'images' and/or 'labels' folders not found in '{DATASET_DIR}'")
        return

    print("--- Starting Synchronization and Renaming Process ---")

    # --- 2. Get basenames and find orphans ---
    try:
        image_files = os.listdir(images_dir)
        label_files = os.listdir(labels_dir)

        image_basenames = {os.path.splitext(f)[0] for f in image_files}
        label_basenames = {os.path.splitext(f)[0] for f in label_files}

        # Find files that don't have a matching pair
        images_without_labels = image_basenames - label_basenames
        labels_without_images = label_basenames - image_basenames

    except Exception as e:
        print(f"Error reading file lists: {e}")
        return

    # --- 3. Delete orphan files ---
    deleted_count = 0
    if not images_without_labels and not labels_without_images:
        print("Dataset is already synchronized. No files to delete.")
    else:
        # Delete orphan images
        for basename in images_without_labels:
            # Find the full image filename (with extension)
            for img_file in image_files:
                if os.path.splitext(img_file)[0] == basename:
                    file_to_delete = os.path.join(images_dir, img_file)
                    try:
                        os.remove(file_to_delete)
                        print(f"Deleted orphan image: {file_to_delete}")
                        deleted_count += 1
                    except OSError as e:
                        print(f"Error deleting file {file_to_delete}: {e}")
                    break # Move to the next basename

        # Delete orphan labels
        for basename in labels_without_images:
            file_to_delete = os.path.join(labels_dir, f"{basename}.txt")
            if os.path.exists(file_to_delete):
                try:
                    os.remove(file_to_delete)
                    print(f"Deleted orphan label: {file_to_delete}")
                    deleted_count += 1
                except OSError as e:
                    print(f"Error deleting file {file_to_delete}: {e}")
        
        print(f"Synchronization complete. Deleted {deleted_count} orphan file(s).")


    # --- 4. Rename the synchronized files ---
    print("\nStarting renaming process...")
    try:
        # Get the fresh, synchronized list of image files, sorted for consistent ordering
        remaining_images = sorted(os.listdir(images_dir))
        renamed_count = 0

        for i, old_image_filename in enumerate(remaining_images, 1):
            old_basename, img_ext = os.path.splitext(old_image_filename)
            
            # Define new names
            new_name = f"{NEW_FILENAME_BASE}-{i}"
            new_image_filename = f"{new_name}{img_ext}"
            new_label_filename = f"{new_name}.txt"

            # Define full old and new paths
            old_image_path = os.path.join(images_dir, old_image_filename)
            old_label_path = os.path.join(labels_dir, f"{old_basename}.txt")
            
            new_image_path = os.path.join(images_dir, new_image_filename)
            new_label_path = os.path.join(labels_dir, new_label_filename)

            # Check if the corresponding label file exists before renaming
            if os.path.exists(old_label_path):
                # Rename image
                os.rename(old_image_path, new_image_path)
                # Rename label
                os.rename(old_label_path, new_label_path)
                print(f"Renamed: '{old_image_filename}' -> '{new_image_filename}' (and label)")
                renamed_count += 1
            else:
                print(f"Warning: Could not find label for '{old_image_filename}' during rename. Skipping.")

        print(f"\nRenaming complete. Renamed {renamed_count} pairs of files.")

    except Exception as e:
        print(f"An error occurred during the renaming process: {e}")

    print("\n--- Process Finished ---")


if __name__ == "__main__":
    main()