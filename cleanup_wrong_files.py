import os
import shutil

# --- Configuration ---
# The folder containing the unwanted images that were accidentally copied.
WRONG_IMAGES_SOURCE_DIR = r"C:\Users\shane\Downloads\Tangled Wires.v3i.yolov8\train\images"

# The folder containing the unwanted labels that were accidentally copied.
WRONG_LABELS_SOURCE_DIR = r"C:\Users\shane\Downloads\Tangled Wires.v3i.yolov8\train\labels"

# The training directory where the wrong images were pasted.
TARGET_IMAGES_DIR = r"C:\Users\shane\yolo-training-haztrack\images\train"

# The training directory where the wrong labels were pasted.
TARGET_LABELS_DIR = r"C:\Users\shane\yolo-training-haztrack\labels\train"
# --- End of Configuration ---


def remove_files_from_directory(source_dir, target_dir, file_type):
    """
    Removes files from a target directory based on filenames from a source directory.

    Args:
        source_dir (str): The directory containing the original "wrong" files.
        target_dir (str): The directory from which to delete the matching files.
        file_type (str): A description of the files being processed (e.g., "images", "labels").
    """
    # --- 1. Check if directories exist ---
    if not os.path.isdir(source_dir):
        print(f"Error: Source directory for {file_type} not found: {source_dir}")
        return 0
    if not os.path.isdir(target_dir):
        print(f"Error: Target directory for {file_type} not found: {target_dir}")
        return 0

    # --- 2. Get the list of filenames to remove ---
    try:
        files_to_remove = os.listdir(source_dir)
        if not files_to_remove:
            print(f"No {file_type} found in the source directory to base the cleanup on.")
            return 0
        print(f"Found {len(files_to_remove)} {file_type} in the source directory to check for.")
    except Exception as e:
        print(f"Error reading source directory {source_dir}: {e}")
        return 0

    # --- 3. Go through the target directory and delete matching files ---
    deleted_count = 0
    for filename in files_to_remove:
        file_path_to_delete = os.path.join(target_dir, filename)
        
        # Check if this file actually exists in the target directory
        if os.path.exists(file_path_to_delete):
            try:
                os.remove(file_path_to_delete)
                print(f"Deleted: {file_path_to_delete}")
                deleted_count += 1
            except OSError as e:
                print(f"Error deleting file {file_path_to_delete}: {e}")
        # Optional: uncomment the line below if you want to know which files were not found
        # else:
        #     print(f"Info: File '{filename}' from source was not found in target directory. Skipping.")
            
    return deleted_count


def main():
    """
    Main function to run the cleanup process.
    """
    print("--- Starting Cleanup Process ---")

    # --- Clean up labels ---
    print(f"\nProcessing labels...")
    labels_deleted = remove_files_from_directory(
        WRONG_LABELS_SOURCE_DIR, TARGET_LABELS_DIR, "labels"
    )
    print(f"Finished cleaning labels. Total deleted: {labels_deleted}")

    # --- Clean up images ---
    print(f"\nProcessing images...")
    images_deleted = remove_files_from_directory(
        WRONG_IMAGES_SOURCE_DIR, TARGET_IMAGES_DIR, "images"
    )
    print(f"Finished cleaning images. Total deleted: {images_deleted}")

    print(f"\n--- Cleanup Complete ---")
    print(f"Total files removed: {labels_deleted + images_deleted}")


if __name__ == "__main__":
    main()
