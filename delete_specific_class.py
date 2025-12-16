import os

LABELS_DIR = r"C:\Users\shane\Desktop\datasets versions\v12-more-wires-more-garbage\yolo-training-haztrack\labels\train"
IMAGES_DIR = r"C:\Users\shane\Desktop\datasets versions\v12-more-wires-more-garbage\yolo-training-haztrack\images\train"

CLASS_TO_DELETE = 0  # Change to 0, 1, or 2 as needed
# --- End of Configuration ---

def delete_files_for_class(class_id):
    deleted_count = 0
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
                # Delete label file
                try:
                    os.remove(file_path)
                    print(f"Deleted label: {label_file}")
                except Exception as e:
                    print(f"Error deleting label {label_file}: {e}")
                # Delete image file (.jpg or .png)
                for ext in ['.jpg', '.png']:
                    img_file = basename + ext
                    img_path = os.path.join(IMAGES_DIR, img_file)
                    if os.path.exists(img_path):
                        try:
                            os.remove(img_path)
                            print(f"Deleted image: {img_file}")
                        except Exception as e:
                            print(f"Error deleting image {img_file}: {e}")
                deleted_count += 1
        except Exception as e:
            print(f"Warning: Could not process {label_file}. Skipping. Error: {e}")
    print(f"\nTotal label/image pairs deleted for class {class_id}: {deleted_count}")

def main():
    delete_files_for_class(CLASS_TO_DELETE)

if __name__ == "__main__":
    main()
