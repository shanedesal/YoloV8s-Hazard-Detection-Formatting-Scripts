import os
import random

# --- Configuration ---
LABELS_DIR = r"C:\Users\shane\Desktop\datasets versions\v10-balanced-more-wires\yolo-training-haztrack\labels\train"
IMAGES_DIR = r"C:\Users\shane\Desktop\datasets versions\v10-balanced-more-wires\yolo-training-haztrack\images\train"
CLASS_TO_DELETE = 0  # Change this to the class you want to delete
NUM_TO_DELETE = 90
# --- End of Configuration ---

def find_files_with_class(class_id):
    """
    Returns a list of label filenames (without extension) that contain the specified class_id.
    """
    matching_files = []
    for label_file in os.listdir(LABELS_DIR):
        if not label_file.endswith('.txt'):
            continue
        file_path = os.path.join(LABELS_DIR, label_file)
        try:
            with open(file_path, 'r') as f:
                for line in f:
                    parts = line.strip().split()
                    if parts and int(parts[0]) == class_id:
                        matching_files.append(os.path.splitext(label_file)[0])
                        break
        except Exception as e:
            print(f"Warning: Could not parse {label_file}. Skipping. Error: {e}")
    return matching_files

def delete_files(file_basenames):
    """
    Deletes label and image files for the given basenames.
    """
    deleted = 0
    for basename in file_basenames:
        label_path = os.path.join(LABELS_DIR, basename + '.txt')
        image_path_jpg = os.path.join(IMAGES_DIR, basename + '.jpg')
        image_path_png = os.path.join(IMAGES_DIR, basename + '.png')
        for path in [label_path, image_path_jpg, image_path_png]:
            if os.path.exists(path):
                try:
                    os.remove(path)
                    print(f"Deleted: {path}")
                except Exception as e:
                    print(f"Error deleting {path}: {e}")
        deleted += 1
    print(f"\nDeleted {deleted} label/image pairs.")

def main():
    # 1. Check if labels and images folders match
    label_basenames = set(os.path.splitext(f)[0] for f in os.listdir(LABELS_DIR) if f.endswith('.txt'))
    image_basenames = set(os.path.splitext(f)[0] for f in os.listdir(IMAGES_DIR) if f.lower().endswith(('.jpg', '.png')))
    unmatched_labels = label_basenames - image_basenames
    unmatched_images = image_basenames - label_basenames
    if unmatched_labels:
        print(f"Warning: {len(unmatched_labels)} label files have no matching image.")
    if unmatched_images:
        print(f"Warning: {len(unmatched_images)} image files have no matching label.")
    # 2. Find files with the target class
    files_with_class = find_files_with_class(CLASS_TO_DELETE)
    print(f"Found {len(files_with_class)} files with class {CLASS_TO_DELETE}.")
    # 3. Randomly select files to delete
    to_delete = random.sample(files_with_class, min(NUM_TO_DELETE, len(files_with_class)))
    print(f"Deleting {len(to_delete)} files with class {CLASS_TO_DELETE}...")
    # 4. Delete label and image files
    delete_files(to_delete)

if __name__ == "__main__":
    main()
