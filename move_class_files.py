import os
import shutil

LABELS_DIR = r"C:\Users\shane\Desktop\datasets versions\v3 - promising\yolo-training-haztrack\labels\train"
IMAGES_DIR = r"C:\Users\shane\Desktop\datasets versions\v3 - promising\yolo-training-haztrack\images\train"

TARGET_BASE = r"C:\Users\shane\Desktop\datasets versions\v3 - promising\copy of garbages"  # Change to your desired target folder
SELECTED_CLASS = 0  # Change to 0, 1, or 2 as needed
# --- End of Configuration ---

def ensure_dir(path):
    if not os.path.exists(path):
        os.makedirs(path)

def move_files_for_class(class_id):
    target_labels = os.path.join(TARGET_BASE, "labels")
    target_images = os.path.join(TARGET_BASE, "images")
    ensure_dir(target_labels)
    ensure_dir(target_images)
    moved_count = 0
    for label_file in os.listdir(LABELS_DIR):
        if not label_file.endswith('.txt'):
            continue
        file_path = os.path.join(LABELS_DIR, label_file)
        try:
            with open(file_path, 'r') as f:
                found = False
                for line in f:
                    parts = line.strip().split()
                    if parts and int(parts[0]) == class_id:
                        found = True
                        break
            if found:
                basename = os.path.splitext(label_file)[0]
                # Copy label file
                shutil.copy2(file_path, os.path.join(target_labels, label_file))
                # Copy image file (.jpg or .png)
                img_copied = False
                for ext in ['.jpg', '.png']:
                    img_file = basename + ext
                    img_path = os.path.join(IMAGES_DIR, img_file)
                    if os.path.exists(img_path):
                        shutil.copy2(img_path, os.path.join(target_images, img_file))
                        img_copied = True
                moved_count += 1
                print(f"Copied: {label_file} and image(s) for class {class_id}")
        except Exception as e:
            print(f"Warning: Could not process {label_file}. Skipping. Error: {e}")
    print(f"\nTotal files copied for class {class_id}: {moved_count}")

def main():
    move_files_for_class(SELECTED_CLASS)

if __name__ == "__main__":
    main()
