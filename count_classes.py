import os
from collections import Counter

# --- Configuration ---
# Base path for the YOLO training data, same as your other script
BASE_PATH = r"C:\Users\shane\Desktop\datasets versions\v9-balanced-with-negatives\yolo-training-haztrack\labels"

# Directories to scan for labels
LABEL_DIRECTORIES = [
    os.path.join(BASE_PATH, "train")
]
# --- End of Configuration ---


def count_total_classes():
    """
    Scans label directories to count total files, annotations per class, and negative samples.
    Assumes each label file contains only one class.
    """
    class_counts = Counter()
    total_files_scanned = 0
    files_with_content = 0
    total_annotations = 0
    
    print("Starting class count analysis...")

    # --- 1. Iterate through specified label directories ---
    for label_dir in LABEL_DIRECTORIES:
        if not os.path.isdir(label_dir):
            print(f"\nWarning: Directory not found, skipping: '{label_dir}'")
            continue
        
        print(f"\nScanning directory: '{label_dir}'")
        
        # --- 2. Read each label file ---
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
                # Only consider the first non-empty line
                parts = lines[0].split()
                if parts:
                    class_id = int(parts[0])
                    if class_id == 4:
                        print(f"Note: Found class '4' in file '{label_file}'")
                    class_counts[class_id] += 1
                    total_annotations += 1
            except Exception as e:
                print(f"Warning: Could not parse {label_file}. Skipping. Error: {e}")

    # --- 4. Print the final report ---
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
    print(f"Total annotations found: {total_annotations}")
    print("--- End of Report ---")


if __name__ == "__main__":
    count_total_classes()
