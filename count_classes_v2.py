import os
from collections import Counter

# --- Configuration ---
BASE_PATH = r"C:\Users\shane\Downloads\My First Project.v1i.yolov8\train"
LABEL_DIRECTORIES = [
    os.path.join(BASE_PATH, "labels")
]
# --- End of Configuration ---

def count_classes_all_lines():
    """
    Scans label directories to count total files, annotations per class, and negative samples.
    Checks every line in each label file for class IDs.
    Reports files with multiple classes per file.
    """
    class_counts = Counter()
    total_files_scanned = 0
    files_with_content = 0
    total_annotations = 0
    
    print("Starting class count analysis (all lines)...")

    for label_dir in LABEL_DIRECTORIES:
        if not os.path.isdir(label_dir):
            print(f"\nWarning: Directory not found, skipping: '{label_dir}'")
            continue
        print(f"\nScanning directory: '{label_dir}'")
        for label_file in os.listdir(label_dir):
            if not label_file.endswith('.txt'):
                continue
            total_files_scanned += 1
            file_path = os.path.join(label_dir, label_file)
            try:
                with open(file_path, 'r') as f:
                    lines = [line.strip() for line in f if line.strip()]
                if not lines:
                    continue  # Negative sample
                files_with_content += 1
                classes_in_file = set()
                for line in lines:
                    parts = line.split()
                    if parts:
                        class_id = int(parts[0])
                        classes_in_file.add(class_id)
                if len(classes_in_file) > 1:
                    class_list = sorted(classes_in_file)
                    class_str = ' and '.join(str(cid) for cid in class_list)
                    print(f"Found class {class_str} in {label_file}")
                elif len(classes_in_file) == 1:
                    class_id = next(iter(classes_in_file))
                    class_counts[class_id] += 1
                    total_annotations += 1
            except Exception as e:
                print(f"Warning: Could not parse {label_file}. Skipping. Error: {e}")

    negative_count = total_files_scanned - files_with_content
    print("\n--- Class Distribution Report ---")
    print(f"Total label files scanned: {total_files_scanned}")
    print(f"Files with annotations: {files_with_content}")
    print(f"Negative Samples (empty files): {negative_count}")
    print("---------------------------------")
    if not class_counts and negative_count == 0:
        print("No classes or negative samples found.")
        return
    for class_id in sorted(class_counts.keys()):
        count = class_counts[class_id]
        print(f"Class {class_id}: {count} instances")
    print("---------------------------------")
    print(f"Total single-class annotations found: {total_annotations}")
    print("--- End of Report ---")

if __name__ == "__main__":
    count_classes_all_lines()
